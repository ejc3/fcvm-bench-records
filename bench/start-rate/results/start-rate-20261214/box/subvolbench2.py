#!/usr/bin/env python3
"""subvolbench.py: a clone's disk step on a btrfs store, no VMs, at a fixed offered rate (open loop) or a fixed
concurrency (closed loop). Run as root.

create (as fcvm's start): mkdir vm-disks/<bucket>/<id>; method template: the same snapshot of a source that already holds rootfs.raw (no rename); method subvol: a subvolume snapshot of the source subvolume
(BTRFS_IOC_SNAP_CREATE_V2) as <id>/disks, then rename disks/disk.raw to rootfs.raw; method reflink: mkdir <id>/disks
and FICLONE the source's disk.raw into disks/rootfs.raw. Both give the clone a private, writable copy of the disk.
delete (as fcvm's teardown): --delete rmdir: unlink every file in disks, rmdir disks (deletes the subvolume when it is
one), rmdir <id>; --delete destroy: BTRFS_IOC_SNAP_DESTROY on disks (no unlink), rmdir <id>. --kick: after a delete,
BTRFS_IOC_START_SYNC from a helper thread, at most one in flight per store, nothing waits for it (as main's helper).

Modes: create (creates only); cd (each clone deleted LIFETIME s after its create finished: a steady state of starts
and stops); deferred (creates at the rate, deletes drained by DEFERRED_WORKERS threads as fast as they go); batched
(creates at the rate, every BATCH_S seconds one thread deletes everything queued since the last burst, one by one); delete
(the clones are made first, unmeasured, then deleted at the rate); closed (CONCURRENCY workers, each create then delete
in a loop, for OFFER_S). Several --root/--src pairs spread clones round robin over stores; --src may name a
comma-separated list of source subvolumes per store (clone i uses source i mod n).

Writes OUT.json (summary over the window WARM_S..OFFER_S) and OUT.tsv (per second: ops finished, mean and max ms)."""
import ctypes, argparse, collections, concurrent.futures as cf, fcntl, heapq, json, os, struct, subprocess, sys, threading, time, uuid

SNAP_CREATE_V2 = 0x50009417
SNAP_DESTROY = 0x5000940F
START_SYNC = 0x80089418
FICLONE = 0x40049409


# fcntl.ioctl keeps the GIL for a mutable buffer over 1024 bytes (CPython passes it straight to ioctl(2) without
# Py_BEGIN_ALLOW_THREADS), and both btrfs vol_args_v2 and vol_args are 4096 bytes: every snapshot and destroy in the
# process then runs one at a time, one transaction commit each. ctypes releases the GIL around the call.
_libc = ctypes.CDLL(None, use_errno=True)
IOCTL = "ctypes"


def ioctl_nogil(fd, req, buf):
    cbuf = (ctypes.c_char * len(buf)).from_buffer(buf)
    if _libc.ioctl(ctypes.c_int(fd), ctypes.c_ulong(req), cbuf) < 0:
        e = ctypes.get_errno()
        raise OSError(e, os.strerror(e))


def snapshot(src_fd, dst_dir, name):
    buf = bytearray(4096)
    struct.pack_into("<q", buf, 0, src_fd)
    nb = name.encode()
    buf[56:56 + len(nb)] = nb
    dfd = os.open(dst_dir, os.O_RDONLY | os.O_DIRECTORY)
    try:
        ioctl_nogil(dfd, SNAP_CREATE_V2, buf)
    finally:
        os.close(dfd)


def destroy(parent, name):
    buf = bytearray(4096)
    nb = name.encode()
    buf[8:8 + len(nb)] = nb
    dfd = os.open(parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        ioctl_nogil(dfd, SNAP_DESTROY, buf)
    finally:
        os.close(dfd)


def commit_stats(sysdir):
    d = {}
    try:
        for line in open(os.path.join(sysdir, "commit_stats")):
            k, v = line.split()
            d[k] = int(v)
    except OSError:
        pass
    return d


class Store:
    def __init__(self, root, srcs, buckets=256, bucket_subvol=False):
        self.root = os.path.join(root, "vm-disks")
        self.buckets = buckets
        os.makedirs(self.root, exist_ok=True)
        for b in range(buckets):
            bp = os.path.join(self.root, "%02x" % b)
            if bucket_subvol and not os.path.exists(bp):
                subprocess.run(["btrfs", "-q", "subvolume", "create", bp], check=True)
            os.makedirs(bp, exist_ok=True)
        self.srcs = srcs.split(",")
        self.src_fd = [os.open(s, os.O_RDONLY | os.O_DIRECTORY) for s in self.srcs]
        self.raw_fd = [os.open(os.path.join(s, "disk.raw" if os.path.exists(os.path.join(s, "disk.raw")) else "rootfs.raw"), os.O_RDONLY) for s in self.srcs]
        uu = subprocess.run(["findmnt", "-no", "UUID", "--target", root], capture_output=True, text=True).stdout.strip()
        self.sys = "/sys/fs/btrfs/" + uu
        self.kick_busy = threading.Lock()
        self.kicks = 0

    def path(self, cid):
        return os.path.join(self.root, "%02x" % (int(cid[:4], 16) % self.buckets), cid)

    def kick(self):
        if not self.kick_busy.acquire(blocking=False):
            return
        def go():
            try:
                fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY)
                try:
                    fcntl.ioctl(fd, START_SYNC, bytearray(8))
                finally:
                    os.close(fd)
                self.kicks += 1
            except OSError:
                pass
            finally:
                self.kick_busy.release()
        threading.Thread(target=go, daemon=True).start()


def create(st, cid, k, method):
    t = {}
    vm = st.path(cid)
    s = k % len(st.srcs)
    a = time.monotonic(); os.mkdir(vm); t["mkdir"] = time.monotonic() - a
    a = time.monotonic()
    if method in ("subvol", "template"):
        snapshot(st.src_fd[s], vm, "disks")
        t["snapshot"] = time.monotonic() - a
        if method == "template":  # the source subvolume already holds rootfs.raw: no rename in the new tree
            return t
        a = time.monotonic(); os.rename(os.path.join(vm, "disks", "disk.raw"), os.path.join(vm, "disks", "rootfs.raw"))
        t["rename"] = time.monotonic() - a
    else:
        os.mkdir(os.path.join(vm, "disks"))
        fd = os.open(os.path.join(vm, "disks", "rootfs.raw"), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
        try:
            fcntl.ioctl(fd, FICLONE, st.raw_fd[s])
        finally:
            os.close(fd)
        t["reflink"] = time.monotonic() - a
    return t


def delete(st, cid, how, kick):
    t = {}
    vm = st.path(cid)
    d = os.path.join(vm, "disks")
    if how == "destroy" and os.stat(d).st_ino == 256:
        a = time.monotonic(); destroy(vm, "disks"); t["snap_destroy"] = time.monotonic() - a
    else:
        a = time.monotonic()
        for n in os.listdir(d):
            os.unlink(os.path.join(d, n))
        t["unlink"] = time.monotonic() - a
        a = time.monotonic(); os.rmdir(d); t["rmdir_disks"] = time.monotonic() - a
    a = time.monotonic(); os.rmdir(vm); t["rmdir_vm"] = time.monotonic() - a
    if kick:
        st.kick()
    return t


def pct(v, q):
    if not v:
        return None
    v = sorted(v)
    return v[min(len(v) - 1, int(q * len(v)))]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", action="append", required=True)
    p.add_argument("--src", action="append", required=True)
    p.add_argument("--mode", choices=["create", "cd", "deferred", "batched", "delete", "closed", "purge"], required=True)
    p.add_argument("--method", choices=["subvol", "template", "reflink"], default="subvol")
    p.add_argument("--delete", dest="how", choices=["rmdir", "destroy"], default="rmdir")
    p.add_argument("--kick", action="store_true")
    p.add_argument("--rate", type=float, default=0)
    p.add_argument("--concurrency", type=int, default=0)
    p.add_argument("--offer-s", type=float, default=30)
    p.add_argument("--warm-s", type=float, default=5)
    p.add_argument("--lifetime", type=float, default=1.0)
    p.add_argument("--workers", type=int, default=2048)
    p.add_argument("--deferred-workers", type=int, default=8)
    p.add_argument("--drain-s", type=float, default=90)
    p.add_argument("--batch-s", type=float, default=1.0, help="batched: seconds between delete bursts")
    p.add_argument("--buckets", type=int, default=256, help="vm-disks bucket directories (at most 256)")
    p.add_argument("--bucket-subvol", action="store_true", help="make each bucket a subvolume of its own")
    p.add_argument("--purge-batch", type=int, default=1000)
    p.add_argument("--purge-workers", type=int, default=16)
    p.add_argument("--purge-deadline-s", type=float, default=900)
    p.add_argument("--purge-label", default="")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    threading.stack_size(256 * 1024)
    stores = [Store(r, s, a.buckets, a.bucket_subvol) for r, s in zip(a.root, a.src)]
    ev = []  # (kind, t_sched, t_start, t_end, parts, err)
    lock = threading.Lock()
    alive = set()
    stop = threading.Event()

    def run(kind, i, cid, t_sched):
        st = stores[i % len(stores)]
        t0 = time.monotonic()
        try:
            parts = create(st, cid, i // len(stores), a.method) if kind == "create" else delete(st, cid, a.how, a.kick)
            err = None
        except OSError as e:
            parts, err = {}, f"{kind} {type(e).__name__}: {e}"
        t1 = time.monotonic()
        with lock:
            ev.append((kind, t_sched, t0, t1, parts, err))
            if err is None:
                (alive.add if kind == "create" else alive.discard)((i, cid))
        if kind == "create" and err is None:
            if a.mode == "cd":
                with dq_lock:
                    heapq.heappush(dq, (t1 + a.lifetime, i, cid))
            elif a.mode == "deferred":
                try:
                    dpool.submit(run, "delete", i, cid, t1)
                except RuntimeError:
                    pass
            elif a.mode == "batched":
                with bq_lock:
                    bq.append((i, cid, t1))
        return err

    bq, bq_lock, hard = [], threading.Lock(), threading.Event()

    def batcher():
        nxt = t0 + a.batch_s
        while not hard.is_set():
            d = nxt - time.monotonic()
            if d > 0:
                time.sleep(min(d, 0.05)); continue
            nxt += a.batch_s
            with bq_lock:
                take = bq[:]; bq.clear()
            for i, cid, t in take:
                if hard.is_set():
                    with bq_lock:
                        bq.append((i, cid, t))
                    continue
                run("delete", i, cid, t)

    dq, dq_lock = [], threading.Lock()
    pool = cf.ThreadPoolExecutor(max_workers=a.workers)
    dpool = cf.ThreadPoolExecutor(max_workers=a.deferred_workers) if a.mode == "deferred" else None

    def delete_scheduler():
        while not (stop.is_set() and not dq):
            now = time.monotonic()
            with dq_lock:
                due = []
                while dq and dq[0][0] <= now:
                    due.append(heapq.heappop(dq))
            for when, i, cid in due:
                try:
                    pool.submit(run, "delete", i, cid, when)
                except RuntimeError:
                    return
            time.sleep(0.002)

    if a.mode == "purge":
        # unmeasured clean-up of every clone left under the stores: box/purge.py (batched, logged, deadline)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import purge as _purge
        s = _purge.purge([st.root for st in stores], a.out, batch=a.purge_batch, workers=a.purge_workers,
                         deadline_s=a.purge_deadline_s, label=a.purge_label or os.path.basename(a.out))
        print(json.dumps(s), flush=True)
        return
    before = [commit_stats(s.sys) for s in stores]
    if a.mode == "closed":
        t0 = time.monotonic()
        tend = t0 + a.offer_s
        def worker(w):
            n = 0
            while time.monotonic() < tend:
                cid = uuid.uuid4().hex
                ts = time.monotonic()
                if run("create", w, cid, ts) is None:
                    run("delete", w, cid, time.monotonic())
                n += 1
        ths = [threading.Thread(target=worker, args=(w,)) for w in range(a.concurrency)]
        [t.start() for t in ths]; [t.join() for t in ths]
        t_offer_end = t_end = time.monotonic()
        rate = None
    else:
        n_total = int(a.rate * a.offer_s)
        ids = [uuid.uuid4().hex for _ in range(n_total)]
        if a.mode == "delete":
            with cf.ThreadPoolExecutor(max_workers=256) as pre:
                list(pre.map(lambda i: create(stores[i % len(stores)], ids[i], i // len(stores), a.method), range(n_total)))
            os.sync()
            print(f"made {n_total} clones to delete", flush=True)
            time.sleep(float(os.environ.get("SETTLE_S", "20")))
            before = [commit_stats(s.sys) for s in stores]
        sch = threading.Thread(target=delete_scheduler, daemon=True); sch.start()
        kind = "delete" if a.mode == "delete" else "create"
        t0 = time.monotonic() + 0.5
        if a.mode == "batched":
            bth = threading.Thread(target=batcher, daemon=True); bth.start()
        for i in range(n_total):
            ts = t0 + i / a.rate
            d = ts - time.monotonic()
            if d > 0:
                time.sleep(d)
            pool.submit(run, kind, i, ids[i], ts)
        t_offer_end = time.monotonic()
        deadline = t_offer_end + a.drain_s
        while time.monotonic() < deadline:
            with lock:
                done = sum(1 for e in ev if e[0] == kind)
            with dq_lock:
                pend = len(dq)
            if done >= n_total and pend == 0 and (a.mode not in ("cd", "deferred", "batched") or sum(1 for e in ev if e[0] == "delete") >= sum(1 for e in ev if e[0] == "create" and e[5] is None)):
                break
            time.sleep(0.5)
        stop.set(); hard.set()
        pool.shutdown(wait=True, cancel_futures=True)
        if dpool:
            dpool.shutdown(wait=True, cancel_futures=True)
        if a.mode == "batched":
            bth.join()
        t_end = time.monotonic()
        rate = a.rate
    after = [commit_stats(s.sys) for s in stores]
    w0, w1 = t0 + a.warm_s, t0 + a.offer_s
    sec = collections.defaultdict(lambda: collections.defaultdict(list))
    for k, ts, s, e, parts, err in ev:
        if err is None:
            sec[int(e - t0)][k].append(e - ts)
            for pn, pv in parts.items():
                sec[int(e - t0)][k + ":" + pn].append(pv)
    keys = sorted({k for s in sec.values() for k in s})
    with open(a.out + ".tsv", "w") as f:
        f.write("t_s\t" + "\t".join(f"{k}_n\t{k}_mean_ms\t{k}_max_ms" for k in keys) + "\n")
        for t in range(0, int(t_end - t0) + 1):
            row = [str(t)]
            for k in keys:
                v = sec.get(t, {}).get(k, [])
                row += [str(len(v)), "%.1f" % (1000 * sum(v) / len(v)) if v else "0", "%.1f" % (1000 * max(v)) if v else "0"]
            f.write("\t".join(row) + "\n")
    errs = [e[5] for e in ev if e[5]]
    summ = {"ioctl": IOCTL, "mode": a.mode, "method": a.method, "delete": a.how, "kick": a.kick, "rate": rate, "concurrency": a.concurrency or None,
            "stores": len(stores), "buckets": a.buckets, "bucket_subvol": a.bucket_subvol, "sources_per_store": len(stores[0].srcs), "offer_s": a.offer_s, "warm_s": a.warm_s,
            "lifetime_s": a.lifetime if a.mode == "cd" else None, "errors": dict(collections.Counter(x.split(":")[0] for x in errs)),
            "first_errors": errs[:3], "alive_at_end": len(alive), "batch_s": a.batch_s if a.mode == "batched" else None,
            "deferred_workers": a.deferred_workers if a.mode == "deferred" else None, "drain_s": round(t_end - t_offer_end, 1),
            "kicks": sum(s.kicks for s in stores),
            "commits": [{k: aa.get(k, 0) - bb.get(k, 0) for k in ("commits", "total_commit_ms")} | {"max_commit_ms": aa.get("max_commit_ms")}
                        for bb, aa in zip(before, after)]}
    for k in ("create", "delete"):
        win = [e for e in ev if e[0] == k and e[5] is None and w0 <= e[3] < w1]
        lat = [e[3] - e[1] for e in win]
        svc = [e[3] - e[2] for e in win]
        d = {"done_in_window": len(win), "per_s": round(len(win) / (w1 - w0), 1),
             "sched_to_done_ms": {q: round(1000 * pct(lat, x), 1) for q, x in (("p50", .5), ("p99", .99), ("max", 1.0))} if lat else None,
             "service_ms": {q: round(1000 * pct(svc, x), 1) for q, x in (("p50", .5), ("p99", .99))} if svc else None}
        parts = collections.defaultdict(list)
        for e in win:
            for pn, pv in e[4].items():
                parts[pn].append(pv)
        d["parts_ms"] = {pn: {"p50": round(1000 * pct(v, .5), 2), "p99": round(1000 * pct(v, .99), 2)} for pn, v in parts.items()}
        summ[k] = d
    if a.mode == "closed":
        summ["sustained"] = None
    else:
        m = summ["delete" if a.mode == "delete" else "create"]
        lat = m["sched_to_done_ms"]
        summ["sustained"] = bool(m["per_s"] >= 0.97 * a.rate and lat and lat["p99"] < 1000 and not errs)
    json.dump(summ, open(a.out + ".json", "w"), indent=1)
    print(json.dumps({k: summ[k] for k in ("mode", "method", "delete", "kick", "rate", "concurrency", "stores", "sustained", "errors", "commits")}),
          json.dumps({"create": summ["create"], "delete": summ["delete"]}), flush=True)


if __name__ == "__main__":
    main()
