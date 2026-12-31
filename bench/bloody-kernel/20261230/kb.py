#!/usr/bin/env python3
"""kb.py [--snaps 5] [--clones 10] [--many 40]: the same disk, agent and Firecracker under each guest kernel, restored from a snapshot. One JSON line per clone."""
import argparse, http.client, json, os, shutil, socket, statistics as st, subprocess, sys, time
a = argparse.ArgumentParser(); a.add_argument('--fc', required=True); a.add_argument('--snaps', type=int, default=5); a.add_argument('--clones', type=int, default=10); a.add_argument('--many', type=int, default=40); a.add_argument('--only', default=''); a.add_argument('--out', default=os.path.expanduser('~/out/kb.jsonl')); o = a.parse_args()
H = os.path.expanduser('~/kb'); W = '/mnt/fcvm-btrfs/kb'; os.makedirs(W, exist_ok=True); os.makedirs(os.path.dirname(o.out), exist_ok=True)
BASE = 'console=ttyS0 reboot=k panic=1 pci=off quiet'; LIN = ' i8042.noaux i8042.nomux i8042.nopnp i8042.dumbkbd nomodule tsc=reliable no_timer_check random.trust_cpu=on'; END = ' root=/dev/vda ro init=/agent'
K = {'ours': ('linux7', BASE + LIN + END), 'ours_nomit': ('linux7', BASE + LIN + ' mitigations=off' + END), 'linux61': ('linux61', BASE + LIN + END), 'bloody': ('bloody', BASE + END)}
class C(http.client.HTTPConnection):
    def __init__(s, p): super().__init__('localhost'); s.p = p
    def connect(s): s.sock = socket.socket(socket.AF_UNIX); s.sock.connect(s.p)
class VM:
    def __init__(s, name):
        s.d = f'{W}/{name}'; shutil.rmtree(s.d, ignore_errors=True); os.makedirs(s.d); s.t0 = time.perf_counter(); s.log = open(s.d + '/log', 'wb')
        s.p = subprocess.Popen([o.fc, '--api-sock', s.d + '/api', '--id', name.replace('_', '-')], stdin=subprocess.DEVNULL, stdout=s.log, stderr=s.log)
        while not os.path.exists(s.d + '/api'): time.sleep(.0002); s.p.poll() is None or sys.exit('firecracker died: ' + open(s.d + '/log').read()[-500:])
        for _ in range(500):
            try: s.c = C(s.d + '/api'); s.c.connect(); break
            except OSError: time.sleep(.0002)
    def api(s, m, path, body):
        s.c.request(m, path, json.dumps(body), {'Content-Type': 'application/json'}); r = s.c.getresponse(); t = r.read()
        if r.status >= 300: raise RuntimeError(f'{path}: {r.status} {t.decode()[:300]}')
    def run(s, cmd, limit=60):
        "ms until the command's end, its output and exit status; retries until the agent listens"
        t = time.perf_counter(); end = t + limit
        while True:
            try:
                x = socket.socket(socket.AF_UNIX); x.settimeout(1); x.connect(s.d + '/v'); x.sendall(b'CONNECT 5000\n'); h = b''
                while not h.endswith(b'\n'):
                    b = x.recv(1)
                    if not b: raise OSError('closed')
                    h += b
                x.settimeout(limit); break
            except OSError:
                x.close(); s.again = getattr(s, 'again', 0) + 1
                if time.perf_counter() > end: raise RuntimeError('no agent: ' + open(s.d + '/log', errors='replace').read()[-700:])
                time.sleep(.0005)
        x.sendall(cmd.encode() + b'\n'); out = b''
        while True:
            b = x.recv(65536)
            if not b: break
            out += b
        x.close(); body, _, e = out.rpartition(b'\0EXIT '); return (time.perf_counter() - t) * 1000, body.decode(errors='replace'), int(e or 255)
    def since(s): return (time.perf_counter() - s.t0) * 1000
    def kill(s): s.p.kill(); s.p.wait(); s.log.close(); shutil.rmtree(s.d, ignore_errors=True)
def boot(k, name):
    f, args = K[k]; v = VM(name)
    v.api('PUT', '/machine-config', {'vcpu_count': 2, 'mem_size_mib': 512}); v.api('PUT', '/boot-source', {'kernel_image_path': f'{H}/{f}', 'boot_args': args})
    v.api('PUT', '/drives/root', {'drive_id': 'root', 'path_on_host': H + '/disk.ext4', 'is_root_device': True, 'is_read_only': True})
    v.api('PUT', '/vsock', {'guest_cid': 3, 'uds_path': v.d + '/v'}); v.api('PUT', '/actions', {'action_type': 'InstanceStart'})
    while b'AGENT-READY' not in open(v.d + '/log', 'rb').read():  # a kernel may drop a connection made before that instead of refusing it
        if v.since() > 30000: raise RuntimeError('no agent: ' + open(v.d + '/log', errors='replace').read()[-900:])
        time.sleep(.0005)
    return v
def restore(k, i, name):
    v = VM(name); s = f'{W}/snap-{k}-{i}'
    v.api('PUT', '/snapshot/load', {'snapshot_path': s + '/vm', 'mem_backend': {'backend_type': 'File', 'backend_path': s + '/mem'}, 'resume_vm': True, 'vsock_override': {'uds_path': v.d + '/v'}}); return v
CMDS = [('py1', 'python3 -c pass'), ('py2', 'python3 -c pass'), ('py3', 'python3 -c pass'), ('json', "python3 -c 'import json; print(len(json.dumps(json.loads(\"[1,2,3]\"))))'"), ('true100', 'i=0; while [ $i -lt 100 ]; do /bin/true; i=$((i+1)); done'),
        ('gitstatus1', 'cd /project && git status --short'), ('gitstatus2', 'cd /project && git status --short'), ('find', "find /project -name '*.py' | wc -l"), ('cpu', "python3 -c 'print(sum(i*i for i in range(3000000)))'")]
def mem_kb(pids):
    r = {'Pss': 0, 'Private_Dirty': 0, 'Private_Clean': 0}
    for p in pids:
        for l in open(f'/proc/{p}/smaps_rollup'):
            w = l.split()
            if w[0][:-1] in r: r[w[0][:-1]] += int(w[1])
    return r
def avail(): return int(next(l for l in open('/proc/meminfo') if l.startswith('MemAvailable')).split()[1])
rec = open(o.out, 'a')
def put(**x): rec.write(json.dumps(x) + '\n'); rec.flush()
names = [k for k in K if not o.only or k in o.only.split(',')]; answers = {}
for i in range(o.snaps):
    for k in names[i % len(names):] + names[:i % len(names)]:
        colds = []
        for j in range(3):
            v = boot(k, f'b{j}'); v.run('true'); colds.append(v.since())
            if j < 2: v.kill()
        for n, c in CMDS[:4] + CMDS[5:8]: v.run(c)  # what an image that has been used holds in its page cache
        time.sleep(2); s = f'{W}/snap-{k}-{i}'; shutil.rmtree(s, ignore_errors=True); os.makedirs(s)
        v.api('PATCH', '/vm', {'state': 'Paused'}); v.api('PUT', '/snapshot/create', {'snapshot_type': 'Full', 'snapshot_path': s + '/vm', 'mem_file_path': s + '/mem'}); hwm = [int(l.split()[1]) for l in open(f'/proc/{v.p.pid}/status') if l.startswith('VmHWM')][0]; v.kill()
        put(kind='boot', k=k, snap=i, cold_ms=colds[1:], booted_kb=hwm)
        for j in range(o.clones + 2):
            v = restore(k, i, f'c{j}'); r = v.run('echo hi'); first = v.since(); r[1] == 'hi\n' or sys.exit(f'{k}: said {r}'); row = {'again': getattr(v, 'again', 0), 'first_ms': first, 'echo': v.run('echo hi')[0]}
            for n, c in CMDS:
                t, out, e = v.run(c); row[n] = t
                if e or answers.setdefault(n, out) != out: put(kind='differs', k=k, cmd=n, exit=e, out=out[:200])
            v.kill()
            if j >= 2: put(kind='clone', k=k, snap=i, **row)
        time.sleep(1); before = avail(); vs = []
        for j in range(o.many): v = restore(k, i, f'm{j}'); v.run('echo hi'); vs.append(v)
        pids = [v.p.pid for v in vs]; time.sleep(8); m = {'idle': (mem_kb(pids), before - avail())}
        for v in vs: v.run('python3 -c pass')
        time.sleep(3); m['python'] = (mem_kb(pids), before - avail())
        t0 = {p: sum(map(int, open(f'/proc/{p}/stat').read().rsplit(')', 1)[1].split()[11:13])) for p in pids}; time.sleep(10); cpu = sum(sum(map(int, open(f'/proc/{p}/stat').read().rsplit(')', 1)[1].split()[11:13])) - t0[p] for p in pids)
        put(kind='mem', k=k, snap=i, n=o.many, idle=m['idle'], python=m['python'], idle_cpu_ms_per_s=cpu * 10 / 10 / o.many)
        for v in vs: v.kill()
        shutil.rmtree(s); print(time.strftime('%T'), i, k, 'done', flush=True)
print('KB_DONE')
