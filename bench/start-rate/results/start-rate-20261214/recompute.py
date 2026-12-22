#!/usr/bin/env python3
"""recompute.py [DIR]: the published numbers of the start-rate campaign, computed again from the files beside this script.

First every cell's olsum.json and cpu.json, by running the campaign's own box/olsum.py and box/cpuper.py on the
samples and /proc/stat rows, and every split.json's total from its stacks. Then each published number: where it was
published, what was published, and what the files give. A row is `same` when the result, rounded as published, is the
published text; `differs` otherwise, and each of those has its reason in DIFFERS. Exits 1 when a cell does not give
its recorded summary, or when the rows that differ are not the ones DIFFERS names.
"""
import functools
import glob
import json
import os
import re
import struct
import subprocess
import sys

D = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
WARM, OFFER = 15, 75
M, SUB, KEY = "cb/results-mladder", "cb/results-subvolsem", "xkey/cb/results-mladder"
P775, P1000, P1000C, P1000D = (f"{r}/cb/results-mladder" for r in ("prof775", "prof1000", "prof1000c", "prof1000d"))
bad, rows = [], []


def path(*p):
    return os.path.join(D, *p)


def side(cell):
    return glob.glob(path(cell, "*.side"))[0]


def read(p):
    with open(p, errors="replace") as f:
        return f.read()


def js(p):
    return json.loads(read(p))


def tool(name, *args):
    r = subprocess.run([sys.executable, "-I", path("box", name), *map(str, args)], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


@functools.lru_cache(None)
def cell(name):
    """The cell's summary, its stores' and its CPU, computed again and compared with the recorded files."""
    s, out, t0 = side(name), side(name)[:-len(".side")], float(read(os.path.join(side(name), "start-at")))
    stores = sorted(glob.glob(out + "/st*")) or [out]
    per = []
    for st in stores:
        got = tool("olsum.py", WARM, OFFER, *sorted(glob.glob(st + "/s[0-9]*")))
        rec = os.path.join(s, os.path.basename(st) if st != out else "", "olsum.json")
        if got != js(rec):
            bad.append(f"{rec}: olsum.py gives another summary")
        per.append(got)
    total = {"healthy": sum(x["healthy_per_s"] for x in per), "sustained": all(x["sustained"] for x in per)}
    rec = js(os.path.join(s, "olsum.json"))
    if abs(rec["healthy_per_s"] - total["healthy"]) > 1e-6 or rec["sustained"] != total["sustained"]:
        bad.append(f"{name}: the stores do not add up to olsum.json")
    cpu = tool("cpuper.py", os.path.join(s, "hoststat.tsv"), os.path.join(s, "olsum.json"), t0 + WARM, t0 + OFFER)
    if cpu != js(os.path.join(s, "cpu.json")):
        bad.append(f"{name}: cpuper.py gives another cpu.json")
    guards = [float(re.search(r"at ([\d.]+) s", g).group(1)) for x in per for g in (x["guard"] or [])]
    return {**total, "per": per, "cpu": cpu, "guard": min(guards) if guards else None}


@functools.lru_cache(None)
def stacks(name):
    """A profile's busy samples as (frames, count), its total, and the CPU-ms per healthy start of n samples."""
    s = []
    for ln in read(path(name + "-split", "folded-busy.txt")).splitlines():
        f, n = ln.rsplit(" ", 1)
        s.append((f.split(";"), int(n)))
    sp, busy = js(path(name + "-split", "split.json")), sum(n for _, n in s)
    w0, w1 = sp["window"]
    t0 = float(read(os.path.join(side(name), "start-at")))
    healthy = sum(1 for p in glob.glob(path(name, "**", "samples.jsonl"), recursive=True) for ln in open(p)
                  if (h := json.loads(ln)["healthy_s"]) is not None and w0 <= t0 + h < w1)
    if busy != sp["busy_samples"] or healthy != sp["starts_healthy"]:
        bad.append(f"{name}: stacks and samples give {busy} busy samples and {healthy} starts, split.json "
                   f"{sp['busy_samples']} and {sp['starts_healthy']}")
    return s, busy, lambda n: n * 1000 / 99 / healthy, healthy / (w1 - w0), sp


def share(name, want, leaf=False):
    s, busy, ms, _, _ = stacks(name)
    n = sum(c for f, c in s if want(f))
    return n, 100 * n / busy, ms(n)


def cores(name):
    """Busy cores of the 192 over the profile's window, from /proc/stat."""
    w0, w1 = stacks(name)[4]["window"]
    ln = read(os.path.join(side(name), "hoststat.tsv")).splitlines()
    col = {k: i for i, k in enumerate(ln[0].split("\t"))}
    r = [x.split("\t") for x in ln[1:]]
    r = [x for x in r if w0 <= float(x[col["t_wall"]]) <= w1]
    d = {k: int(r[-1][col[k]]) - int(r[0][col[k]]) for k in ("user", "nice", "system", "irq", "softirq", "steal", "idle", "iowait")}
    return 192 * (sum(d.values()) - d["idle"] - d["iowait"]) / sum(d.values())


def sidecar(p):
    """{4 KiB page: first touch, tenths of a second plus one} and the recordings of a working-set file."""
    b = open(path(p), "rb").read()
    granules, rec = struct.unpack_from("<Q", b, 32)[0], struct.unpack_from("<Q", b, 72)[0]
    words = (granules + 63) // 64
    t, first = 80 + words * 8, {}
    for i, w in enumerate(struct.unpack_from(f"<{words}Q", b, 80)):
        while w:
            first[i * 64 + (w & -w).bit_length() - 1] = struct.unpack_from("<H", b, t)[0]
            w &= w - 1
            t += 2
    return first, rec


def commits(name):
    """Mean btrfs commit time per store over the window, ms."""
    t0, d = float(read(os.path.join(side(name), "start-at"))), {}
    for ln in read(os.path.join(side(name), "fssamp.tsv")).splitlines()[1:]:
        f = ln.split()
        if WARM <= float(f[0]) - t0 < OFFER:
            a = d.setdefault(f[1], [0, 0])
            a[0] += int(f[5])
            a[1] += int(f[7])
    return [ms / n for n, ms in d.values()]


def disk_p50(name):
    return [int(x) for x in re.findall(r"^SUMMARY .* p50 (\d+)", read(os.path.join(side(name), "disksteps.txt")), re.M)]


def span(xs, fmt):
    return f"{format(min(xs), fmt)}-{format(max(xs), fmt)}"


def row(where, what, published, got):
    rows.append((where, what, str(published), str(got)))


R, P73 = "REPORT.md", "#2573, CLAUDE.md, args.rs"
# ceiling
for name, label, rate, sus, guard in (("M-c1", "500/s, 1 store", "500.0", True, None), ("X2-p2", "700/s, 2 stores", "699.7", True, None),
                                      ("X3-775", "775/s, 3 stores", "629.1", False, "59.9"), ("X3-850", "850/s, 3 stores", "420.1", False, "42"),
                                      ("X3-p2", "1000/s, 3 stores", "192.8", False, "22.5"), ("X3-s1r", "1000/s, 3 stores", "225.7", False, "22.7")):
    c = cell(f"{M}/{name}")
    row(R, f"{name} healthy/s ({label})", rate, f"{c['healthy']:.1f}")
    row(R, f"{name} sustained", sus, c["sustained"])
    if guard:
        row(R, f"{name} first memory guard, s", guard, f"{c['guard']:.{1 if '.' in guard else 0}f}")
row(R, "X2-p2 healthy/s in the 20 s profile window", "699.7", f"{stacks(f'{M}/X2-p2')[3]:.1f}")
row(R, "X3-775 backlog growth per store, 1/s", "20-40", span([x["backlog"]["slope_per_s"] for x in cell(f"{M}/X3-775")["per"]], ".0f"))
row(R, "X3-p2 busy cores of 192, 3 to 18 s", "172", f"{cores(f'{M}/X3-p2'):.0f}")
row(R, "X3-775 busy share of 192 cores", "76%", f"{100 * cell(f'{M}/X3-775')['cpu']['busy_cores'] / 192:.0f}%")
row(R, "X3-775 disk step p50 per store, s", "1.6-3.5", span([x / 1000 for x in disk_p50(f"{M}/X3-775")], ".1f"))
row(R, "X2-p2 disk step p50 per store, ms", "13-21", span(disk_p50(f"{M}/X2-p2"), "d"))
row(R, "X3-775 mean btrfs commit per store, ms", "21-31", span(commits(f"{M}/X3-775"), ".0f"))
# CPU per start
A, B = f"{M}/X2-p2", f"{M}/X3-p2"
row(R, "X2-p2 CPU-ms per start (profile)", "155", f"{share(A, lambda f: True)[2]:.0f}")
for g, name, v in (("fcvm", "fcvm", "40%"), (":#", "threads whose process had exited", "21%"), ("fcvm-netns", "fcvm-netns", "8%"),
                   ("pasta", "pasta", "7%"), ("tokio-rt-worker", "tokio", "6%"), ("firecracker other threads", "firecracker", "6%")):
    row(R, f"X2-p2 share: {name}", v, f"{share(A, lambda f, g=g: f[0] == g or g == 'pasta' and f[0].startswith(g))[1]:.0f}%")
user = lambda c: 100 * next(g["share_of_busy"] * g["user"] for g in stacks(c)[4]["groups"] if g["group"] == "fcvm")  # noqa: E731
row(R, "fcvm user code, share of busy, X2-p2 to X3-p2", "11.3% -> 17.8%", f"{user(A):.1f}% -> {user(B):.1f}%")
tlb = lambda f: re.search(r"^ptep_clear_flush$|flush_tlb|^tlb_flush", f[-1])  # noqa: E731
row(R, "TLB-flush frames, X2-p2 to X3-p2", "1.95% -> 5.80%", f"{share(A, tlb)[1]:.2f}% -> {share(B, tlb)[1]:.2f}%")
slow = lambda f: re.search(r"slowpath|osq_lock|rwsem_spin", f[-1])  # noqa: E731
row(R, "lock slowpaths, CPU-ms per start, X2-p2 and X3-p2", "9 and 9", f"{share(A, slow)[2]:.0f} and {share(B, slow)[2]:.0f}")
text = [int(x) for x in re.findall(r"\.text [0-9a-f]{16} (\d+),", read(path(M, "syms/compare.txt")))]
row(R, "rebuilt fcvm's .text is shorter by, bytes", "6,024", f"{text[0] - text[1]:,}")
# working set
old, grown = sidecar(f"{M}/ws-kept-0625.bin"), sidecar(f"{M}/ws-before-restore.bin")
added = {p: t for p, t in grown[0].items() if p not in old[0]}
one = {p: t for p, t in sidecar(f"{M}/ws-after-x2p2.bin")[0].items() if p not in old[0]}
row(R + ", " + P73, "06:25 set: pages, recordings", "8,883, 0", f"{len(old[0]):,}, {old[1]}")
row(R + ", " + P73, "grown set: pages, recordings", "17,249, 4", f"{len(grown[0]):,}, {grown[1]}")
row(R, "the 06:25 set is a strict subset", True, set(old[0]) < set(grown[0]))
row(R + ", " + P73, "added pages first touched after 2 s", "7,082", f"{sum(t == 0 or t > 20 for t in added.values()):,}")
row(R + ", #2573", "added startup pages", "1,284", f"{sum(0 < t <= 20 for t in added.values()):,}")
row(R + ", #2573", "pages one 60 s cell added, of them in 0.5 s", "857, 855", f"{len(one)}, {sum(0 < t <= 5 for t in one.values())}")
p5, c40, c1 = cell(f"{M}/X0-p5"), cell(f"{M}/X0-c40"), cell(f"{M}/M-c1")
row(R + ", " + P73, "X0-p5 healthy/s", "329", f"{p5['healthy']:.0f}")
row(R + ", " + P73, "X0-p5 CPU-s per start", "0.50", f"{p5['cpu']['cpu_s_per_start']:.2f}")
row(R + ", " + P73, "M-c1 CPU-s per start", "0.17", f"{c1['cpu']['cpu_s_per_start']:.2f}")
row(R + ", " + P73, "X0-p5 was marked for an OOM kill", True, "X0-p5 FAILED: OOM: 1 kills" in read(path(M, "cell-checks.txt")))
row(R + ", #2573", "X0-c40 sustained; healthy/s, p50 ms, CPU-s per start", "True; 500, 68, 0.172",
    f"{c40['sustained']}; {c40['healthy']:.0f}, {c40['per'][0]['spawn_to_healthy_ms']['p50']:.0f}, {c40['cpu']['cpu_s_per_start']:.3f}")
secs = [float(x) for x in read(os.path.join(side(f"{M}/X0-p5"), "handler-seconds.txt")).splitlines()[1:]]
row("#2573", "X0-p5 handlers that ran over 2 s, of all", "16,916 of 31,882", f"{sum(x > 2 for x in secs):,} of {len(secs):,}")
# delete_sem
k5 = cell(f"{SUB}/M-k5w")
row(R, "M-k5w healthy/s, p50 ms against M-c1's", "500.2, 82.9, 67.5",
    f"{k5['healthy']:.1f}, {k5['per'][0]['spawn_to_healthy_ms']['p50']}, {c1['per'][0]['spawn_to_healthy_ms']['p50']}")
row(R, "M-k5w CPU per start over M-c1's", "17%", f"{100 * (k5['cpu']['cpu_s_per_start'] / c1['cpu']['cpu_s_per_start'] - 1):.0f}%")
# 1,000 held
ms = sorted(json.loads(ln)["wall_ms"] for ln in open(path(M, "j40/x0/snap1/snap.jsonl")))
many = js(path(M, "j46/x0/restore/restore.json"))["many"]
row(R, "1,000 held: snapshot p50, ms", "145.5", ms[len(ms) // 2])
row(R, "1,000 held: 100 restores at once, restores/s", "270", f"{many['healthy'] / many['wall_s']:.0f}")
row(R, "1,000 held: 100 restores at once, p50 ms (recorded summary)", "49.6", many["spawn_to_healthy_ms"]["p50"])
gx = [js(p)["guard"] for p in glob.glob(path(M, "j40/x500/xstream/s*/run.json"))]
row(R, "500/s stream: guard floor GiB, s", "24, 44", f"{int(re.search(r'under (\d+)', gx[0]).group(1)) // 1024}, {min(float(re.search(r'at ([\d.]+) s', g).group(1)) for g in gx):.0f}")
# mass delete
ev = [json.loads(ln) for ln in open(path(M, "mass-delete-15000/purge.purge-batches.jsonl"))]
row(R, "mass delete: subvolumes, purge s, cleaner drain s", "15000, 5.93, 3.07", f"{ev[0]['n']}, {ev[0]['batch_s']}, {ev[1]['sync_s']}")
# the rerun
for name, want in (("X0-c40r", "True, 500.1, 99.3 / 230.3, 0.183"), ("X0-key", "True, 502.6, 116.5 / 440.0, 0.166")):
    c, q = cell(f"{KEY}/{name}"), cell(f"{KEY}/{name}")["per"][0]["spawn_to_healthy_ms"]
    row(R, f"{name}: sustained, healthy/s, p50 / p99 ms, CPU-s per start", want, f"{c['sustained']}, {c['healthy']:.1f}, {q['p50']} / {q['p99']}, {c['cpu']['cpu_s_per_start']:.3f}")
row(R, "invalid runs 1 and 2, healthy/s", "69.6, 95.5", ", ".join(f"{cell(f'xkey/run{n}/cb/results-mladder/X0-c40r')['healthy']:.1f}" for n in (1, 2)))
keyed = sidecar(f"{KEY}/ws-keyed-after-X0-key.bin")[0]
row(R, "keyed set: pages; at 2.8-3.0 s; at 91.8 s", "10,074; 0; 0",
    f"{len(keyed):,}; {sum(28 <= t <= 32 for t in keyed.values())}; {sum(915 <= t <= 922 for t in keyed.values())}")
row(R, "unkeyed sidecar, bytes, identical after X0-key", "42,770, True",
    f"{os.path.getsize(path(KEY, 'ws-after-X0-c40r.bin')):,}, {'vs the 17,249-page copy: identical (42770 bytes' in read(path('xkey/cb/plan-j67.log'))}")
row(R, "X0-key CPU per start under X0-c40r's", "9%", f"{100 * (1 - cell(f'{KEY}/X0-key')['cpu']['cpu_s_per_start'] / cell(f'{KEY}/X0-c40r')['cpu']['cpu_s_per_start']):.0f}%")
# the profiles of the following day
S7, S775, ON = f"{P775}/X3-700p", f"{P775}/X3-775p", f"{P1000}/X3-1000on"
row("#2578", "prof775 700/s: healthy/s, CPU-ms per start", "694.0, 189.2", f"{stacks(S7)[3]:.1f}, {share(S7, lambda f: True)[2]:.1f}")
row("#2578", "prof775 775/s: healthy/s, CPU-ms per start", "702.2, 191.4", f"{stacks(S775)[3]:.1f}, {share(S775, lambda f: True)[2]:.1f}")


def spin(c):
    pool = lambda f: any(x.startswith("std::sys::backtrace::__rust_begin_short_backtrace") and "ReplayPool>::start" in x for x in f) \
        and not any("populate" in x or x == "ioctl" or "el0_svc" in x for x in f)  # noqa: E731
    drain = lambda f: f[-1] == "fcvm::uffd::server::drain_events" or "fcvm::uffd::server::drain_events" in f[:-1] \
        and f[f.index("fcvm::uffd::server::drain_events") + 1].startswith("el0t_64_irq")  # noqa: E731
    return share(c, pool)[2], share(c, drain)[2]


row("#2578, CLAUDE.md, server.rs", "ReplayGate spinning, CPU-ms per start, 700/s and 775/s", "27.80 and 25.17 (25 to 28)",
    " and ".join(f"{sum(spin(c)):.2f}" for c in (S7, S775)))
pasta = share(S7, lambda f: f[0].startswith("pasta"))
row("#2580, pasta.rs", "pasta at 700/s, CPU-ms per start, share", "26.13, 13.8%", f"{pasta[2]:.2f}, {pasta[1]:.1f}%")
dump = share(S7, lambda f: any("Rtnl" in x and "dump" in x for x in f) and any("destroy_tcp_sockets" in x for x in f))
row("#2581", "destroy_tcp_sockets at 700/s: samples, CPU-ms per start, share of busy", "15,017, 10.5, 4.8%", f"{dump[0]:,}, {dump[2]:.1f}, {dump[1]:.1f}%")
wait = share(ON, lambda f: any("VmManager>::try_wait" in x for x in f) and any("wait4" in x for x in f))
row("#2587", "try_wait at 1000/s: samples, of busy, share", "25,029, 260,979, 9.6%", f"{wait[0]:,}, {stacks(ON)[1]:,}, {wait[1]:.1f}%")
pool = js(os.path.join(side(f"{P1000}/X0-v4"), "pool-after.json"))
row("#2589", "namespace resets in the 4-8 ms bucket, of all", "24,159 of 37,500", f"{pool['reset_us_log2'][12]:,} of {pool['resets']:,}")
row("#2589", "tcp_diag_dump samples at 1000/s", "2,214", f"{share(ON, lambda f: f[-1] == 'tcp_diag_dump')[0]:,}")
LRU = {"folios_put_refs", "free_pages_and_swap_cache", "__folio_batch_add_and_move", "lru_add_drain_cpu"}
lru = lambda f: f[-1] == "_raw_spin_unlock_irqrestore" and f[-2] in LRU  # noqa: E731
W, L = "#2599, kernel/README.md, the patch", "lru_lock share of busy CPU"
row(W, f"prof1000c 850/s: {L}", "58.7%", f"{share(f'{P1000C}/X3-850p', lru)[1]:.1f}%")
row("#2599", "prof1000c 850/s: samples", "158,053 of 269,041", f"{share(f'{P1000C}/X3-850p', lru)[0]:,} of {stacks(f'{P1000C}/X3-850p')[1]:,}")
row(W, "prof1000c 850/s: healthy/s in the profile window", "725", f"{stacks(f'{P1000C}/X3-850p')[3]:.0f}")
row("#2599", "prof1000c 1000/s: guard, s", "32.9", f"{cell(f'{P1000C}/X3-1000p')['guard']:.1f}")
for c, label, want in ((f"{P1000C}/X3-850p", "prof1000c 850/s", "187.32, 174.5"), (f"{P1000C}/X3-1000on", "prof1000c 1000/s from its start", "165.38, 171.2"),
                       (f"{P1000D}/X3-850p", "prof1000d 850/s", "77.92, 93.5"), (f"{P1000D}/X3-1000p", "prof1000d 1000/s", "82.59, 119.4")):
    row("#2599, #2609" if label.endswith("d 1000/s") else "#2599", f"{label}: CPU-ms per start, busy cores", want, f"{share(c, lambda f: True)[2]:.2f}, {cores(c):.1f}")
for c, label, want in ((f"{P1000C}/X3-1000on", "prof1000c 1000/s", "57.7%"), (f"{P1000D}/X3-850p", "prof1000d 850/s", "10.2%"), (f"{P1000D}/X3-1000p", "prof1000d 1000/s", "9.7%")):
    row("#2599", f"{label}: {L}", want, f"{share(c, lru)[1]:.1f}%")
for c, label, want in ((f"{P1000C}/X0-v4", "prof1000c", "137.1, 69.45"), (f"{P1000D}/X0-v4", "prof1000d", "111.6, 55.80")):
    v = cell(c)["cpu"]
    row("#2599", f"{label} 500/s, 1 store: CPU-ms per start, busy cores", want, f"{1000 * v['cpu_s_per_start']:.1f}, {v['busy_cores']:.2f}")
for c, label, want in ((f"{P1000D}/X3-850p", "prof1000d 850/s", "50853, 43-58, 68-94"), (f"{P1000D}/X3-1000p", "prof1000d 1000/s", "59838, 62-89, 115-192")):
    x = cell(c)
    row("#2599, #2609", f"{label}: healthy starts, p50 and p99 ms per store", want,
        f"{x['cpu']['healthy_starts']}, {span([y['spawn_to_healthy_ms']['p50'] for y in x['per']], '.0f')}, {span([y['spawn_to_healthy_ms']['p99'] for y in x['per']], '.0f')}")
row("#2599", "prof1000d 1000/s: healthy/s, failures", "999.8, 0", f"{cell(f'{P1000D}/X3-1000p')['healthy']:.1f}, {sum(y['failures']['n'] for y in cell(f'{P1000D}/X3-1000p')['per'])}")
row("#2609", "prof1000d 1100/s: guard, s", "43.4", f"{cell(f'{P1000D}/X3-1100p')['guard']:.1f}")

RULE = "the published figure's frame selection was not recorded; the rule here is this script's"
DIFFERS = {
    "X2-p2 healthy/s (700/s, 2 stores)": "699.7 is the rate in the 20 s profile window (next X2-p2 row); the 60 s window gives 699.9",
    "fcvm user code, share of busy, X2-p2 to X3-p2": RULE + ". Both grow by 6.5 points",
    "TLB-flush frames, X2-p2 to X3-p2": RULE,
    "rebuilt fcvm's .text is shorter by, bytes": "an arithmetic slip in the report: compare.txt has 1,733,218 and 1,727,098",
    "ReplayGate spinning, CPU-ms per start, 700/s and 775/s": RULE,
    "destroy_tcp_sockets at 700/s: samples, CPU-ms per start, share of busy":
        "the sample count is the same; 4.8% is of all samples, idle ones included, not of busy CPU, and 10.5 is not 15,017 samples over 13,880 starts",
    "prof1000c 850/s: samples": RULE,
    f"prof1000c 1000/s: {L}": RULE,
    f"prof1000d 850/s: {L}": RULE,
    f"prof1000d 1000/s: {L}": RULE,
}


def main():
    print("| published in | number | published | from the files | |\n|---|---|---|---|---|")
    differ = set()
    for where, what, published, got in rows:
        if published != got:
            differ.add(what)
        print(f"| {where} | {what} | {published} | {got} | {'same' if published == got else 'differs: ' + DIFFERS.get(what, 'NOT EXPLAINED')} |")
    for b in bad:
        print("FAIL:", b)
    for what in sorted(differ ^ set(DIFFERS)):
        print("FAIL:", what, "differs" if what in differ else "no longer differs")
    print(f"\n{len(rows)} numbers, {len(rows) - len(differ)} the same, {len(differ)} differ; "
          f"{len(bad)} cells or profiles do not give their recorded summary")
    return 1 if bad or differ ^ set(DIFFERS) else 0


if __name__ == "__main__":
    sys.exit(main())
