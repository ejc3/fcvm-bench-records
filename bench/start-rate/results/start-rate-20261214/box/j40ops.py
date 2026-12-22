#!/usr/bin/env python3
"""j40ops.py: job 40's snapshot and restore operations against running clones, timed from fcvm's own output.

  snap  --fcvm F --clones FILE --skip N --count K --conc C --prefix P --out DIR
        K `fcvm snapshot create`s of the clones on lines N..N+K of FILE ('<name> <pid> <t>' lines, as openloop40's
        --healthy-out writes), C at a time (C=1: one after another). Per create: wall ms and the fields of fcvm's
        'snapshot boundary timings' (prepare, pause, save, disk, resume, capture) and 'snapshot created successfully'
        (stage, publish) lines. Then every source clone's health from `fcvm ls --json`, waited for up to 60 s.
        Writes DIR/snap.jsonl (one row per create), DIR/snap.json (summary) and DIR/tags.txt (snapshots made).
  restore --fcvm F --snap TAG --conc N --prefix P --out DIR
        Starts `fcvm snapshot serve TAG` (cold: the new snapshot has no working set), then one `snapshot run` to
        healthy (first), stops it and waits for the serve to log its exit, a second one to healthy (replay), stops it,
        then N at once. Every process it starts is its own child, given PR_SET_PDEATHSIG, and stopped by its PID.
        Writes DIR/restore.json.
  delete --fcvm F --tags FILE --out DIR       `fcvm snapshots delete TAG --force` for each tag, timed.
"""
import argparse, ctypes, json, os, re, signal, subprocess, sys, threading, time

HEALTHY = "VM healthy, switching to"
libc = ctypes.CDLL(None, use_errno=True)
libc.prctl(1, signal.SIGTERM)  # PR_SET_PDEATHSIG: this tool dies with its plan, and its children with it


def pdeath():
    libc.prctl(1, signal.SIGTERM)  # PR_SET_PDEATHSIG


def env():
    return dict(os.environ, RUST_LOG="fcvm=info,health-monitor=info", NO_COLOR="1")


def fields(text, msg):
    for ln in text.splitlines():
        if msg in ln:
            return {k: float(v) for k, v in re.findall(r"(\w+_ms)=([0-9.]+)", ln)}
    return {}


def health(fcvm, pids, wait_s=60):
    t_end = time.time() + wait_s
    while True:
        try:
            vms = json.loads(subprocess.run([fcvm, "ls", "--json"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                            env=env(), timeout=120).stdout or "[]")
        except (subprocess.TimeoutExpired, json.JSONDecodeError):
            vms = []
        st = {v.get("pid"): v.get("health_status") for v in vms}
        res = {p: st.get(p, "absent") for p in pids}
        if all(v == "healthy" for v in res.values()) or time.time() >= t_end:
            return res
        time.sleep(2)


def snap(a):
    rows = [ln.split() for ln in open(a.clones) if ln.strip()]
    pick, i = [], a.skip
    while len(pick) < a.count and i < len(rows):
        name, pid = rows[i][0], int(rows[i][1])
        i += 1
        if os.path.exists(f"/proc/{pid}"):
            pick.append((name, pid))
    os.makedirs(a.out, exist_ok=True)
    out = []
    lock = threading.Lock()

    def one(k, name, pid):
        tag = f"{a.prefix}-s{k:03d}"
        t0 = time.time()
        p = subprocess.run([a.fcvm, "snapshot", "create", "--pid", str(pid), "--tag", tag], stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, env=env(), preexec_fn=pdeath)
        t1 = time.time()
        txt = p.stdout.decode(errors="replace")
        open(os.path.join(a.out, f"create-{k:03d}.log"), "w").write(txt)
        r = {"k": k, "tag": tag, "clone": name, "pid": pid, "rc": p.returncode, "t0": t0, "t1": t1,
             "wall_ms": round((t1 - t0) * 1000, 1), **fields(txt, "snapshot boundary timings"),
             **fields(txt, "snapshot created successfully")}
        with lock:
            out.append(r)

    t0 = time.time()
    if a.conc <= 1:
        for k, (n, p) in enumerate(pick):
            one(k, n, p)
    else:
        ths = [threading.Thread(target=one, args=(k, n, p)) for k, (n, p) in enumerate(pick)]
        for t in ths:
            t.start()
        for t in ths:
            t.join()
    wall = time.time() - t0
    hs = health(a.fcvm, [p for _, p in pick])
    for r in out:
        r["healthy_after"] = hs.get(r["pid"]) == "healthy"
    out.sort(key=lambda r: r["k"])
    with open(os.path.join(a.out, "snap.jsonl"), "w") as fh:
        for r in out:
            fh.write(json.dumps(r) + "\n")
    with open(os.path.join(a.out, "tags.txt"), "w") as fh:
        for r in out:
            if r["rc"] == 0:
                fh.write(r["tag"] + "\n")
    ok = [r["wall_ms"] for r in out if r["rc"] == 0]
    s = {"asked": a.count, "picked": len(pick), "next_skip": i, "conc": a.conc, "ok": len(ok), "failed": len(out) - len(ok),
         "wall_s": round(wall, 2), "per_s": round(len(ok) / wall, 2) if wall > 0 else None,
         "wall_ms": pct(ok), "healthy_after": sum(1 for r in out if r["healthy_after"]),
         "not_healthy": {str(p): v for p, v in hs.items() if v != "healthy"}}
    for f in ("prepare_ms", "pause_ms", "save_ms", "disk_ms", "resume_ms", "capture_ms", "stage_ms", "publish_ms"):
        s[f] = pct([r[f] for r in out if f in r])
    json.dump(s, open(os.path.join(a.out, "snap.json"), "w"), indent=1)
    print(json.dumps(s))
    return 0 if s["ok"] == a.count and s["healthy_after"] == a.count else 1


def pct(v):
    if not v:
        return None
    v = sorted(v)
    q = lambda x: v[min(len(v) - 1, int(x * len(v)))]  # noqa: E731
    return {"n": len(v), "p50": round(q(.5), 1), "p99": round(q(.99), 1), "max": round(v[-1], 1)}


class Proc:
    """A child fcvm process with its output read on a thread; `healthy` is set at the health marker."""
    def __init__(self, argv, log):
        self.log = open(log, "w")
        self.t0 = time.time()
        self.p = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env(), preexec_fn=pdeath)
        self.healthy = threading.Event()
        self.t_healthy = None
        self.lines = []
        self.th = threading.Thread(target=self.read, daemon=True)
        self.th.start()

    def read(self):
        for raw in self.p.stdout:
            ln = raw.decode(errors="replace")
            self.log.write(f"{(time.time() - self.t0) * 1000:10.1f} {ln}")
            self.lines.append(ln)
            if HEALTHY in ln and not self.healthy.is_set():
                self.t_healthy = time.time()
                self.healthy.set()
        self.log.close()

    def ms(self):
        return None if self.t_healthy is None else round((self.t_healthy - self.t0) * 1000, 1)

    def stop(self, timeout=120):
        if self.p.poll() is None:
            self.p.send_signal(signal.SIGTERM)
            try:
                self.p.wait(timeout)
            except subprocess.TimeoutExpired:
                self.p.kill()
                self.p.wait()
        self.th.join(10)


def serve_text(path):
    return open(path, errors="replace").read()


def wait_for(cond, s):
    t_end = time.time() + s
    while time.time() < t_end:
        if cond():
            return True
        time.sleep(0.2)
    return cond()


def restore(a):
    os.makedirs(a.out, exist_ok=True)
    res = {"snapshot": a.snap}
    slog = os.path.join(a.out, "serve.log")
    t0 = time.time()
    sp = subprocess.Popen([a.fcvm, "snapshot", "serve", a.snap], stdout=open(slog, "w"), stderr=subprocess.STDOUT,
                          env=dict(env(), FCVM_UFFD_MAX_CLONES="16384"), preexec_fn=pdeath)
    serve_pid = None

    def got_pid():
        nonlocal serve_pid
        m = re.search(r"Serve PID: *(\d+)", serve_text(slog))
        serve_pid = int(m.group(1)) if m else None
        return serve_pid is not None or sp.poll() is not None
    wait_for(got_pid, 120)
    res["serve_ms"] = round((time.time() - t0) * 1000, 1)
    res["serve_pid_is_child"] = serve_pid == sp.pid
    rc = 1
    try:
        if serve_pid is None:
            res["error"] = "serve printed no PID"
            return 1
        runs = []

        def run(name):
            return Proc([a.fcvm, "snapshot", "run", "--pid", str(serve_pid), "--name", name, "--publish", "none"],
                        os.path.join(a.out, f"{name}.log"))
        exited = lambda: serve_text(slog).count("VM exited")  # noqa: E731
        for k, kind in ((1, "first"), (2, "replay")):
            c = run(f"{a.prefix}-r{k}")
            runs.append(c)
            c.healthy.wait(a.timeout)
            res[f"{kind}_run_ms"] = c.ms()
            n0 = exited()
            c.stop()
            res[f"{kind}_serve_saw_exit"] = wait_for(lambda: exited() > n0, 60)
        res["first_restore_ms"] = None if res["first_run_ms"] is None else round(res["serve_ms"] + res["first_run_ms"], 1)
        rp = [ln for ln in serve_text(slog).splitlines() if "replayed recorded working set" in ln]
        res["replay_lines"] = len(rp)
        res["replay_prefetched_pages"] = (re.findall(r"prefetched_pages=(\d+)", rp[-1]) or [None])[0] if rp else None
        t0 = time.time()
        many = [run(f"{a.prefix}-m{k:03d}") for k in range(a.conc)]
        for c in many:
            c.healthy.wait(max(1, a.timeout - (time.time() - t0)))
        ms = [c.ms() for c in many if c.ms() is not None]
        last = max((c.t_healthy for c in many if c.t_healthy), default=None)
        res["many"] = {"n": a.conc, "healthy": len(ms), "spawn_to_healthy_ms": pct(ms),
                       "wall_s": None if last is None else round(last - t0, 2),
                       "per_s": None if not last else round(len(ms) / (last - t0), 1)}
        for c in many:
            c.stop()
        rc = 0 if (res["first_run_ms"] is not None and res["replay_run_ms"] is not None and len(ms) == a.conc) else 1
    finally:
        if sp.poll() is None:
            sp.send_signal(signal.SIGTERM)
            try:
                sp.wait(120)
            except subprocess.TimeoutExpired:
                sp.kill()
                sp.wait()
        json.dump(res, open(os.path.join(a.out, "restore.json"), "w"), indent=1)
        print(json.dumps(res))
    return rc


def delete(a):
    os.makedirs(a.out, exist_ok=True)
    rows = []
    for tag in [ln.strip() for ln in open(a.tags) if ln.strip()]:
        t0 = time.time()
        p = subprocess.run([a.fcvm, "snapshots", "delete", tag, "--force"], stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, env=env(), preexec_fn=pdeath)
        rows.append({"tag": tag, "rc": p.returncode, "ms": round((time.time() - t0) * 1000, 1),
                     "out": p.stdout.decode(errors="replace")[-300:]})
    json.dump(rows, open(os.path.join(a.out, "delete.json"), "w"), indent=1)
    bad = [r for r in rows if r["rc"] != 0]
    print(json.dumps({"deleted": len(rows) - len(bad), "failed": len(bad), "ms": pct([r["ms"] for r in rows])}))
    return 1 if bad else 0


ap = argparse.ArgumentParser()
sub = ap.add_subparsers(dest="cmd", required=True)
for n in ("snap", "restore", "delete"):
    s = sub.add_parser(n)
    s.add_argument("--fcvm", required=True)
    s.add_argument("--out", required=True)
    if n == "snap":
        s.add_argument("--clones", required=True); s.add_argument("--skip", type=int, default=0)
        s.add_argument("--count", type=int, required=True); s.add_argument("--conc", type=int, default=1)
        s.add_argument("--prefix", required=True)
    elif n == "restore":
        s.add_argument("--snap", required=True); s.add_argument("--conc", type=int, default=100)
        s.add_argument("--prefix", required=True); s.add_argument("--timeout", type=float, default=180)
    else:
        s.add_argument("--tags", required=True)
a = ap.parse_args()
sys.exit({"snap": snap, "restore": restore, "delete": delete}[a.cmd](a))
