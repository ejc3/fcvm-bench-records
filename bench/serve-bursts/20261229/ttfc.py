#!/usr/bin/env python3
"""One clock for two sandbox servers on one host: `fcvm serve` and a Cube-compatible runtime.

Per sandbox: create over HTTP, run `echo` in it, check its output (time to first command), then
warm commands, then delete. The clock starts just before the create request is sent and stops when
the command's checked output is back. Standard library only; stdout is one JSON line per sandbox.

  ttfc.py fcvm URL IMAGE  --samples 30 [--burst 1 5 10 20 40]
  ttfc.py cube URL TEMPLATE --proxy https://127.0.0.1:443 --samples 30 [--burst ...]
"""
import argparse, base64, concurrent.futures as cf, http.client, json, os, ssl, struct, sys, threading, time
from urllib.parse import urlparse

def connect(url):
    u = urlparse(url)
    if u.scheme == "https":
        return http.client.HTTPSConnection(u.hostname, u.port or 443, timeout=90, context=ssl._create_unverified_context())
    return http.client.HTTPConnection(u.hostname, u.port or 80, timeout=90)

def call(c, method, path, body=None, headers=None):
    data = body if isinstance(body, (bytes, type(None))) else json.dumps(body).encode()
    h = {"Content-Type": "application/json"} if data is not None else {}
    c.request(method, path, body=data, headers={**h, **(headers or {})})
    r = c.getresponse(); raw = r.read()
    return r.status, raw

class Fcvm:
    def __init__(self, a): self.a, self.c = a, connect(a.url)
    def create(self):
        s, raw = call(self.c, "POST", "/v1/sandboxes", {"image": self.a.what, "cpu": self.a.cpu, "memory_mib": self.a.mem, **json.loads(os.environ.get("CREATE_EXTRA", "{}"))})
        d = json.loads(raw)
        if s != 200 or not d.get("success"): raise RuntimeError(f"create {s} {raw[:300]}")
        d = d["data"]; return d.get("sandboxId") or d["sandbox_id"]
    def run(self, sid, cmd):
        s, raw = call(self.c, "POST", f"/s/{sid}/run/command", {"command": cmd})
        if s != 200: raise RuntimeError(f"run {s} {raw[:200]}")
        return json.loads(raw)["data"]["stdout"]
    def kill(self, sid):
        s, raw = call(self.c, "DELETE", f"/v1/sandboxes/{sid}")
        if s not in (200, 204): raise RuntimeError(f"delete {s} {raw[:200]}")

class Cube:
    def __init__(self, a):
        self.a, self.c, self.p = a, connect(a.url), connect(a.proxy)
        self.h = {"X-API-KEY": os.environ.get("CUBE_API_KEY", "e2b_000000")}; self.t = {}
    def create(self):
        s, raw = call(self.c, "POST", "/sandboxes", {"templateID": self.a.what, "timeout": 600}, self.h)
        if s not in (200, 201): raise RuntimeError(f"create {s} {raw[:300]}")
        d = json.loads(raw); self.t[d["sandboxID"]] = (d.get("domain") or "cube.app", d.get("envdAccessToken") or ""); return d["sandboxID"]
    def run(self, sid, cmd):
        dom, tok = self.t[sid]; b = json.dumps({"process": {"cmd": "/bin/sh", "args": ["-c", cmd]}}).encode()
        h = {"Host": f"49983-{sid}.{dom}", "Content-Type": "application/connect+json", "Connect-Protocol-Version": "1"}
        if tok: h["X-Access-Token"] = tok
        end = time.perf_counter() + 15
        while True:  # their create returns before the guest answers, so ask until it does, 5 ms apart as their harness does
            try:
                s, raw = call(self.p, "POST", "/process.Process/Start", struct.pack(">BI", 0, len(b)) + b, h)
                if s == 200: break
                err = f"{s} {raw[:200]}"
            except Exception as e: err = repr(e); self.p.close(); self.p = connect(self.a.proxy)
            if time.perf_counter() > end: raise RuntimeError(f"run {err}")
            time.sleep(0.005)
        out, i = b"", 0
        while i + 5 <= len(raw):
            n = struct.unpack(">I", raw[i+1:i+5])[0]; m = json.loads(raw[i+5:i+5+n] or b"{}"); i += 5 + n
            out += base64.b64decode(m.get("event", {}).get("data", {}).get("stdout", "") or "")
        return out.decode()
    def kill(self, sid): call(self.c, "DELETE", f"/sandboxes/{sid}", None, self.h)

ms = lambda t: round((time.perf_counter() - t) * 1000, 2)
def one(api, warm, tag, hold=None):
    r = dict(tag); n = os.urandom(6).hex(); t = time.perf_counter()
    sid = api.create(); r["create_ms"] = ms(t)
    if api.run(sid, f"echo {n}").strip() != n: raise RuntimeError("wrong output")
    r["ttfc_ms"] = ms(t)
    if warm:
        t = time.perf_counter(); assert api.run(sid, "python3 -c 'print(1+1)'").strip() == "2"; r["first_python_ms"] = ms(t)
        r["echo_ms"], r["python_ms"] = [], []
        for _ in range(warm):
            t = time.perf_counter(); api.run(sid, "echo ok"); r["echo_ms"].append(ms(t))
            t = time.perf_counter(); api.run(sid, "python3 -c 'print(1+1)'"); r["python_ms"].append(ms(t))
    if hold: hold.wait()  # keep every VM of a burst up until the last one has answered
    t = time.perf_counter(); api.kill(sid); r["kill_ms"] = ms(t); return r

p = argparse.ArgumentParser(); p.add_argument("kind"); p.add_argument("url"); p.add_argument("what"); p.add_argument("--proxy", default="https://127.0.0.1:443")
p.add_argument("--samples", type=int, default=30); p.add_argument("--warmups", type=int, default=3); p.add_argument("--warm", type=int, default=2)
p.add_argument("--burst", type=int, nargs="*", default=[]); p.add_argument("--density", type=int, nargs="*", default=[]); p.add_argument("--rounds", type=int, default=3); p.add_argument("--cpu", type=int, default=2); p.add_argument("--mem", type=int, default=512)
a = p.parse_args(); make = {"fcvm": Fcvm, "cube": Cube}[a.kind]
say = lambda r: print(json.dumps({"kind": a.kind, **r}), flush=True)
api = make(a)
for i in range(a.warmups + a.samples): say(one(api, a.warm, {"suite": "one", "i": i, "warmup": i < a.warmups}))
for n in a.burst:
    for rnd in range(a.rounds + 1):
        apis = [make(a) for _ in range(n)]
        for x in apis:
            for c in (x.c, getattr(x, "p", None)):
                if c: c.connect()
        b, ok, end = threading.Barrier(n), [], []
        def job(x):
            def held(): end.append(time.perf_counter()); b.wait()
            h = type("H", (), {"wait": staticmethod(held)})
            try: return one(x, 0, {}, h)
            except Exception as e:
                b.abort(); return {"error": repr(e)[:300]}
        t0 = time.perf_counter()
        with cf.ThreadPoolExecutor(n) as ex: rows = list(ex.map(job, apis))
        good = [r for r in rows if "error" not in r]
        say({"suite": "burst", "n": n, "round": rnd, "warmup": rnd == 0, "ok": len(good), "wall_ms": round((max(end) - t0) * 1000, 1) if end else None,
             "ttfc_ms": [r["ttfc_ms"] for r in good], "errors": [r["error"] for r in rows if "error" in r][:3]})
        time.sleep(1)

def used_mib():  # what the host lost, page cache not counted: MemTotal - MemAvailable, as their suite 3 reads it
    m = {l.split(":")[0]: int(l.split()[1]) for l in open("/proc/meminfo")}
    return (m["MemTotal"] - m["MemAvailable"]) / 1024
if a.density:
    time.sleep(5); base = used_mib(); live = []
    for n in a.density:
        def up(_):
            x = make(a); return x, x.create()
        with cf.ThreadPoolExecutor(8) as ex: live += list(ex.map(up, range(n - len(live))))
        for x, sid in live: assert x.run(sid, "echo ok").strip() == "ok"
        time.sleep(5); say({"suite": "density", "n": n, "used_mib": round(used_mib() - base, 1), "per_vm_mib": round((used_mib() - base) / n, 1)})
    with cf.ThreadPoolExecutor(8) as ex: list(ex.map(lambda v: v[0].kill(v[1]), live))
