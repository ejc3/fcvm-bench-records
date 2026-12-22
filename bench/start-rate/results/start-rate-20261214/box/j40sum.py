#!/usr/bin/env python3
"""j40sum.py DIR ROW...: job 40's table. Per row (DIR/ROW): snapshot create one at a time (wall p50/p99 and the
phases), 50 at once (creates/s, wall p50/p99), the first restore (cold serve plus run to healthy), the replay
restore, 100 restores at once (p50/p99, restores/s), the segment's own start stream (healthy/s, p50/p99, failures,
offered X, and the driver's memory guard if it stopped the stream), held clones alive, and clones not healthy after their snapshot. Writes DIR/table.md and DIR/table.json.
Beside the health-marker restore times, the restore acknowledgement read from the clones' own logs (fcvm's elapsed ms
at "VM lifecycle ready"): first, replay, and p50/p99 of the restores at once.
--restore ROW=PATH takes ROW's restore from PATH (a later job's rerun) instead of DIR/ROW/restore; the row is marked."""
import glob, json, os, re, sys

d = sys.argv[1]
rows, over = [], {}
for x in sys.argv[2:]:
    if x.startswith("--restore="):
        r, p = x[len("--restore="):].split("=", 1)
        over[r] = p
    else:
        rows.append(x)

READY = "VM lifecycle ready"


def ack_ms(path):
    try:
        for ln in open(path, errors="replace"):
            if READY in ln:
                m = re.match(r"\s*([0-9.]+)\s", ln)
                return float(m.group(1)) if m else None
    except OSError:
        pass
    return None


def acks(rdir):
    first = [p for p in glob.glob(os.path.join(rdir, "*-r1.log"))]
    rep = [p for p in glob.glob(os.path.join(rdir, "*-r2.log"))]
    many = [a for a in (ack_ms(p) for p in sorted(glob.glob(os.path.join(rdir, "*-m[0-9][0-9][0-9].log")))) if a is not None]
    return {"first_ms": ack_ms(first[0]) if first else None, "replay_ms": ack_ms(rep[0]) if rep else None,
            "many": pct(many), "many_n": len(glob.glob(os.path.join(rdir, "*-m[0-9][0-9][0-9].log")))}


def jl(p):
    try:
        return json.load(open(p))
    except (OSError, ValueError):
        return None


def pct(v):
    if not v:
        return None
    v = sorted(v)
    q = lambda x: v[min(len(v) - 1, int(x * len(v)))]  # noqa: E731
    return {"n": len(v), "p50": round(q(.5), 1), "p99": round(q(.99), 1)}


def stream(rd):
    w = jl(os.path.join(rd, "window.json"))
    if not w or not w.get("x"):
        return {"x": 0}
    a, b = w["meas0_s"], w["meas1_s"]
    rows, guards = [], []
    for s in sorted(os.listdir(os.path.join(rd, "xstream"))) if os.path.isdir(os.path.join(rd, "xstream")) else []:
        p = os.path.join(rd, "xstream", s, "samples.jsonl")
        if os.path.exists(p):
            rows += [json.loads(ln) for ln in open(p)]
        g = (jl(os.path.join(rd, "xstream", s, "run.json")) or {}).get("guard")
        if g:
            guards.append(f"{s}: {g}")
    due = [r for r in rows if r["due_s"] is not None and a <= r["due_s"] < b]
    h = [r for r in rows if r["healthy_s"] is not None and a <= r["healthy_s"] < b]
    lat = [(r["healthy_s"] - r["due_s"]) * 1000 for r in due if r["healthy_s"] is not None]
    return {"x": w["x"], "window_s": round(b - a, 1), "offered_per_s": round(len(due) / (b - a), 1) if b > a else None,
            "healthy_per_s": round(len(h) / (b - a), 1) if b > a else None, "due_to_healthy_ms": pct(lat),
            "failures": sum(1 for r in due if r["error"]), "first_errors": sorted({r["error"] for r in due if r["error"]})[:3],
            "guard": guards}


out = []
for r in rows:
    rd = os.path.join(d, r)
    rdir = over.get(r, os.path.join(rd, "restore"))
    s1, s50, rs = jl(os.path.join(rd, "snap1", "snap.json")), jl(os.path.join(rd, "snap50", "snap.json")), jl(os.path.join(rdir, "restore.json"))
    seg = jl(os.path.join(rd, "segment.json")) or {}
    out.append({"row": r, "snap1": s1, "snap50": s50, "restore": rs, "restore_dir": rdir, "restore_rerun": r in over,
                "ack": acks(rdir), "stream": stream(rd), "segment": seg})
json.dump(out, open(os.path.join(d, "table.json"), "w"), indent=1)


def f(x, *k):
    for kk in k:
        if x is None:
            return "-"
        x = x.get(kk) if isinstance(x, dict) else None
    return "-" if x is None else str(x)


hdr = ("| row | held alive (start/end) | snapshot one at a time, ms p50/p99 | of which pause+save+disk+resume p50 | 50 at once: creates/s, ms p50/p99 "
       "| not healthy after | first restore ms (serve + run) | replay restore ms | 100 at once: ms p50/p99, restores/s "
       "| restore ack ms: first, replay, at once p50/p99 | segment X: healthy/s, ms p50/p99, failures |")
lines = [hdr, "|" + "---|" * hdr.count(" | ") + "---|"]
for o in out:
    s1, s50, rs, st, sg = o["snap1"], o["snap50"], o["restore"], o["stream"], o["segment"]
    ph = "-"
    if s1:
        try:
            ph = "{}+{}+{}+{}".format(*(s1[k]["p50"] for k in ("pause_ms", "save_ms", "disk_ms", "resume_ms")))
        except (KeyError, TypeError):
            ph = "-"
    nh = (s1 or {}).get("picked", 0) - (s1 or {}).get("healthy_after", 0) + (s50 or {}).get("picked", 0) - (s50 or {}).get("healthy_after", 0)
    seg = "-" if not st.get("x") else f"X={st['x']}: {st['healthy_per_s']}/s, {f(st, 'due_to_healthy_ms', 'p50')}/{f(st, 'due_to_healthy_ms', 'p99')}, {st['failures']}"
    if st.get("guard"):
        seg += f" (offered {st['offered_per_s']}/s: the driver's memory guard stopped the stream, {'; '.join(st['guard'])})"
    ak = o["ack"]
    ack = f"{f(ak, 'first_ms')}, {f(ak, 'replay_ms')}, {f(ak, 'many', 'p50')}/{f(ak, 'many', 'p99')} (n {f(ak, 'many', 'n')})"
    lines.append(f"| {o['row']}{' (restore rerun)' if o['restore_rerun'] else ''} | {sg.get('held_start', '-')}/{sg.get('held_end', '-')} | {f(s1, 'wall_ms', 'p50')}/{f(s1, 'wall_ms', 'p99')} | {ph} "
                 f"| {f(s50, 'per_s')}, {f(s50, 'wall_ms', 'p50')}/{f(s50, 'wall_ms', 'p99')} | {nh} "
                 f"| {f(rs, 'first_restore_ms')} ({f(rs, 'serve_ms')} + {f(rs, 'first_run_ms')}) | {f(rs, 'replay_run_ms')} "
                 f"| {f(rs, 'many', 'spawn_to_healthy_ms', 'p50')}/{f(rs, 'many', 'spawn_to_healthy_ms', 'p99')}, {f(rs, 'many', 'per_s')} | {ack} | {seg} |")
open(os.path.join(d, "table.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
