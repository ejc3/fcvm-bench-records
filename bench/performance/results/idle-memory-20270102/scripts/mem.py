#!/usr/bin/env python3
"""mem.py CASE URL BASE N...: host memory per VM for N idle clones of one snapshot through `fcvm serve`. One JSON line for each N.
`host`: what the host lost (MemTotal - MemAvailable) since BASE, which `mem.py base FILE` wrote with the server up and no VM; `all`: the same
with the mapped page cache counted too (MemFree, after dropping the caches). `procs`: Private_Dirty and processes per VM, by command name."""
import sys, os, json, time, glob, collections, subprocess as sp, concurrent.futures as cf
here = os.path.dirname(os.path.abspath(__file__))
CASES = {  # image, MiB, command, health check
    "idle": ("docker.io/library/alpine:3.22", 512, None, None, None),
    "nginx": ("docker.io/library/nginx:1.29-alpine", 512, "nginx -g 'daemon off;'", 80, "nginx"),
    "nginx2g": ("docker.io/library/nginx:1.29-alpine", 2048, "nginx -g 'daemon off;'", 80, "nginx"),
    "python": ("docker.io/library/python:3.13-alpine", 512, "python3 -m http.server 8000", 8000, "Directory listing")}
def info():
    sp.run("sync; echo 3 | sudo tee /proc/sys/vm/drop_caches > /dev/null", shell=True, check=True); time.sleep(2)
    m = {l.split(":")[0]: int(l.split()[1]) / 1024 for l in open("/proc/meminfo")}; return {"host": m["MemTotal"] - m["MemAvailable"], "all": m["MemTotal"] - m["MemFree"]}
def procs():
    d = collections.defaultdict(lambda: [0, 0.])
    for p in glob.glob("/proc/[0-9]*"):
        try: c = open(p + "/comm").read().strip(); r = open(p + "/smaps_rollup").read()
        except OSError: continue
        d[c][0] += 1; d[c][1] += sum(int(l.split()[1]) for l in r.splitlines() if l.startswith("Private_Dirty")) / 1024
    return d
if sys.argv[1] == "base": json.dump({**info(), "procs": procs()}, open(sys.argv[2], "w")); sys.exit()
case, url, basef, *ns = sys.argv[1:]; image, mem, command, port, text = CASES[case]; base = json.load(open(basef))
if command: os.environ["CREATE_EXTRA"] = json.dumps({"command": command, "health_check": f"http://localhost:{port}/"})
src = open(f"{here}/ttfc.py").read(); sys.argv = ["ttfc", "fcvm", url, image, "--samples", "0", "--warmups", "0", "--cpu", "1", "--mem", str(mem)]; exec(compile(src, "ttfc", "exec"))
def up(_): x = make(a); return x, x.create()
def check(v):
    assert v[0].run(v[1], "echo ok").strip() == "ok"
    if port:
        got = v[0].run(v[1], f"wget -qO- http://127.0.0.1:{port}/")
        assert text in got, got[:200]
live = []
with cf.ThreadPoolExecutor(8) as ex:
    for n in map(int, ns):
        new = list(ex.map(up, range(n - len(live)))); list(ex.map(check, new)); live += new; time.sleep(10)
        m, p = info(), procs()
        print(json.dumps({"case": case, "mib": mem, "n": n, **{k: round((m[k] - base[k]) / n, 2) for k in m},
            "procs": {c: [round((v[0] - base["procs"].get(c, [0, 0])[0]) / n, 2), round((v[1] - base["procs"].get(c, [0, 0])[1]) / n, 2)] for c, v in p.items() if abs(v[1] - base["procs"].get(c, [0, 0])[1]) / n > .05}}), flush=True)
    list(ex.map(lambda v: v[0].kill(v[1]), live))
