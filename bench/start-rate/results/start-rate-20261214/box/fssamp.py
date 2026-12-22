#!/usr/bin/env python3
"""fssamp.py OUT STOPFILE MOUNT... (as root): once a second until STOPFILE exists, for each btrfs MOUNT one line
`<epoch> <mount> queued <deleted subvolumes the cleaner has not dropped (BTRFS_IOC_SUBVOL_SYNC_WAIT, COUNT)>
commits <commits since the last line> commit_ms <their total ms> max_commit_ms <filesystem max so far>
last_commit_ms <last>`, from /sys/fs/btrfs/<uuid>/commit_stats. A value it cannot read is -1."""
import fcntl, os, struct, subprocess, sys, time

SUBVOL_SYNC_WAIT = 0x40109441  # _IOW(0x94, 65, struct btrfs_ioctl_subvol_wait), 16 bytes
COUNT = 2
out, stopf, mounts = sys.argv[1], sys.argv[2], sys.argv[3:]


def queued(fd):
    buf = bytearray(struct.pack("<QII", 0, COUNT, 0))
    try:
        fcntl.ioctl(fd, SUBVOL_SYNC_WAIT, buf)  # fills buf; the return value is the syscall's rc
    except OSError:
        return -1
    return struct.unpack("<QII", buf)[2]


def stats(path):
    try:
        return {k: int(v) for k, v in (l.split() for l in open(path))}
    except (OSError, ValueError):
        return None


fs = []
for m in mounts:
    uuid = subprocess.run(["findmnt", "-no", "UUID", "--target", m], capture_output=True, text=True).stdout.strip()
    fs.append((m, os.open(m, os.O_RDONLY | os.O_DIRECTORY), f"/sys/fs/btrfs/{uuid}/commit_stats"))
last = {m: stats(p) for m, _, p in fs}
with open(out, "w", buffering=1) as f:
    f.write("# epoch mount queued N commits N commit_ms N max_commit_ms N last_commit_ms N\n")
    while not os.path.exists(stopf):
        time.sleep(1)
        now = time.time()
        for m, fd, p in fs:
            s, l = stats(p), last[m]
            if s and l:
                c, ms = s["commits"] - l["commits"], s["total_commit_ms"] - l["total_commit_ms"]
                mx, lc = s["max_commit_ms"], s["last_commit_ms"]
            else:
                c = ms = mx = lc = -1
            last[m] = s
            f.write(f"{now:.1f} {m} queued {queued(fd)} commits {c} commit_ms {ms} max_commit_ms {mx} last_commit_ms {lc}\n")
