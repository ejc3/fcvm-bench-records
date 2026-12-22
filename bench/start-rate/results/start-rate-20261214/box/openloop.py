#!/usr/bin/env python3
"""openloop.py: an open-loop churn driver. Starts are offered on a fixed schedule, start i due at
START_AT + i / RATE, whatever happened to earlier starts. Each clone runs LIFETIME s (x 1 +- 0.2, as
startrate's churn) after it is healthy and is then stopped. Nothing caps how many clones are up or
starting; a memory guard stops offering starts when MemAvailable falls under --mem-floor-mib, and says so.

Several drivers can share one offered rate: each takes RATE / SHARES of it, the starts of share j
being due at START_AT + (j + k * SHARES) / RATE, so together they offer one evenly spaced schedule
from separate interpreters. olsum.py merges their directories.

Per driver OUT holds clones/ (one log per clone), samples.jsonl (one row per clone: due, spawn,
healthy, stop, exit and failure times in s from START_AT), alive.jsonl (every 0.5 s: starts due,
spawned, starting, up, stopping, exited, failed) and run.json.

Reuses startrate.py (path in --harness) for the clone, child ownership, pool and kill helpers.
"""
import argparse
import heapq
import importlib.util
import json
import os
import resource
import selectors
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--harness", required=True)
ap.add_argument("--fcvm", required=True)
ap.add_argument("--prep", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--rate", type=float, required=True, help="starts per second offered by all shares together")
ap.add_argument("--shares", type=int, default=1)
ap.add_argument("--share", type=int, default=0)
ap.add_argument("--start-at", type=float, required=True, help="wall-clock epoch of start 0")
ap.add_argument("--offer-s", type=float, required=True, help="seconds of offered starts (warm-up + window)")
ap.add_argument("--lifetime", type=float, default=1.0)
ap.add_argument("--jitter", type=float, default=0.2)
ap.add_argument("--timeout", type=float, default=30)
ap.add_argument("--launchers", type=int, default=16)
ap.add_argument("--mem-floor-mib", type=int, default=24576)
ap.add_argument("--rust-log", default="fcvm=info,health-monitor=info")
ap.add_argument("--sample-pool", action="store_true")
a = ap.parse_args()

spec = importlib.util.spec_from_file_location("startrate", a.harness)
sr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sr)

prep = json.loads(Path(a.prep).read_text())
out = Path(a.out)
out.mkdir(parents=True)
(out / "clones").mkdir()
n_total = int(a.offer_s * a.rate)
mine = list(range(a.share, n_total, a.shares))
sr.ensure_fd_limit(min(len(mine), 12000) + 64)

base_cmd = sr.fcvm_cmd(a.fcvm, prep["sudo"]) + ["snapshot", "run"]
base_cmd += ["--pid", str(prep["serve_pid"])] if prep["serve_pid"] else ["--snapshot", prep["snapshot"]]
base_cmd += ["--publish", "none"]
env = dict(os.environ, RUST_LOG=a.rust_log, NO_COLOR="1")
run_id = f"ol{int(a.start_at) % 100000}s{a.share}"

# wall START_AT on the monotonic clock
T0 = sr.now_ns() + int((a.start_at - time.time()) * 1e9)
secs = lambda t: None if t is None else (t - T0) / 1e9  # noqa: E731
due_ns = lambda i: T0 + int(i / a.rate * 1e9)  # noqa: E731

cv = threading.Condition()
st = {"next": 0, "spawned": 0, "in_flight": 0, "running": 0, "stopping": 0, "exited": 0, "failed": 0,
      "guard": None, "stop": False}
flying = {}
clones = {}
due = []
sel = selectors.DefaultSelector()
sel_lock = threading.Lock()
own = sr.ChildOwner(prep["sudo"])


class C(sr.ChurnClone):
    __slots__ = ("due_at",)


def on_line(c, line, t):
    text = line.decode(errors="replace")
    c.log.write(f"{(t - c.spawn_ns)/1e6:10.2f} {text}\n")
    if sr.POOLED_MARKER in text:
        m = sr.GENERATION_RE.search(text)
        c.generation = int(m.group(1)) if m else None
    if sr.HEALTHY_MARKER in text:
        with cv:
            if not c.done:
                c.done, c.t_healthy = True, t
                flying.pop(c.i, None)
                st["in_flight"] -= 1
                st["running"] += 1
                heapq.heappush(due, (t + int(sr.lifetime_of(c.i, a.lifetime, a.jitter) * 1e9), c.i))


def on_exit(c, t):
    c.exit = c.proc.wait()
    c.exit_ns = t
    own.forget(c.proc)
    with cv:
        st["exited"] += 1
        if not c.done:
            c.done = True
            c.error, c.fail_ns = f"exited {c.exit} before healthy", t
            flying.pop(c.i, None)
            st["in_flight"] -= 1
            st["failed"] += 1
        elif c.t_healthy is not None:
            if c.stop_ns is None:
                st["running"] -= 1
                c.error, c.fail_ns = f"exited {c.exit} while running, before its stop", t
                st["failed"] += 1
            else:
                st["stopping"] -= 1


reader_stop = threading.Event()


def reader():
    while not reader_stop.is_set():
        with sel_lock:
            has = bool(sel.get_map())
        if not has:
            time.sleep(0.005)
            continue
        for key, _ in sel.select(timeout=0.05):
            c = key.data
            t = sr.now_ns()
            try:
                chunk = os.read(key.fd, 65536)
            except BlockingIOError:
                continue
            if not chunk:
                with sel_lock:
                    sel.unregister(key.fd)
                os.close(key.fd)
                if c.buf:
                    on_line(c, c.buf, t)
                    c.buf = b""
                c.log.close()
                on_exit(c, t)
                continue
            c.buf += chunk
            while b"\n" in c.buf:
                line, _, c.buf = c.buf.partition(b"\n")
                on_line(c, line, t)


def launcher():
    while True:
        with cv:
            if st["stop"] or st["guard"] or st["next"] >= len(mine):
                return
            i = mine[st["next"]]
            st["next"] += 1
        d = due_ns(i)
        w = d - sr.now_ns()
        if w > 0:
            time.sleep(w / 1e9)
        with cv:
            if st["stop"] or st["guard"]:
                return
            c = C(i, f"{run_id}-c{i:07d}")
            c.due_at = d
            st["in_flight"] += 1
            flying[i] = c
            clones[i] = c
        c.spawn_ns = sr.now_ns()
        r = wfd = None
        try:
            c.log = open(out / "clones" / f"{c.name}.log", "w")
            r, wfd = os.pipe()
            os.set_blocking(r, False)
            c.proc = own.add(subprocess.Popen(base_cmd + ["--name", c.name], stdout=wfd, stderr=wfd,
                                              stdin=subprocess.DEVNULL, env=env, close_fds=True,
                                              start_new_session=True), group="clones")
            c.popen_ms = (sr.now_ns() - c.spawn_ns) / 1e6
        except OSError as e:
            for fd in (wfd, r):
                if fd is not None:
                    os.close(fd)
            with cv:
                c.done, c.error, c.fail_ns = True, f"spawn failed: {e}", sr.now_ns()
                flying.pop(i, None)
                st["in_flight"] -= 1
                st["failed"] += 1
            continue
        with cv:
            st["spawned"] += 1
        os.close(wfd)
        with sel_lock:
            sel.register(r, selectors.EVENT_READ, c)


def mem_avail_mib():
    for line in open("/proc/meminfo"):
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) // 1024
    return None


samples = []
pool_rows = []
stop_samplers = threading.Event()


def sampler():
    while not stop_samplers.wait(0.5):
        t = sr.now_ns()
        m = mem_avail_mib()
        with cv:
            if m is not None and m < a.mem_floor_mib and not st["guard"]:
                st["guard"] = f"MemAvailable {m} MiB under {a.mem_floor_mib} at {secs(t):.1f} s"
            # starts of this share due by t
            k = int((t - T0) / 1e9 * a.rate) if t > T0 else -1
            n_due = 0 if k < a.share else min(len(mine), (k - a.share) // a.shares + 1)
            samples.append({"t_s": secs(t), "due": n_due, "spawned": st["spawned"], "starting": st["in_flight"],
                            "up": st["running"], "stopping": st["stopping"], "exited": st["exited"],
                            "failed": st["failed"], "mem_avail_mib": m})


def pool_sampler():
    while not stop_samplers.wait(1.0):
        t = secs(sr.now_ns())
        c = sr.pool_stats(a.fcvm, prep["sudo"], 2.0)
        pool_rows.append({"t_s": t, **(c or {"failed": True})})


def service(until_ns, keep_going):
    while sr.now_ns() < until_ns and keep_going():
        t = sr.now_ns()
        with cv:
            expired = []
            while due and due[0][0] <= t:
                expired.append(clones[heapq.heappop(due)[1]])
            late = [c for c in flying.values() if c.spawn_ns and t - c.spawn_ns > a.timeout * 1e9]
            for c in late:
                c.done, c.error, c.fail_ns = True, f"not healthy within {a.timeout}s", t
                del flying[c.i]
                st["in_flight"] -= 1
                st["failed"] += 1
            for c in expired:
                c.stop_ns = t
                st["running"] -= 1
                st["stopping"] += 1
        for c in expired + late:
            if c.proc is not None and c.proc.poll() is None:
                sr.kill(c.proc.pid, signal.SIGTERM, prep["sudo"])
        time.sleep(0.01)


threads = [threading.Thread(target=reader, name="reader", daemon=True),
           threading.Thread(target=sampler, name="sampler", daemon=True)]
if a.sample_pool:
    threads.append(threading.Thread(target=pool_sampler, name="pool", daemon=True))
launchers = [threading.Thread(target=launcher, name=f"launcher-{k}", daemon=True) for k in range(a.launchers)]


def stop_launching():
    with cv:
        st["stop"] = True
    for th in launchers:
        if th.is_alive():
            th.join()


def stop_threads():
    reader_stop.set()
    stop_samplers.set()
    for th in threads:
        if th.is_alive():
            th.join(timeout=5)


own.before_stop = stop_launching
own.after_stop = stop_threads
cpu0 = resource.getrusage(resource.RUSAGE_SELF)
with own:
    for th in threads + launchers:
        th.start()
    end_ns = T0 + int(a.offer_s * 1e9)
    # stop clones as their lifetime ends until the last offered start was due (or the guard stopped
    # offering), then for one more timeout so the last starts can finish
    service(end_ns, lambda: not st["guard"])
    guard_ns = sr.now_ns() if st["guard"] else None
    service(sr.now_ns() + int(a.timeout * 1e9), lambda: True)
    cpu1 = resource.getrusage(resource.RUSAGE_SELF)
    stop_launching()
    drain0 = sr.now_ns()
    with cv:
        left = st["in_flight"] + st["running"] + st["stopping"]
        for c in clones.values():
            if c.t_healthy is not None and c.stop_ns is None and c.exit_ns is None:
                c.stop_ns = drain0
                st["running"] -= 1
                st["stopping"] += 1
        for c in flying.values():
            c.done = True
        flying.clear()
    teardown_s = own.stop("clones")
    time.sleep(0.5)
    stop_threads()
    with open(out / "samples.jsonl", "w") as fh:
        for i in sorted(clones):
            c = clones[i]
            if c.log and not c.log.closed:
                c.log.close()
            fh.write(json.dumps({"i": c.i, "name": c.name, "due_s": secs(c.due_at), "spawn_s": secs(c.spawn_ns),
                                 "healthy_s": secs(c.t_healthy), "stop_s": secs(c.stop_ns), "exit_s": secs(c.exit_ns),
                                 "fail_s": secs(c.fail_ns), "error": c.error, "exit": c.exit,
                                 "popen_ms": c.popen_ms, "generation": c.generation}) + "\n")
    with open(out / "alive.jsonl", "w") as fh:
        for s in samples:
            fh.write(json.dumps(s) + "\n")
    if pool_rows:
        with open(out / "pool.jsonl", "w") as fh:
            for s in pool_rows:
                fh.write(json.dumps(s) + "\n")
    cpu_s = (cpu1.ru_utime + cpu1.ru_stime) - (cpu0.ru_utime + cpu0.ru_stime)
    (out / "run.json").write_text(json.dumps({
        "rate": a.rate, "shares": a.shares, "share": a.share, "start_at": a.start_at, "offer_s": a.offer_s,
        "lifetime_s": a.lifetime, "jitter": a.jitter, "timeout_s": a.timeout, "launchers": a.launchers,
        "offered_mine": len(mine), "taken": len(clones), "guard": st["guard"],
        "guard_s": secs(guard_ns), "drain": {"left": left, "teardown_s": round(teardown_s, 2)},
        "driver": {"cpu_s": round(cpu_s, 2), "cpu_cores": round(cpu_s / max(1e-9, a.offer_s + a.timeout), 3)},
    }, indent=2) + "\n")
    print(json.dumps({"share": a.share, "taken": len(clones), "guard": st["guard"], "cpu_s": round(cpu_s, 1)}))
