#!/usr/bin/env python3
"""perfsplit.py: CPU per start split by process from a `perf record -a -g -F HZ` profile of a running cell.

  perf script -f -F comm,pid,tid,ip,sym,dso --show-task-events -i perf.data | \
    perfsplit.py --window window.txt --runs OUTDIR --start-at START_AT --hoststat hoststat.tsv --hz 99 --out DIR

Every sample is one 1/HZ s slice of one CPU. Each is put in a group by its process (the thread-group leader's
comm, from the COMM and FORK records perf writes for every task, those running at the start included):
  fcvm; firecracker vCPU threads (fc_vcpu*) and firecracker's other threads apart; pasta; kworker by the work
  function it was running (the frame process_one_work called); ksoftirqd; swapper split into idle and the
  interrupts it served on idle CPUs; every other process by its leader's comm.
Each sample is kernel, user or guest by its leaf frame's dso. Starts are the clones that became healthy inside the
window (OUTDIR/**/samples.jsonl, healthy_s after START_AT). Writes DIR/split.json, DIR/split.md (CPU-ms per start,
kernel/user/guest shares, then per group the top 25 kernel and top 25 user symbols by inclusive samples) and
DIR/folded.txt (group as the root frame), and checks the sampled busy CPU against hoststat's for the same window."""
import argparse, collections, glob, json, os, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("--window", required=True)
ap.add_argument("--runs", required=True)
ap.add_argument("--start-at", required=True)
ap.add_argument("--hoststat")
ap.add_argument("--hz", type=float, default=99)
ap.add_argument("--out", required=True)
ap.add_argument("--top", type=int, default=25)
ap.add_argument("script", nargs="?", default="-")
a = ap.parse_args()

w = open(a.window).read().split()
w0 = float(w[1]); dur = float(w[3]); w1 = w0 + dur
st = float(open(a.start_at).read().split()[0])

# starts in the window
healthy = spawned = 0
for p in glob.glob(os.path.join(a.runs, "**", "samples.jsonl"), recursive=True):
    for ln in open(p):
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if r.get("healthy_s") is not None and w0 <= st + r["healthy_s"] < w1:
            healthy += 1
        if r.get("spawn_s") is not None and w0 <= st + r["spawn_s"] < w1:
            spawned += 1

HDR = re.compile(r"^(\S.*?)\s+(-?\d+)/(-?\d+)\s*(.*)$")
COMM = re.compile(r"PERF_RECORD_COMM(?: exec)?: (.*):(-?\d+)/(-?\d+)")
FORK = re.compile(r"PERF_RECORD_FORK\((\d+):(\d+)\):\((\d+):(\d+)\)")
IDLE = re.compile(r"idle|wfi|cpu_do_idle|psci_|cpuidle")
leader = {}
samples = collections.Counter()           # group -> samples
mode = collections.defaultdict(collections.Counter)  # group -> kernel/user/guest
incl = {"kernel": collections.defaultdict(collections.Counter), "user": collections.defaultdict(collections.Counter)}
folded = collections.Counter()


def frame(ln):
    p = ln.strip().split(None, 1)
    if len(p) < 2:
        return None, ""
    rest = p[1]
    m = re.match(r"(.*) \((.*)\)$", rest)
    sym, dso = (m.group(1), m.group(2)) if m else (rest, "")
    return re.sub(r"\+0x[0-9a-f]+$", "", sym).replace(";", ":"), dso


def kind(dso):
    if "guest" in dso:
        return "guest"
    return "kernel" if dso.startswith("[kernel") else "user"


def group(comm, pid, tid, frames):
    lead = leader.get(pid, comm)
    if pid == 0 or lead.startswith("swapper") or comm.startswith("swapper"):
        return "swapper (idle)" if frames and IDLE.search(frames[0][0]) else "swapper (interrupts on idle CPUs)"
    if comm.startswith("kworker"):
        for i, (s, _) in enumerate(frames):
            if s == "process_one_work" and i > 0:
                return "kworker: " + frames[i - 1][0]
        return "kworker: (no work function)"
    if comm.startswith("ksoftirqd"):
        return "ksoftirqd"
    # a Firecracker process is named firecracker-<id> by its main thread and fc_* by the others; perf names a process
    # whose COMM record it never saw ":<pid>", which for these is every one that started before the record and
    # exited in it (X0-p5: 61% of busy samples), so its threads' own names decide
    if lead.startswith("firecracker") or comm.startswith(("fc_", "firecracker")) and re.match(r":[0-9]+$", lead) or comm.startswith("fc_vcpu"):
        return "firecracker vCPU threads" if comm.startswith("fc_vcpu") else "firecracker other threads"
    return re.sub(r"[0-9]+$", "#", lead)


def flush(comm, pid, tid, frames):
    g = group(comm, pid, tid, frames)
    samples[g] += 1
    mode[g][kind(frames[0][1]) if frames else "kernel"] += 1
    for k in ("kernel", "user"):
        for s in {s for s, d in frames if kind(d) == k}:
            incl[k][g][s] += 1
    folded[";".join([g] + [s for s, _ in frames[::-1]])] += 1


cur = None
src = sys.stdin if a.script == "-" else open(a.script)
for line in src:
    line = line.rstrip("\n")
    if "PERF_RECORD_" in line and not line.startswith(("\t", " ")):
        m = COMM.search(line)
        if m and m.group(2) == m.group(3):
            leader[int(m.group(2))] = m.group(1)
        m = FORK.search(line)
        if m and m.group(1) == m.group(2) and int(m.group(3)) in leader:
            leader.setdefault(int(m.group(1)), leader[int(m.group(3))])
        continue
    if not line.strip():
        if cur:
            flush(*cur)
        cur = None
        continue
    if line.startswith(("\t", " ")):
        if cur:
            f = frame(line)
            if f[0]:
                cur[3].append(f)
        continue
    m = HDR.match(line)
    if m:
        if cur:
            flush(*cur)
        cur = (m.group(1).strip(), int(m.group(2)), int(m.group(3)), [])
if cur:
    flush(*cur)

tot = sum(samples.values())
idle = samples.get("swapper (idle)", 0)
busy = tot - idle
ms = 1000.0 / a.hz
host = None
if a.hoststat and os.path.exists(a.hoststat):
    import csv
    rows = [r for r in csv.DictReader(open(a.hoststat), delimiter="\t") if w0 <= float(r["t_wall"]) <= w1]
    if len(rows) >= 2:
        f, l = rows[0], rows[-1]
        # /proc/stat's user and nice already include guest and guest_nice, so those two are not added again
        ks = ["user", "nice", "system", "irq", "softirq", "steal"]
        d = {k: int(l[k]) - int(f[k]) for k in ks + ["idle", "iowait", "guest", "guest_nice"]}
        allj = sum(d[k] for k in ks + ["idle", "iowait"]); span = float(l["t_wall"]) - float(f["t_wall"])
        ncpu = os.cpu_count() or 1
        bj = sum(d[k] for k in ks)
        host = {"span_s": round(span, 1), "busy_cores": round(ncpu * bj / allj, 1) if allj else None,
                "guest_share_of_busy": round((d["guest"] + d["guest_nice"]) / bj, 3) if bj else None,
                "system_share_of_busy": round(d["system"] / bj, 3) if bj else None}
out = {"window": [w0, w1], "hz": a.hz, "starts_healthy": healthy, "starts_spawned": spawned,
       "samples": tot, "busy_samples": busy, "sampled_busy_cores": round(busy / a.hz / dur, 1), "host": host,
       "cpu_ms_per_start_total": round(busy * ms / healthy, 2) if healthy else None, "groups": []}
for g, n in samples.most_common():
    mo = mode[g]
    out["groups"].append({"group": g, "samples": n, "cpu_ms_per_start": round(n * ms / healthy, 3) if healthy else None,
                          "share_of_busy": round(n / busy, 4) if busy and g != "swapper (idle)" else None,
                          "kernel": round(mo["kernel"] / n, 3), "user": round(mo["user"] / n, 3), "guest": round(mo["guest"] / n, 3),
                          "top_kernel": incl["kernel"][g].most_common(a.top), "top_user": incl["user"][g].most_common(a.top)})
os.makedirs(a.out, exist_ok=True)
json.dump(out, open(os.path.join(a.out, "split.json"), "w"), indent=1)
with open(os.path.join(a.out, "folded.txt"), "w") as fo:
    for k, v in folded.most_common():
        fo.write(f"{k} {v}\n")
L = [f"window {dur:.0f} s, {healthy} clones healthy in it ({healthy / dur:.1f}/s), {spawned} spawned; {tot} samples at {a.hz:g} Hz, "
     f"{busy} not idle = {out['sampled_busy_cores']} cores sampled busy; hoststat: {host}",
     f"CPU per start, all processes: {out['cpu_ms_per_start_total']} ms", "",
     "| group | CPU-ms per start | share of busy | kernel | user | guest |", "|---|---|---|---|---|---|"]
for g in out["groups"]:
    if g["group"] == "swapper (idle)":
        continue
    L.append(f"| {g['group']} | {g['cpu_ms_per_start']} | {g['share_of_busy']} | {g['kernel']} | {g['user']} | {g['guest']} |")
for g in out["groups"]:
    if g["group"] == "swapper (idle)" or (g["share_of_busy"] or 0) < 0.005:
        continue
    L += ["", f"## {g['group']}: {g['samples']} samples", "", f"top {a.top} kernel symbols (inclusive samples):"]
    L += [f"  {n:7d}  {s}" for s, n in g["top_kernel"]]
    L += [f"top {a.top} user symbols (inclusive samples):"] + [f"  {n:7d}  {s}" for s, n in g["top_user"]]
open(os.path.join(a.out, "split.md"), "w").write("\n".join(L) + "\n")
print(L[0]); print(L[1])
if not healthy or not busy:
    print("PERFSPLIT-FAILED: " + ("no starts in the window" if not healthy else "no samples"))
    sys.exit(1)
