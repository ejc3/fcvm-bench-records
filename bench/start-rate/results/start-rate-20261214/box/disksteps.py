#!/usr/bin/env python3
"""disksteps.py T0 OUT_DIR...: the clone's own disk step (fcvm's 'created the disk directory as a btrfs subvolume
snapshot' line, duration_ms), per second since epoch T0, from the clone logs under each OUT_DIR (s*/clones/*.log).
Prints, per OUT_DIR, 't_s n mean_ms p99_ms max_ms' rows and a SUMMARY line over all of it."""
import datetime, glob, os, re, sys

t0 = float(sys.argv[1])
pat = re.compile(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d+)Z .*created the disk directory as a btrfs subvolume snapshot.*duration_ms=(\d+)")
for d in sys.argv[2:]:
    sec = {}
    for f in glob.glob(os.path.join(d, "s*", "clones", "*.log")):
        for l in open(f, errors="replace"):
            m = pat.search(l)
            if m:
                ts = datetime.datetime.fromisoformat(m.group(1)[:26]).replace(tzinfo=datetime.timezone.utc).timestamp()
                sec.setdefault(int(ts - t0), []).append(int(m.group(2)))
    print(f"# {d}\nt_s\tn\tmean_ms\tp99_ms\tmax_ms")
    allv = []
    for t in sorted(sec):
        v = sorted(sec[t]); allv += v
        print(f"{t}\t{len(v)}\t{sum(v) / len(v):.0f}\t{v[min(len(v) - 1, int(.99 * len(v)))]}\t{v[-1]}")
    allv.sort()
    print(f"SUMMARY {os.path.basename(d.rstrip('/'))} disk_steps {len(allv)}"
          + (f" p50 {allv[len(allv) // 2]} p99 {allv[min(len(allv) - 1, int(.99 * len(allv)))]} max {allv[-1]} ms" if allv else ""))
