# fcvm and Corevelos Runtime, 2026-12-30 (UTC)

One g4dn.metal (Xeon Platinum 8259CL, 96 hardware threads), one boot, both products installed. fcvm at commit 65b4a28b1, which differs from the merged 6e2fff9f5 of ejc3/fcvm only in what happens when the host's podman hangs (and that change's tests), with its VM states on tmpfs (`sudo fcvm setup --runtime-dir`), 128 network namespaces kept ready and the image pulled by the host's podman. Corevelos Runtime v0.9.1-corevelos.6 at its defaults, its template built beforehand. Same image, 2 vCPUs, 512 MB, same client.

`scripts/final6.sh` ran the cases in turn, `scripts/ttfc.py` is the client, and `python3 scripts/summary.py .` prints the figures: the median over six snapshots or templates of each one's own median, warm-ups excluded. No start failed.

- `y` fcvm and `e` Corevelos: only each product's command agent running.
- `s` fcvm and `c` Corevelos: the image's own Python server also running.

| median | fcvm | Corevelos | fcvm, with the server | Corevelos, with the server |
|---|---|---|---|---|
| create request to first command output, ms | 49.7 | 66.0 | 60.5 | 78.2 |
| 100 at once, until the last answered, ms | 175.3 | 218.4 | 206.8 | 241.6 |
| first `python3 -c`, ms | 37.4 | 38.5 | 31.9 | 33.7 |
| later `python3 -c`, ms | 22.2 | 17.5 | 22.0 | 17.6 |
| later `echo`, ms | 2.9 | 3.4 | 2.8 | 3.3 |
| delete request, ms | 26.8 | 81.1 | 28.0 | 99.5 |
| host memory per VM, 100 running, MiB | 17.7 | 11.2 | 25.2 | 15.8 |

Corevelos's guest kernel command line has `mitigations=off` (read in its guest on 2026-12-29); fcvm's does not.

`fix-before-after`: fcvm without (`old`) and with (`new`) ejc3/fcvm#3204 on the same boot, six snapshots each, in turn (`scripts/dab.sh`): create 66.3 and 40.5 ms, 100 at once 224.0 and 176.1 ms.
