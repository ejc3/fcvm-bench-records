#!/bin/bash
# One boot: fcvm before (old) and after (new) the change to the health check, every memory mode of each
set -uo pipefail
export WORK=$HOME/bb SUITES=sites SNAPSHOTS=/mnt/fcvm-btrfs/snapshots
R=$HOME/new/bench/blood-browser/run.sh; O=$HOME/out; mkdir -p $O
{ uname -r; nproc; uptime; } > $O/box.txt
[ -e $O/setup.ok ] || { bash $R setup > $O/setup.log 2>&1 && touch $O/setup.ok; } || { tail -3 $O/setup.log; echo SETUP_FAILED; exit 1; }
M="8,huge,copy,tun 8,4k,copy,tun 8,4k,minor,tun 8,4k,held,tun"
B="8,huge,copy,tun,blood 8,4k,minor,tun,blood 8,4k,held,tun,blood"
for b in old new; do
  export FCVM=$HOME/$b/target/release/fcvm
  bash $R start > $O/start-$b.log 2>&1 || { tail -3 $O/start-$b.log; echo START_FAILED; exit 1; }
  TUNE="$M $B" TUNE_REPS=10 bash $R tune $O/$b > $O/tune-$b.log 2>&1 || { tail -4 $O/tune-$b.log; echo TUNE_FAILED $b; }
  bash $R memory $O/$b > $O/memory-$b.log 2>&1 || { tail -4 $O/memory-$b.log; echo MEMORY_FAILED $b; }
  bash $R stop > /dev/null 2>&1; touch $O/$b.done
done
uptime >> $O/box.txt; echo STAGE3_DONE
