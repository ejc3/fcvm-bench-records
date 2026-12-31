# Starting a VM: boot or restore, on Linux and on Bloody Kernel (2026-12-30)

The same disk, agent and Firecracker (fcvm's build) under three guest kernels, on one AWS g4dn.metal (x86, 96 CPUs). Each VM has 2 vCPUs and 512 MiB and no network. The clock runs from starting the Firecracker process until a command run in the VM has answered.

| guest kernel | cold boot | restored from a snapshot |
|---|---:|---:|
| Linux 7, fcvm's guest kernel | 136.6 ms (132.8 to 138.9) | **12.0 ms** (10.9 to 13.3) |
| Linux 6.1.155, from Firecracker's CI | 110.9 ms (107.8 to 112.6) | 12.2 ms (10.5 to 13.8) |
| [Bloody Kernel](https://bloodykernel.useland.dev) v0.1.1 | 26.3 ms (25.1 to 27.8) | 10.4 ms (8.6 to 11.4) |

Medians, with the lowest and highest in brackets. Cold boots: 10 for each kernel, running `true`. Restores: 50 for each kernel, 10 from each of 5 snapshots, running `echo hi`. A snapshot is taken after the VM has booted and run a few commands, and a restore reads it from the host's page cache. The first boot and the first two restores of each snapshot are left out.

Commands inside the restored VMs, medians of 50:

| guest kernel | 100 process starts | `python3 -c pass` | `git status` |
|---|---:|---:|---:|
| Linux 7 | 42.2 ms | 11.6 ms | 6.0 ms |
| Linux 6.1 | 38.5 ms | 11.7 ms | 6.4 ms |
| Bloody Kernel | 19.4 ms | 11.0 ms | 8.5 ms |

These are bare Firecracker VMs. With [fcvm](https://github.com/ejc3/fcvm) around them there is also a container and a network to set up; its README has those times.

`kb.py` is the benchmark, `agent.c` the program that runs the commands, `disk.sh` what built the disk, and `full.jsonl` has every measurement (`first_ms` is the restore, `cold_ms` the boot, `ours_nomit` is Linux 7 with `mitigations=off`).
