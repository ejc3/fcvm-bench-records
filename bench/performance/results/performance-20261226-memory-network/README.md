Readings behind the clone memory section and the nested network table of PERFORMANCE.md in ejc3/fcvm: one
session on one c8gd.metal-24xl, one boot, kernel 7.3.8-fcvm-43c13c1cb444 (fcvm's host patches), fcvm
6f36db822 with the commit that lets the nested network benchmark set its transfer length.

- `mem.py`: four idle clones per backend of one nginx:alpine snapshot (1 vCPU, 1024 MiB), read 10 s after all
  are healthy, seven runs. Each run takes a fresh snapshot of a cold-booted VM (`FCVM_NO_SNAPSHOT=1`), so
  `snapshot create` records a working set with its probe clone, then measures file, copy and minor from it.
- `mem.jsonl`: one line per run and backend, MiB, summed per clone over its four processes, plus the serve
  process, the host's Shmem before and during, and the pages of the working set the serve loaded.
- `mem2.py`, `mem-prefetch.jsonl`: copy mode on each of those seven snapshots with replay on and then with
  `snapshot serve --uffd-prefetch off`.
- `nested-network.txt`: seven runs of `test_nested_l2_network_fuse` with `FCVM_NET_BENCH_SECS=10`, after one
  run that built the image cache and pre-start snapshot.
- `load.txt`: the load average and kernel recorded before each step.
- `measure.sh`: the order the steps ran in. It also holds steps whose results are not published.

A first memory pass of the same session is not used: it booted baselines through the podman snapshot cache, and
five of its seven snapshots had no recorded working set.
