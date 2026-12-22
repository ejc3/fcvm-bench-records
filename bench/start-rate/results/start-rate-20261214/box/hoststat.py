#!/usr/bin/env python3
"""/proc/stat cpu line (all ten columns, jiffies), procs_running/blocked, loadavg, MemAvailable every 0.2 s,
stamped with wall and CLOCK_MONOTONIC. Runs until SIGTERM."""
import os, signal, subprocess, sys, time
stop = False
def _stop(*_):
    global stop; stop = True
signal.signal(signal.SIGTERM, _stop); signal.signal(signal.SIGINT, _stop)
try:
    DEV = os.path.basename(subprocess.run(["findmnt", "-no", "SOURCE", "/mnt/fcvm-btrfs"], stdout=subprocess.PIPE, text=True).stdout.strip())
except Exception:
    DEV = ""
def store():
    """in-flight reads, in-flight writes, read I/Os, read sectors, write I/Os, write sectors of the store's device; Dirty and Writeback kB."""
    out = ["0"] * 8
    try:
        a = open(f"/sys/block/{DEV}/inflight").read().split(); b = open(f"/sys/block/{DEV}/stat").read().split()
        out[:6] = [a[0], a[1], b[0], b[2], b[4], b[6]]
    except OSError: pass
    try:
        for ln in open("/proc/meminfo"):
            if ln.startswith("Dirty:"): out[6] = ln.split()[1]
            elif ln.startswith("Writeback:"): out[7] = ln.split()[1]
    except OSError: pass
    return out
with open(sys.argv[1], "w") as fh:
    fh.write("t_wall\tt_mono_ns\tuser\tnice\tsystem\tidle\tiowait\tirq\tsoftirq\tsteal\tguest\tguest_nice\tprocs_running\tprocs_blocked\tload1\tmem_avail_mib\tinfl_r\tinfl_w\trd_ios\trd_sect\twr_ios\twr_sect\tdirty_kb\twriteback_kb\n")
    while not stop:
        t = time.time(); m = time.monotonic_ns()
        run = blk = "0"
        with open("/proc/stat") as f:
            for line in f:
                if line.startswith("cpu "): v = line.split()[1:11]
                elif line.startswith("procs_running"): run = line.split()[1]
                elif line.startswith("procs_blocked"): blk = line.split()[1]
        with open("/proc/loadavg") as f: load1 = f.read().split()[0]
        with open("/proc/meminfo") as f: ma = next(ln for ln in f if ln.startswith("MemAvailable")).split()[1]
        fh.write(f"{t:.3f}\t{m}\t" + "\t".join(v) + f"\t{run}\t{blk}\t{load1}\t{int(ma)//1024}\t" + "\t".join(store()) + "\n"); fh.flush()
        time.sleep(max(0.0, 0.2 - (time.time() - t)))
