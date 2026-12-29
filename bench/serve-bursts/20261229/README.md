# 100 sandboxes at once from `fcvm serve`

Each row is one burst: 100 sandboxes created at once, timed until every one had answered its first command (`ms`).
Host: g4dn.metal (96 hardware threads, x86), fcvm's host kernel, the store on local NVMe with btrfs, 512 MiB VMs, the
TUN stack, 128 ready networks. Image: `cube-sandbox/sandbox-code`. No start failed. The scripts are the ones that ran.

## `snapshots/`: why some snapshots start slower

2026-12-29 UTC, one boot, fcvm at the tree of ejc3/fcvm commit 81996c5a3, VM states on tmpfs. The image's own Python server. Ten startup snapshots made one after
another, then five passes over all ten in rotated order, three bursts each (`slow.sh`; pass `n` runs without write sets,
`s` with logging on, `k` under `perf stat`).

The same snapshots were slow on every pass. Over the four passes with write sets the medians run from 282 to 395 ms, and
they follow the size of the snapshot's write set file, the pages a VM writes in the 2 s after its restore (correlation
0.92; the sets hold 28.0 to 38.2 MiB). Why the sets differ is not known yet.

What keeping VM states on disk costs is in `bench/corevelos/20261229/runtime-*.jsonl`.
