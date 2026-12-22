#!/usr/bin/env python3
"""cpuper.py HOSTSTAT_TSV OLSUM_JSON T_FROM T_TO: the whole host's busy CPU over [T_FROM, T_TO) (epoch seconds) from
hoststat.tsv's /proc/stat columns (everything but idle and iowait), and that per healthy start in the window
(olsum's healthy_per_s times the window). Prints one JSON object."""
import json
import os
import sys

st, ol, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
tck = os.sysconf("SC_CLK_TCK")
rows = []
with open(st) as fh:
    head = fh.readline().rstrip("\n").split("\t")
    col = {k: i for i, k in enumerate(head)}
    for ln in fh:
        f = ln.rstrip("\n").split("\t")
        try:
            t = float(f[col["t_wall"]])
            v = [int(f[col[k]]) for k in ("user", "nice", "system", "idle", "iowait", "irq", "softirq", "steal")]
        except (ValueError, IndexError, KeyError):
            continue
        rows.append((t, v))
w = [r for r in rows if a <= r[0] < b]
out = {"window_s": b - a, "samples": len(w)}
if len(w) >= 2:
    d = [y - x for x, y in zip(w[0][1], w[-1][1])]
    busy = (sum(d) - d[3] - d[4]) / tck
    span = w[-1][0] - w[0][0]
    out.update(busy_cpu_s=round(busy, 1), busy_cores=round(busy / span, 2), span_s=round(span, 2),
               system_share=round(d[2] / max(1, sum(d) - d[3] - d[4]), 3))
    try:
        h = json.load(open(ol))["healthy_per_s"] * span
        out.update(healthy_starts=round(h), cpu_s_per_start=round(busy / h, 4) if h else None)
    except (OSError, ValueError, KeyError, TypeError) as e:
        out["olsum_error"] = str(e)
print(json.dumps(out))
