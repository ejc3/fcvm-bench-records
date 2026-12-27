#!/bin/bash
# After stage 3, the same boot: held memory with its list recorded from real pages
set -uo pipefail
export WORK=$HOME/bb SUITES=sites SNAPSHOTS=/mnt/fcvm-btrfs/snapshots FCVM=$HOME/new/target/release/fcvm
R=$HOME/new/bench/blood-browser/run.sh; O=$HOME/out
until grep -qE 'STAGE3_DONE|SETUP_FAILED|START_FAILED' ~/stage3.log; do sleep 5; done
cp ~/bench4.mjs ~/new/bench/blood-browser/bench.mjs
bash $R start > $O/start-4.log 2>&1 || { tail -3 $O/start-4.log; echo STAGE4_FAILED; exit 1; }
M="8,huge,copy,tun 8,4k,minor,tun 8,4k,held,tun"
for l in wikipedia all; do
  LIST=$l TUNE="$M 8,huge,copy,tun,blood 8,4k,minor,tun,blood 8,4k,held,tun,blood" TUNE_REPS=10 bash $R tune $O/list-$l > $O/tune-$l.log 2>&1 || { tail -4 $O/tune-$l.log; echo TUNE_FAILED $l; }
  LIST=$l bash $R memory $O/list-$l > $O/memory-$l.log 2>&1 || { tail -4 $O/memory-$l.log; echo MEMORY_FAILED $l; }
done
bash $R stop > /dev/null 2>&1; uptime >> $O/box.txt; echo STAGE4_DONE
