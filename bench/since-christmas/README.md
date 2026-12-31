# fcvm speedups since Christmas 2026

What got faster or smaller in [fcvm](https://github.com/ejc3/fcvm), a VM manager built on Firecracker, between December 26 and 31, 2026.

The benchmarks used different machines and workloads, so the rows don't add up to one total.

## Chromium

| Change | Before | After | Details |
|---|---|---|---|
| Our Chromium build, drawing 14 recorded pages in restored VMs | stock `chrome-headless-shell` | 10.7% less time, 28.5% less CPU, 21.3% less private memory per VM when the page is drawn | [chromium-min](https://github.com/ejc3/fcvm/tree/main/bench/chromium-min) |
| The same build running directly on the host: memory of one browser on each of four pages, with its share of shared memory | 200 to 428 MiB | 99 to 291 MiB (32 to 50% less) | [chromium-min](https://github.com/ejc3/fcvm/tree/main/bench/chromium-min) |
| VMs give freed memory back in 4 KiB blocks (`--free-page-reporting --free-page-reporting-kib 4`, off by default): Chromium VMs open at once in 128 GiB | 287 and 293 | 410 and 432 | [#3112](https://github.com/ejc3/fcvm/pull/3112) |

## Disk and memory

| Change | Before | After | Details |
|---|---|---|---|
| Devices on PCI: a 4 KiB direct read inside a VM | 32.7 µs | 10.4 µs | [#3245](https://github.com/ejc3/fcvm/pull/3245) |
| The same change: a 4 KiB direct write | 34.9 µs | 11.3 µs | [#3245](https://github.com/ejc3/fcvm/pull/3245) |
| 2 MiB pages for unused memory: a restored VM's first write to 256 MiB it has never used | 231 to 238 ms | 131 to 137 ms | [#3247](https://github.com/ejc3/fcvm/pull/3247) |
| An idle Alpine VM: memory written in its first 2 s, which every later VM gets its own copy of | 24.5 MiB | 8.9 MiB | [#3144](https://github.com/ejc3/fcvm/pull/3144) |

## Starting VMs

| Change | Before | After | Details |
|---|---|---|---|
| Starts per second in the [live demo](https://fcvm.dev/?mode=starts), its target rate | 1,050 | 1,300 | [#3216](https://github.com/ejc3/fcvm/pull/3216), [#3256](https://github.com/ejc3/fcvm/pull/3256) |
| Copying in the pages a VM is about to write before it runs: 100 idle VMs started at once, until all have answered a first command | 247 ms | 209 ms | [#3140](https://github.com/ejc3/fcvm/pull/3140) |
| Networks prepared in advance: creating 100 VMs at once | 545 ms | 363 ms | [#3091](https://github.com/ejc3/fcvm/pull/3091) |
| Sharing the image's files through the host's page cache (measured with a prototype): time and added private memory of the first Python command in a restored VM | 45.7 ms, 13.0 MiB | 36.2 ms, 6.8 MiB | [#3196](https://github.com/ejc3/fcvm/pull/3196) |
| Restoring a VM without root when one of the host's three name servers doesn't answer, until its first verified reply | 313 and 317 ms | 210 and 220 ms | [#3236](https://github.com/ejc3/fcvm/pull/3236) |
