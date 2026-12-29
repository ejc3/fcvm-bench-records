# fcvm and Corevelos Runtime, 2026-12-29

One g4dn.metal (96 hardware threads), one boot, both products installed. fcvm at the tree of ejc3/fcvm commit 81996c5a3 with its VM states on tmpfs (`sudo fcvm setup --runtime-dir`); Corevelos Runtime v0.9.1-corevelos.6. Same image, 2 vCPUs, 512 MB. `scripts/final4.sh` ran the cases in turn, `scripts/ttfc.py` is the client, and `python3 scripts/summary.py .` prints the figures: the median over snapshots of each snapshot's median, warm-ups excluded.

- `y` fcvm and `e` Corevelos, only the command agent running; `s` fcvm and `c` Corevelos, the image's own Python server also running.
- Six separately made snapshots or templates per case. `y` has five: the spot server was reclaimed during the sixth.
- `runtime-d-*` and `runtime-m-*`: 100 idle fcvm sandboxes at once with VM states on the btrfs data directory (`d`) and on tmpfs (`m`), in turn, three snapshots each (`scripts/rt.sh`).
