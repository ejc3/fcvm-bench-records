"""purge.py: the piece benches' unmeasured clean-up of the clones a run left, observable and bounded (coordinator,
after run 1's box stopped answering during a 64-thread purge of 15,000 clones). Clones are removed in batches
(default 1000 subvolumes) by a small pool; after each batch one JSON line gives the batch's duration and the cleaner's
backlog (deleted subvolumes not yet cleaned, BTRFS_IOC_SUBVOL_SYNC_WAIT with COUNT). A deadline covers the whole purge,
the final `btrfs subvolume sync` included: when it passes, the line says so and the process exits 3 at once, leaving
whatever is still in the kernel where it is (a task in uninterruptible sleep cannot be stopped)."""
import concurrent.futures as cf, fcntl, json, os, struct, subprocess, sys, time

SUBVOL_SYNC_WAIT = 0x40109441


def cleaner_backlog(root):
    try:
        fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
        try:
            buf = bytearray(struct.pack("<QII", 0, 2, 0))
            fcntl.ioctl(fd, SUBVOL_SYNC_WAIT, buf, True)
            return struct.unpack_from("<I", buf, 12)[0]
        finally:
            os.close(fd)
    except OSError as e:
        return f"err {e.errno}"


def rm_clone(vm):
    d = os.path.join(vm, "disks")
    if os.path.isdir(d):
        for n in os.listdir(d):
            os.unlink(os.path.join(d, n))
        os.rmdir(d)
    os.rmdir(vm)


def purge(roots, out, batch=1000, workers=16, deadline_s=900.0, label="purge"):
    """Removes every <root>/<bucket>/<clone>. Writes OUT.purge-batches.jsonl; returns the summary dict, or exits 3 at
    the deadline after printing it."""
    jobs = [os.path.join(r, b, c) for r in roots for b in sorted(os.listdir(r)) for c in os.listdir(os.path.join(r, b))]
    t0 = time.monotonic(); end = t0 + deadline_s
    logf = open(out + ".purge-batches.jsonl", "a")
    def emit(d):
        d.update(label=label, t_s=round(time.monotonic() - t0, 2))
        logf.write(json.dumps(d) + "\n"); logf.flush()
        print(json.dumps(d), file=sys.stderr, flush=True)
    def over(where, done):
        s = {"purged": done, "of": len(jobs), "s": round(time.monotonic() - t0, 1), "deadline_s": deadline_s,
             "deadline_exceeded": where, "backlog": [cleaner_backlog(r) for r in roots]}
        emit(dict(s, event="deadline"))
        print(json.dumps(s), flush=True)
        os._exit(3)
    done = 0
    pool = cf.ThreadPoolExecutor(max_workers=workers)
    for i in range(0, len(jobs), batch):
        part = jobs[i:i + batch]; tb = time.monotonic()
        futs = [pool.submit(rm_clone, j) for j in part]
        _, pending = cf.wait(futs, timeout=max(0.0, end - time.monotonic()))
        if pending:
            over(f"batch {i // batch} ({len(pending)} of {len(part)} removals unfinished)", done + len(part) - len(pending))
        errs = sum(1 for f in futs if f.exception() is not None)
        done += len(part)
        emit({"event": "batch", "batch": i // batch, "n": len(part), "errors": errs, "batch_s": round(time.monotonic() - tb, 2),
              "backlog": [cleaner_backlog(r) for r in roots]})
    pool.shutdown(wait=False)
    for r in roots:
        ts = time.monotonic()
        try:
            subprocess.run(["btrfs", "subvolume", "sync", r], capture_output=True, timeout=max(0.1, end - time.monotonic()))
        except subprocess.TimeoutExpired:
            over(f"btrfs subvolume sync {r}", done)
        emit({"event": "sync", "root": r, "sync_s": round(time.monotonic() - ts, 2), "backlog": cleaner_backlog(r)})
    s = {"purged": done, "s": round(time.monotonic() - t0, 1), "batch": batch, "workers": workers, "deadline_s": deadline_s}
    logf.close()
    return s
