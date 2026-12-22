# Start rate, campaign of 2026-12-14

The evidence behind fcvm's start-rate numbers: how many snapshot clones of a 256 MiB guest one
c9gd.metal-48xl (192 cores) starts and stops per second, on one, two and three btrfs stores.
`REPORT.md` is the campaign's own report, unchanged. The directories are the campaign's own, so
the paths the report names are paths here.

```bash
python3 recompute.py        # every published number, computed again from these files
```

`numbers.md` is its output. 74 of 84 numbers come out as published. The other ten are listed with
their reasons: one is a slip in the report (the rebuilt binary's `.text` is 6,120 bytes shorter,
not 6,024), one names the profile window's rate in a table of 60 s windows, one took its share
from all samples instead of the busy ones, and seven are profile shares whose exact selection of
frames was not written down (the rule here gives figures within 2 points of each).

| directory | what | cited by |
|---|---|---|
| `cb/` | the campaign: one, two and three stores at 500 to 1000 starts/s, the working-set growth, 1,000 held clones, the mass delete; `cb/results-subvolsem` is the kernel with a `delete_sem` per root | `REPORT.md`, fcvm #2573 |
| `xkey/cb/` | the rerun with a keyed working set, 17:33 to 17:49 UTC | `REPORT.md` |
| `xkey/run1/`, `xkey/run2/` | its two invalid attempts | `REPORT.md` |
| `prof775/` | CPU profiles at 700 and 775 starts/s | fcvm #2578, #2580, #2581 |
| `prof1000/` | a CPU profile from the start of a 1000/s offer, and the 500/s cell before it | #2587, #2589 |
| `prof1000c/` | 500 to 1000 starts/s before the LRU lock was sharded | #2599 |
| `prof1000d/` | the same after it, and 1100 starts/s | #2599, #2609 |

`identities.txt` names each run's kernel, fcvm commit and binary, and Firecracker commit.

In a cell, `ol-r<rate>-l1/` (or `st<N>/s<M>/` below it) holds what the load drivers wrote:
`samples.jsonl` has one row per clone (due, spawned, healthy, stopped, exited, in seconds from the
start), `alive.jsonl` the counts twice a second, `pool.jsonl` the namespace pool. `.side/` holds
the host's side: `hoststat.tsv` (`/proc/stat` five times a second), `fssamp.tsv` (btrfs commits a
second), `quiet.json` (the host before the cell), and the summaries `box/olsum.py` and
`box/cpuper.py` made of them. `<cell>-split/` is a 99 Hz profile: `folded-busy.txt` has every
stack that was not idle. `box/` holds the campaign's scripts.

## What was changed and what is not here

`redact.py` made this copy from the campaign's archive. It replaced boot ids, systemd invocation
ids, the data directory's hash in socket paths, and home directories, and printed the same
`numbers.md` before and after. No number depends on them.

Not here, because no number needs them or because they are too large for what they add: each
clone's own log (2.1 million files), the memory servers' and pools' logs, the `perf.data` files,
the btrfs and rtnl traces, the kernel log samples, the fcvm binaries, and the cells no number
cites. Three figures therefore rest on a summary made from files that are not here:
`disksteps.txt` (from the clones' logs), `split.json` and `folded-busy.txt` (from `perf.data`), and
X0-p5's `handler-seconds.txt` (from the memory server's log).

#2593 and #2595 quote sample counts from these profiles, and #2609 a run after its change; those
are not recomputed here, and #2609's run is not in the archive.
