#!/usr/bin/env python3
"""redact.py ARCHIVE OUT [--keep-identifiers]: the public copy of the start-rate campaign of 2026-12-14.

ARCHIVE is the campaign's own directory, which is not public. Copies the files SELECT names to OUT at the same
relative paths, with the identifiers in RULES replaced, and writes two files taken from larger ones that are left
out: identities.txt (kernel, fcvm and Firecracker builds of each run) and X0-p5's handler-seconds.txt (how long the
memory server served each clone, from its 50 MB log). Prints how many values each rule replaced, never a value.
Refuses to write a file that still matches FORBIDDEN.

--keep-identifiers copies the same selection without the replacements, to show that recompute.py prints the same
from both. That copy is not for publication.
"""
import collections
import glob
import os
import re
import sys

UUID = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
RULES = [
    ("boot id, machine id or partition id", re.compile(r"\b" + UUID + r"\b"), "<id>"),
    ("boot id in a socket path", re.compile(r"\bboot-[0-9a-f]{16}\b"), "boot-<id>"),
    ("shortened boot id", re.compile(r"(?<=\bboot )[0-9a-f]{8}\b"), "<id>"),
    ("data directory hash in a socket path", re.compile(r"(?<=/run/fcvm-1000/)[0-9a-f]{16}\b"), "<id>"),
    ("service invocation id", re.compile(r'(?<="user_invocation": ")[0-9a-f]{32}\b'), "<id>"),
    ("cloud resource id", re.compile(r"\b(?:i|eni|vol|snap|sg|subnet|lt|ami|vpc)-[0-9a-f]{8,17}\b"), "<id>"),
    ("home directory", re.compile(r"/home/[a-z][a-z0-9_-]*"), "<home>"),
]
FORBIDDEN = [
    re.compile(r"\b" + UUID + r"\b"), re.compile(r"\bboot[- ][0-9a-f]{8}"), re.compile(r"/home/[a-z]"),
    re.compile(r"\b(?:i|eni|vol|snap|sg|subnet|lt|ami|vpc)-[0-9a-f]{8,17}\b"), re.compile(r"\bip-\d+-\d+-\d+-\d+\b"),
    re.compile(r"\barn:aws"), re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"), re.compile(r"-----BEGIN"),
    re.compile(r"\b(?:gh[pousr]_|github_pat_|sk-|xox[abp]-)[A-Za-z0-9_-]{16,}"),
    re.compile(r"\b(?:[0-9a-f]{2}:){5}[0-9a-f]{2}\b"), re.compile(r"\b(?!user@\d+\.service)[\w.+-]+@[\w-]+\.[a-z]{2,}"),
]
BINARY = (".bin",)

OUT_FILES = ["samples.jsonl", "alive.jsonl", "pool.jsonl", "run.json"]
SIDE_FILES = ["olsum.json", "cpu.json", "hoststat.tsv", "start-at", "arm-note.txt", "uname-r.txt", "disksteps.txt",
              "fssamp.tsv", "oom-at-check.txt", "run.rc", "quiet.json", "pool-after.json", "profile/window.txt",
              "st*/olsum.json", "st*/start-at", "st*/pool-after.json"]
SPLIT_FILES = ["-split.log", "-split/split.json", "-split/split.md", "-split/folded-busy.txt"]
MAIN, SUB = "cb/results-mladder", "cb/results-subvolsem"
RUNS = {MAIN: "M-c1 X0-p5 X0-c40 X2-p2 X3-775 X3-850 X3-p2 X3-s1r", SUB: "M-k5w",
        "xkey/cb/results-mladder": "X0-c40r X0-key",
        "xkey/run1/cb/results-mladder": "X0-c40r", "xkey/run2/cb/results-mladder": "X0-c40r",
        "prof775/cb/results-mladder": "X3-700p X3-775p", "prof1000/cb/results-mladder": "X0-v4 X3-1000on",
        "prof1000c/cb/results-mladder": "X0-v4 X3-850p X3-1000on X3-1000p",
        "prof1000d/cb/results-mladder": "X0-v4 X3-850p X3-1000p X3-1100p"}
SPLITS = [f"{MAIN}/X2-p2", f"{MAIN}/X3-p2", "prof775/cb/results-mladder/X3-700p", "prof775/cb/results-mladder/X3-775p",
          "prof1000/cb/results-mladder/X3-1000on", "prof1000c/cb/results-mladder/X3-850p",
          "prof1000c/cb/results-mladder/X3-1000on", "prof1000d/cb/results-mladder/X3-850p",
          "prof1000d/cb/results-mladder/X3-1000p"]
SELECT = ["REPORT.md",
          *(f"box/{s}" for s in ("openloop.py", "hoststat.py", "fssamp.py", "profile.sh", "olsum.py", "cpuper.py",
                                 "disksteps.py", "perfsplit.py", "j40ops.py", "j40sum.py", "purge.py", "subvolbench2.py")),
          "xkey/cb/box/xkeycheck.py",
          *(f"{r}/cell-checks.txt" for r in RUNS),
          *(f"{r}/{c}/*{s}/{f}" for r, cs in RUNS.items() for c in cs.split() for s in ("", "/s*", "/st*/s*") for f in OUT_FILES if s),
          *(f"{r}/{c}/*.side/{f}" for r, cs in RUNS.items() for c in cs.split() for f in SIDE_FILES),
          *(c + f for c in SPLITS for f in SPLIT_FILES),
          *(f"{MAIN}/{f}" for f in ("ws-kept-0625.bin", "ws-kept-0625.txt", "ws-before-restore.bin", "ws-after-c40.bin",
                                    "ws-after-x2p2.bin", "syms/compare.txt", "mass-delete-15000/*", "j40/table.md",
                                    "j40/table.json", "j40/x0/snap1/snap.json", "j40/x0/snap1/snap.jsonl",
                                    "j40/x0/segment.json", "j40/x500/window.json", "j40/x500/xstream/s*/run.json",
                                    "j40/x500/xstream/s*/samples.jsonl", "j46/x0/restore/restore.json")),
          *(f"xkey/cb/{f}" for f in ("plan-j67.log", "op.log", "results-mladder/xkeycheck.txt", "results-mladder/ws*.bin",
                                     "results-mladder/X0-*.vmstat-delta"))]
P5 = f"{MAIN}/X0-p5/ol-r500-l1.side"


def redact(text, counts):
    for name, rx, sub in RULES:
        text, n = rx.subn(sub, text)
        counts[name] += n
    return text


def handler_seconds(archive):
    out = ["# seconds each clone's page-fault handler ran, one line per clone, from the memory server's 'VM exited' lines"]
    with open(os.path.join(archive, P5, "serve.log"), errors="replace") as f:
        out += [m.group(1) for m in (re.search(r'VM exited vm_id=.*elapsed_secs="([\d.]+)"', ln) for ln in f) if m]
    return "\n".join(out) + "\n"


def identities(archive):
    out = ["Every run: one c9gd.metal-48xl spot instance (192 cores), 256 MiB guests.", ""]
    for run in ("cb", "xkey/cb", "xkey/run1/cb", "xkey/run2/cb", "prof775/cb", "prof1000/cb", "prof1000c/cb", "prof1000d/cb"):
        read = lambda p: open(os.path.join(archive, run, p)).read()  # noqa: E731
        kernels = {open(p).read().strip() for p in glob.glob(os.path.join(archive, run, "results-mladder/X*/*.side/uname-r.txt"))}
        build = os.path.join(archive, run, "build-M.log")
        m = re.search(r"BUILD-OK M (\w+) dirty (\d+) fcvm (\w+)", open(build).read()) if os.path.exists(build) else None
        out.append(f"{run}: instance {read('box-type.txt').strip()}; kernel {' '.join(sorted(kernels))}; "
                   f"fcvm commit {re.search(r'SHA_M=(\w+)', read('shas.env')).group(1)}; "
                   + (f"fcvm binary sha256 {m.group(3)}... (dirty files {m.group(2)})" if m else "fcvm binary sha256 not recorded"))
        pins = {ln.strip() for p in glob.glob(os.path.join(archive, run, "results-mladder/host-*.txt"))
                for ln in open(p, errors="replace") if ln.startswith("firecracker pin:")}
        out += [f"  {p}" for p in sorted(pins)]
    return "\n".join(out) + "\n"


def main():
    args = [a for a in sys.argv[1:] if a != "--keep-identifiers"]
    keep = "--keep-identifiers" in sys.argv
    archive, dest = args
    if os.path.exists(dest):
        raise SystemExit(f"{dest} exists")
    paths, empty = set(), []
    for pattern in SELECT:
        found = [p for p in glob.glob(os.path.join(archive, pattern)) if os.path.isfile(p)]
        paths.update(os.path.relpath(p, archive) for p in found)
    for run, cells in RUNS.items():
        for c in cells.split():
            if not any(p.startswith(f"{run}/{c}/") and p.endswith("samples.jsonl") for p in paths):
                empty.append(f"{run}/{c}")
    if empty:
        raise SystemExit(f"no samples selected for {empty}")
    files = {}
    counts = collections.Counter({name: 0 for name, _, _ in RULES})
    for p in sorted(paths):
        with open(os.path.join(archive, p), "rb") as f:
            files[p] = f.read()
    files["identities.txt"] = identities(archive).encode()
    files[f"{P5}/handler-seconds.txt"] = handler_seconds(archive).encode()
    total = 0
    for p, data in files.items():
        if not p.endswith(BINARY):
            text = data.decode("utf-8")
            if not keep:
                text = redact(text, counts)
                for rx in FORBIDDEN:
                    if rx.search(text):
                        raise SystemExit(f"refusing {p}: it still matches {rx.pattern}")
            data = text.encode()
        out = os.path.join(dest, p)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "wb") as f:
            f.write(data)
        total += len(data)
    print(f"{len(files)} files, {total} bytes")
    if not keep:
        for name, n in counts.items():
            print(f"  {name}: {n} replaced")


if __name__ == "__main__":
    main()
