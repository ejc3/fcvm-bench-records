#!/usr/bin/env python3
"""UFFD copy mode with working-set replay on and then off (snapshot serve --uffd-prefetch off), on each
snapshot mem.py left: four idle clones, read 10 s after all are healthy."""
import json, os, re, signal, subprocess, sys, time

FCVM = "/mnt/fcvm-btrfs/src/fcvm/target/release/fcvm"
reps, out = int(sys.argv[1]), sys.argv[2]
logs = os.path.join(out, "mem-logs")
os.makedirs(logs, exist_ok=True)


def spawn(name, args):
    f = open(os.path.join(logs, name + ".log"), "w")
    return subprocess.Popen([FCVM, *args], stdout=f, stderr=subprocess.STDOUT, start_new_session=True)


def vms():
    return json.loads(subprocess.check_output([FCVM, "ls", "--json"]))


def wait(what, cond, limit=120):
    end = time.time() + limit
    while time.time() < end:
        v = cond()
        if v:
            return v
        time.sleep(0.2)
    raise SystemExit("timed out waiting for " + what)


def healthy(p):
    if p.poll() is not None:
        raise SystemExit("fcvm exited early: pid %d" % p.pid)
    return any(v["pid"] == p.pid and v["health_status"] == "healthy" for v in vms())


def stop(p):
    p.send_signal(signal.SIGTERM)
    p.wait(timeout=120)


def set_pages(name):
    text = open(os.path.join(logs, name + ".log")).read()
    found = re.findall(r'"working_set_pages":(\d+)', re.sub(r"\x1b\[[0-9;]*m", "", text))
    return int(found[0]) if found else None


def quiet():
    wait("no fcvm or firecracker process",
         lambda: subprocess.run(["pgrep", "^(fcvm|firecracker|pasta)"]).returncode != 0)


def shmem():
    for line in open("/proc/meminfo"):
        if line.startswith("Shmem:"):
            return round(int(line.split()[1]) / 1024, 1)


def descendants(root):
    kids = {}
    for d in os.listdir("/proc"):
        if d.isdigit():
            try:
                st = open("/proc/%s/stat" % d).read()
            except OSError:
                continue
            kids.setdefault(int(st.rsplit(")", 1)[1].split()[1]), []).append(int(d))
    res, todo = [], [root]
    while todo:
        p = todo.pop()
        res.append(p)
        todo += kids.get(p, [])
    return res


KEYS = ["Rss", "Pss", "Shared_Clean", "Private_Clean", "Private_Dirty"]


def rollup(pid):
    text = subprocess.check_output(["sudo", "cat", "/proc/%d/smaps_rollup" % pid], text=True)
    vals = {l.split(":")[0]: int(l.split()[1]) for l in text.splitlines()[1:]}
    return {k: vals[k] / 1024 for k in KEYS}


def total(pids):
    rows = [rollup(p) for p in pids]
    d = {k: round(sum(r[k] for r in rows), 1) for k in KEYS}
    d["procs"] = len(pids)
    return d


for rep in range(1, reps + 1):
    snap = "mem-snap-%d" % rep
    for prefetch in ("on", "off"):
        quiet()
        time.sleep(2)
        args = ["snapshot", "serve", snap] + (["--uffd-prefetch", "off"] if prefetch == "off" else [])
        serve = spawn("ab-serve-%s-%d" % (prefetch, rep), args)
        wait("serve", lambda: any(v["pid"] == serve.pid for v in vms()))
        time.sleep(1)
        clones = [spawn("ab-%s-%d-%d" % (prefetch, rep, i), ["snapshot", "run", "--pid", str(serve.pid), "--name", "a-%s-%d-%d" % (prefetch, rep, i)])
                  for i in range(4)]
        for c in clones:
            wait("clone", lambda: healthy(c))
        time.sleep(10)
        load = os.getloadavg()[0]
        per = [total(descendants(c.pid)) for c in clones]
        row = {"rep": rep, "mode": "copy", "prefetch": prefetch, "n": 4,
               "sum": {k: round(sum(c[k] for c in per), 1) for k in KEYS + ["procs"]},
               "clones": per, "serve": total([serve.pid]), "host_shmem_mib": shmem(), "load1": load,
               "working_set_pages": set_pages("ab-serve-%s-%d" % (prefetch, rep))}
        with open(os.path.join(out, "mem-prefetch.jsonl"), "a") as f:
            f.write(json.dumps(row) + "\n")
        print(rep, prefetch, row["sum"], flush=True)
        for c in clones:
            stop(c)
        stop(serve)
