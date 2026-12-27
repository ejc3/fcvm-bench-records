# Clones on small pages that start with the pages a clone writes, 2026-12-27

One boot of a c8g.metal-24xl (96 arm64 CPUs) on fcvm's host kernel (`box.txt`), `bench/blood-browser/run.sh tune` and `memory` on the 14
recorded sites. `rows.jsonl` is the harness's output, `arms.json` its settings, `stage3.sh` and `stage4.sh` what ran.
`bench/blood-browser/report.py DIR` in fcvm prints the tables.

| directory | fcvm | list of the `held` arms |
|---|---|---|
| `old` | `d21f8ace3` | timings: example.com; memory: en.wikipedia.org |
| `new` | `2471c2fd1`, the first commit of fcvm PR #3065 | timings: example.com; memory: en.wikipedia.org |
| `list-wikipedia` | `2471c2fd1` | en.wikipedia.org |

`new` against `old` is fcvm PR #3065. `list-wikipedia` is the table in fcvm's `bench/blood-browser/README.md`. The run with a list from all
14 sites wrote no rows: fcvm refused the list, because the clone had written over a quarter of its memory.
