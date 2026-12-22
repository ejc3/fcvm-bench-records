#!/usr/bin/env python3
"""olsum.py WARMUP_S OFFER_S DIR...: one open-loop cell's figures from its drivers' directories (openloop.py).

The window is [WARMUP_S, OFFER_S] s after start 0. Prints one JSON object:
  offered_per_s       the schedule's rate (all shares)
  spawned_per_s       starts spawned in the window / its length
  healthy_per_s       clones healthy in the window / its length
  exited_per_s        clone processes that exited in the window / its length
  backlog, starting, up, stopping
                      the sum over shares of (starts due, not spawned), (spawned, not healthy or failed),
                      (healthy, not yet stopped), (stopped, not exited), each as {first, last, max, slope_per_s}:
                      first and last are means over the window's first and last tenth, slope a least-squares
                      fit over the window
  spawn_lag_ms        spawn - due, of starts due in the window: p50/p99/max
  spawn_to_healthy_ms of starts spawned in the window: p50/p99
  stop_to_exit_ms     of clones stopped in the window: p50/p99
  failures            failures in the window, and the first errors
  guard               any driver's memory guard, with its time
  driver_cores_max    the busiest driver's CPU over its run (a driver near 1 core limits the offer)
  mem_avail_mib_min   lowest MemAvailable sampled in the window
  pool_empty_claims   misses (claims the pool answered with no namespace) and grants during the window (from the share that sampled it)
  sustained           healthy_per_s >= 0.97 x offered, backlog, starting and stopping each flat (last tenth's mean
                      within max(10%, 0.5 s of the offer) of the first tenth's), no failures and no guard
"""
import json
import sys
from pathlib import Path

warm, offer = float(sys.argv[1]), float(sys.argv[2])
dirs = [Path(d) for d in sys.argv[3:]]
W = offer - warm


def pct(xs, q):
    xs = sorted(xs)
    return None if not xs else round(xs[min(len(xs) - 1, int(q * (len(xs) - 1) + 0.5))], 1)


rows, runs, pool = [], [], []
by_t = {}
for d in dirs:
    runs.append(json.loads((d / "run.json").read_text()))
    rows += [json.loads(x) for x in open(d / "samples.jsonl")]
    for x in open(d / "alive.jsonl"):
        s = json.loads(x)
        k = round(s["t_s"] * 2) / 2
        b = by_t.setdefault(k, {"n": 0, "backlog": 0, "starting": 0, "up": 0, "stopping": 0, "mem": []})
        b["n"] += 1
        b["backlog"] += s["due"] - s["spawned"]
        b["starting"] += s["starting"]
        b["up"] += s["up"]
        b["stopping"] += s["stopping"]
        if s.get("mem_avail_mib") is not None:
            b["mem"].append(s["mem_avail_mib"])
    if (d / "pool.jsonl").exists():
        pool += [json.loads(x) for x in open(d / "pool.jsonl")]

rate = runs[0]["rate"]
inw = lambda t: t is not None and warm <= t < offer  # noqa: E731
series = [(t, b) for t, b in sorted(by_t.items()) if warm <= t < offer and b["n"] == len(dirs)]


def shape(key):
    if not series:
        return None
    k = max(1, len(series) // 10)
    ys = [b[key] for _, b in series]
    ts = [t for t, _ in series]
    mt, my = sum(ts) / len(ts), sum(ys) / len(ys)
    den = sum((t - mt) ** 2 for t in ts) or 1
    return {"first": round(sum(ys[:k]) / k, 1), "last": round(sum(ys[-k:]) / k, 1), "max": max(ys),
            "slope_per_s": round(sum((t - mt) * (y - my) for t, y in zip(ts, ys)) / den, 2)}


def flat(s):
    return s is not None and s["last"] - s["first"] <= max(0.1 * abs(s["first"]), 0.5 * rate)


spawned = sum(1 for r in rows if inw(r["spawn_s"]) and not (r["error"] or "").startswith("spawn failed"))
healthy = sum(1 for r in rows if inw(r["healthy_s"]))
exited = sum(1 for r in rows if inw(r["exit_s"]))
fails = [r for r in rows if inw(r["fail_s"])]
guards = [r["guard"] for r in runs if r["guard"]]
pw = [p for p in pool if not p.get("failed") and warm <= p["t_s"] < offer]
empty = None
if len(pw) >= 2:
    empty = {"misses": pw[-1]["misses"] - pw[0]["misses"], "grants": pw[-1]["grants"] - pw[0]["grants"],
             "leased_max": max(p["leased"] for p in pw), "ready_min": min(p["ready"] for p in pw)}
res = {
    "offered_per_s": rate, "window_s": W, "shares": len(dirs),
    "spawned_per_s": round(spawned / W, 1), "healthy_per_s": round(healthy / W, 1), "exited_per_s": round(exited / W, 1),
    "backlog": shape("backlog"), "starting": shape("starting"), "up": shape("up"), "stopping": shape("stopping"),
    "spawn_lag_ms": {"p50": pct([(r["spawn_s"] - r["due_s"]) * 1e3 for r in rows if inw(r["due_s"]) and r["spawn_s"] is not None], .5),
                     "p99": pct([(r["spawn_s"] - r["due_s"]) * 1e3 for r in rows if inw(r["due_s"]) and r["spawn_s"] is not None], .99),
                     "max": pct([(r["spawn_s"] - r["due_s"]) * 1e3 for r in rows if inw(r["due_s"]) and r["spawn_s"] is not None], 1)},
    "spawn_to_healthy_ms": {q: pct([(r["healthy_s"] - r["spawn_s"]) * 1e3 for r in rows if inw(r["spawn_s"]) and r["healthy_s"] is not None], v)
                            for q, v in (("p50", .5), ("p99", .99))},
    "stop_to_exit_ms": {q: pct([(r["exit_s"] - r["stop_s"]) * 1e3 for r in rows if inw(r["stop_s"]) and r["exit_s"] is not None], v)
                        for q, v in (("p50", .5), ("p99", .99))},
    "failures": {"n": len(fails), "first": sorted({r["error"] for r in fails})[:3]},
    "guard": guards or None,
    "driver_cores_max": max(r["driver"]["cpu_cores"] for r in runs),
    "mem_avail_mib_min": min((min(b["mem"]) for _, b in series if b["mem"]), default=None),
    "pool_empty_claims": empty,
}
res["sustained"] = bool(res["healthy_per_s"] >= 0.97 * rate and flat(res["backlog"]) and flat(res["starting"])
                        and flat(res["stopping"]) and not fails and not guards)
print(json.dumps(res))
