Readings behind PERFORMANCE.md in ejc3/fcvm: one session on 2026-12-26, one c8gd.metal-24xl, kernel 7.3.8 with fcvm's host patches, fcvm 23959310f.

- `mem.jsonl`: four idle clones per backend, MiB, summed per clone over its four processes, plus the serve process and the host's Shmem
- `disk.txt`: the three disk copy commands
- `clone-latency.txt`: `bench/clone-latency.sh`, 40 clones
- `start-rate-c1-*`, `start-rate-c10-*`: `make bench-start-rate-run`, one and ten clones at a time
- `fuse-medians-ns.txt`: Criterion medians with confidence bounds, ns
- `nested-bench.txt`: result lines of ten runs of `test_nested_l2_with_benchmarks`
- `nested-network.txt`: the iperf3 results of `test_nested_l2_network_fuse`
