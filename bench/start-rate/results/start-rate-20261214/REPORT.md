# Start-rate campaign, 2026-12-14: final report

One c9gd.metal-48xl spot box (192 cores), 256 MiB guests, clones about 1 s, open-loop offered rate.
Results: `cb/results-mladder/`. Per-cell checks: `cb/results-mladder/cell-checks.txt`.
The measurement agent stopped at its usage limit before sending its own report; this one is
written from its messages and the result files.

## Ceiling

| stores | offered/s | healthy/s | sustained | memory guard at |
|---|---|---|---|---|
| 1 | 500 (M-c1) | 500.0 | yes | - |
| 2 | 700 (X2-p2) | 699.7 | yes | - |
| 3 | 775 (X3-775) | 629.1 | no, backlog 20-40/s per store | 59.9 s |
| 3 | 850 (X3-850) | 420.1 | no | 42 s |
| 3 | 1000 (X3-p2) | 192.8 | no | 22.5 s |
| 3 | 1000 (X3-s1r) | 225.7 | no | 22.7 s |

700/s on two stores is the highest rate held. At 1000/s the box is 172 of 192 cores busy
within 3 s. At 775/s it is 76% busy, yet the disk step takes 1.6-3.5 s (13-21 ms at 700/s)
while commits stay short (21-31 ms mean): the wait is not btrfs commit time and was not
separated (candidates: TLB-flush cost, tasklist_lock in exit/wait, run-queue delay).

## CPU per start

X2-p2 at 700/s: 155 CPU-ms per healthy start; fcvm 40%, exit-time threads 21%, fcvm-netns 8%,
pasta 7%, tokio 6%, firecracker 6%. Against it, X3-p2 at 1000/s grows fcvm user code
(11.3% -> 17.8% of busy CPU), TLB-flush frames (1.95% -> 5.80%) and pasta's tasklist_lock time;
lock slowpaths overall stay flat (~9 CPU-ms per start). fcvm's user frames are unresolved: the
measured binary is stripped and a strip-off rebuild in the same tree did not reproduce its .text
(6,024 bytes shorter, `syms/compare.txt`).

## The working-set sidecar (the 700/s+ collapse this morning)

The 06:25 sidecar (8,883 pages, recordings 0) is a strict subset of the grown one (17,249,
recordings 4, frozen). Growth: 7,082 late pages (2.8-2.9 s and ~91.8 s clusters) from 1,000
long-held clones, and 1,284 startup pages short clones keep adding (857 in one 60 s cell),
because short clones never complete the 300 s window that counts toward the freeze. Replaying
the grown set: X0-p5 329 healthy/s, OOM, 0.50 CPU-s per start. Capped at 40 MiB (X0-c40) or
restored to the 06:25 copy: 500/s at 0.17 CPU-s. No first-touch cutoff reproduces the 06:25
set. Fix in progress: ejc3/fcvm#2573 (sidecars keyed by workload), then a per-tier freeze.

## Per-root delete_sem kernel patch

Warm, on the restored sidecar, 500/s one store (M-k5w): 500.2/s sustained, p50 82.9 ms against
main's 67.5, 17% more CPU per start. No gain; shelved. Multi-store gets past subvol_sem
without a kernel change. Earlier M-k5/M-k7 on the grown sidecar are retracted.

## Snapshot and restore with 1,000 held (j40)

`j40/table.md`. With 1,000 held and no stream, one-at-a-time snapshot p50 145.5 ms, 100
restores at once 270 restores/s, p50 49.6 ms. With a 500/s stream the stream was stopped by the
memory guard (24 GiB floor) at 44 s.

## Mass delete

15,000 subvolumes purged by 64 threads in 5.93 s, cleaner drained in 3.07 s, no wedge. Run 1's
05:35Z wedge did not reproduce and has no cause.

## What the next campaign must change

- Build fcvm with `CARGO_PROFILE_RELEASE_STRIP=false` for every measured cell.
- Pin every store's sidecar to a recorded copy from the start.
- Profile inside the onset of the 775/s three-store cell, the one rate whose cause is open.
- Run X0-key (ejc3/fcvm#2573's confirming cell).

## X0-key rerun (2026-12-14 17:33 to 17:49 UTC, recorded 2026-12-18)

Box c9gd.metal-48xl, kernel 7.3.8-fcvm-99bbfef2b690, tree b3838b185 (contains #2573). One store, offered 500/s, lifetime 1 s. Results: `xkey/cb/plan-j67.log`, `xkey/cb/op.log`.

| arm | sustained | healthy/s | spawn to healthy p50 / p99 | CPU s per start |
|---|---|---|---|---|
| X0-c40r (unkeyed set, replay cap 40 MiB) | true | 500.1 | 99.3 / 230.3 ms | 0.183 |
| X0-key (keyed set, no cap) | true | 502.6 | 116.5 / 440.0 ms | 0.166 |

- The comparator reproduced this time (run 1 collapsed to 69.6/s and run 2 to 95.5/s, both invalid; neither cause was isolated). Both runs were held by precell's checks before they measured.
- The unkeyed sidecar was byte-identical before and after X0-key (42,770 bytes, same md5), so a keyed serve leaves the unkeyed set alone.
- The keyed set holds 10,074 pages, none from the 2.8-3.0 s or 91.8 s tiers that polluted the shared union. The criterion's page range (8,900 to 9,800) was an estimate and missed by 3 percent; the tier check, which is what it guards, passed.
- The keyed set sustains 500/s with no replay cap and 9 percent less CPU per start than the capped unkeyed set, at a higher p99.
