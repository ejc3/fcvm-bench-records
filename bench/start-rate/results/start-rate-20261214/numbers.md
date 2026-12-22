| published in | number | published | from the files | |
|---|---|---|---|---|
| REPORT.md | M-c1 healthy/s (500/s, 1 store) | 500.0 | 500.0 | same |
| REPORT.md | M-c1 sustained | True | True | same |
| REPORT.md | X2-p2 healthy/s (700/s, 2 stores) | 699.7 | 699.9 | differs: 699.7 is the rate in the 20 s profile window (next X2-p2 row); the 60 s window gives 699.9 |
| REPORT.md | X2-p2 sustained | True | True | same |
| REPORT.md | X3-775 healthy/s (775/s, 3 stores) | 629.1 | 629.1 | same |
| REPORT.md | X3-775 sustained | False | False | same |
| REPORT.md | X3-775 first memory guard, s | 59.9 | 59.9 | same |
| REPORT.md | X3-850 healthy/s (850/s, 3 stores) | 420.1 | 420.1 | same |
| REPORT.md | X3-850 sustained | False | False | same |
| REPORT.md | X3-850 first memory guard, s | 42 | 42 | same |
| REPORT.md | X3-p2 healthy/s (1000/s, 3 stores) | 192.8 | 192.8 | same |
| REPORT.md | X3-p2 sustained | False | False | same |
| REPORT.md | X3-p2 first memory guard, s | 22.5 | 22.5 | same |
| REPORT.md | X3-s1r healthy/s (1000/s, 3 stores) | 225.7 | 225.7 | same |
| REPORT.md | X3-s1r sustained | False | False | same |
| REPORT.md | X3-s1r first memory guard, s | 22.7 | 22.7 | same |
| REPORT.md | X2-p2 healthy/s in the 20 s profile window | 699.7 | 699.7 | same |
| REPORT.md | X3-775 backlog growth per store, 1/s | 20-40 | 20-40 | same |
| REPORT.md | X3-p2 busy cores of 192, 3 to 18 s | 172 | 172 | same |
| REPORT.md | X3-775 busy share of 192 cores | 76% | 76% | same |
| REPORT.md | X3-775 disk step p50 per store, s | 1.6-3.5 | 1.6-3.5 | same |
| REPORT.md | X2-p2 disk step p50 per store, ms | 13-21 | 13-21 | same |
| REPORT.md | X3-775 mean btrfs commit per store, ms | 21-31 | 21-31 | same |
| REPORT.md | X2-p2 CPU-ms per start (profile) | 155 | 155 | same |
| REPORT.md | X2-p2 share: fcvm | 40% | 40% | same |
| REPORT.md | X2-p2 share: threads whose process had exited | 21% | 21% | same |
| REPORT.md | X2-p2 share: fcvm-netns | 8% | 8% | same |
| REPORT.md | X2-p2 share: pasta | 7% | 7% | same |
| REPORT.md | X2-p2 share: tokio | 6% | 6% | same |
| REPORT.md | X2-p2 share: firecracker | 6% | 6% | same |
| REPORT.md | fcvm user code, share of busy, X2-p2 to X3-p2 | 11.3% -> 17.8% | 13.1% -> 19.6% | differs: the published figure's frame selection was not recorded; the rule here is this script's. Both grow by 6.5 points |
| REPORT.md | TLB-flush frames, X2-p2 to X3-p2 | 1.95% -> 5.80% | 1.94% -> 5.78% | differs: the published figure's frame selection was not recorded; the rule here is this script's |
| REPORT.md | lock slowpaths, CPU-ms per start, X2-p2 and X3-p2 | 9 and 9 | 9 and 9 | same |
| REPORT.md | rebuilt fcvm's .text is shorter by, bytes | 6,024 | 6,120 | differs: an arithmetic slip in the report: compare.txt has 1,733,218 and 1,727,098 |
| REPORT.md, #2573, CLAUDE.md, args.rs | 06:25 set: pages, recordings | 8,883, 0 | 8,883, 0 | same |
| REPORT.md, #2573, CLAUDE.md, args.rs | grown set: pages, recordings | 17,249, 4 | 17,249, 4 | same |
| REPORT.md | the 06:25 set is a strict subset | True | True | same |
| REPORT.md, #2573, CLAUDE.md, args.rs | added pages first touched after 2 s | 7,082 | 7,082 | same |
| REPORT.md, #2573 | added startup pages | 1,284 | 1,284 | same |
| REPORT.md, #2573 | pages one 60 s cell added, of them in 0.5 s | 857, 855 | 857, 855 | same |
| REPORT.md, #2573, CLAUDE.md, args.rs | X0-p5 healthy/s | 329 | 329 | same |
| REPORT.md, #2573, CLAUDE.md, args.rs | X0-p5 CPU-s per start | 0.50 | 0.50 | same |
| REPORT.md, #2573, CLAUDE.md, args.rs | M-c1 CPU-s per start | 0.17 | 0.17 | same |
| REPORT.md, #2573, CLAUDE.md, args.rs | X0-p5 was marked for an OOM kill | True | True | same |
| REPORT.md, #2573 | X0-c40 sustained; healthy/s, p50 ms, CPU-s per start | True; 500, 68, 0.172 | True; 500, 68, 0.172 | same |
| #2573 | X0-p5 handlers that ran over 2 s, of all | 16,916 of 31,882 | 16,916 of 31,882 | same |
| REPORT.md | M-k5w healthy/s, p50 ms against M-c1's | 500.2, 82.9, 67.5 | 500.2, 82.9, 67.5 | same |
| REPORT.md | M-k5w CPU per start over M-c1's | 17% | 17% | same |
| REPORT.md | 1,000 held: snapshot p50, ms | 145.5 | 145.5 | same |
| REPORT.md | 1,000 held: 100 restores at once, restores/s | 270 | 270 | same |
| REPORT.md | 1,000 held: 100 restores at once, p50 ms (recorded summary) | 49.6 | 49.6 | same |
| REPORT.md | 500/s stream: guard floor GiB, s | 24, 44 | 24, 44 | same |
| REPORT.md | mass delete: subvolumes, purge s, cleaner drain s | 15000, 5.93, 3.07 | 15000, 5.93, 3.07 | same |
| REPORT.md | X0-c40r: sustained, healthy/s, p50 / p99 ms, CPU-s per start | True, 500.1, 99.3 / 230.3, 0.183 | True, 500.1, 99.3 / 230.3, 0.183 | same |
| REPORT.md | X0-key: sustained, healthy/s, p50 / p99 ms, CPU-s per start | True, 502.6, 116.5 / 440.0, 0.166 | True, 502.6, 116.5 / 440.0, 0.166 | same |
| REPORT.md | invalid runs 1 and 2, healthy/s | 69.6, 95.5 | 69.6, 95.5 | same |
| REPORT.md | keyed set: pages; at 2.8-3.0 s; at 91.8 s | 10,074; 0; 0 | 10,074; 0; 0 | same |
| REPORT.md | unkeyed sidecar, bytes, identical after X0-key | 42,770, True | 42,770, True | same |
| REPORT.md | X0-key CPU per start under X0-c40r's | 9% | 9% | same |
| #2578 | prof775 700/s: healthy/s, CPU-ms per start | 694.0, 189.2 | 694.0, 189.2 | same |
| #2578 | prof775 775/s: healthy/s, CPU-ms per start | 702.2, 191.4 | 702.2, 191.4 | same |
| #2578, CLAUDE.md, server.rs | ReplayGate spinning, CPU-ms per start, 700/s and 775/s | 27.80 and 25.17 (25 to 28) | 27.55 and 24.87 | differs: the published figure's frame selection was not recorded; the rule here is this script's |
| #2580, pasta.rs | pasta at 700/s, CPU-ms per start, share | 26.13, 13.8% | 26.13, 13.8% | same |
| #2581 | destroy_tcp_sockets at 700/s: samples, CPU-ms per start, share of busy | 15,017, 10.5, 4.8% | 15,017, 10.9, 5.8% | differs: the sample count is the same; 4.8% is of all samples, idle ones included, not of busy CPU, and 10.5 is not 15,017 samples over 13,880 starts |
| #2587 | try_wait at 1000/s: samples, of busy, share | 25,029, 260,979, 9.6% | 25,029, 260,979, 9.6% | same |
| #2589 | namespace resets in the 4-8 ms bucket, of all | 24,159 of 37,500 | 24,159 of 37,500 | same |
| #2589 | tcp_diag_dump samples at 1000/s | 2,214 | 2,214 | same |
| #2599, kernel/README.md, the patch | prof1000c 850/s: lru_lock share of busy CPU | 58.7% | 58.7% | same |
| #2599 | prof1000c 850/s: samples | 158,053 of 269,041 | 157,802 of 269,041 | differs: the published figure's frame selection was not recorded; the rule here is this script's |
| #2599, kernel/README.md, the patch | prof1000c 850/s: healthy/s in the profile window | 725 | 725 | same |
| #2599 | prof1000c 1000/s: guard, s | 32.9 | 32.9 | same |
| #2599 | prof1000c 850/s: CPU-ms per start, busy cores | 187.32, 174.5 | 187.32, 174.5 | same |
| #2599 | prof1000c 1000/s from its start: CPU-ms per start, busy cores | 165.38, 171.2 | 165.38, 171.2 | same |
| #2599 | prof1000d 850/s: CPU-ms per start, busy cores | 77.92, 93.5 | 77.92, 93.5 | same |
| #2599, #2609 | prof1000d 1000/s: CPU-ms per start, busy cores | 82.59, 119.4 | 82.59, 119.4 | same |
| #2599 | prof1000c 1000/s: lru_lock share of busy CPU | 57.7% | 56.4% | differs: the published figure's frame selection was not recorded; the rule here is this script's |
| #2599 | prof1000d 850/s: lru_lock share of busy CPU | 10.2% | 10.4% | differs: the published figure's frame selection was not recorded; the rule here is this script's |
| #2599 | prof1000d 1000/s: lru_lock share of busy CPU | 9.7% | 9.8% | differs: the published figure's frame selection was not recorded; the rule here is this script's |
| #2599 | prof1000c 500/s, 1 store: CPU-ms per start, busy cores | 137.1, 69.45 | 137.1, 69.45 | same |
| #2599 | prof1000d 500/s, 1 store: CPU-ms per start, busy cores | 111.6, 55.80 | 111.6, 55.80 | same |
| #2599, #2609 | prof1000d 850/s: healthy starts, p50 and p99 ms per store | 50853, 43-58, 68-94 | 50853, 43-58, 68-94 | same |
| #2599, #2609 | prof1000d 1000/s: healthy starts, p50 and p99 ms per store | 59838, 62-89, 115-192 | 59838, 62-89, 115-192 | same |
| #2599 | prof1000d 1000/s: healthy/s, failures | 999.8, 0 | 999.8, 0 | same |
| #2609 | prof1000d 1100/s: guard, s | 43.4 | 43.4 | same |

84 numbers, 74 the same, 10 differ; 0 cells or profiles do not give their recorded summary
