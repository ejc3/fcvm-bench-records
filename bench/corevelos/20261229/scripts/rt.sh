#!/bin/bash
# fcvm's 100 at once with its runtime files (VM state, locks, sockets) on the btrfs volume (d) and in /run (m), in turn, each on a snapshot of its own
while pgrep -f "ship/a[b].sh" > /dev/null; do sleep 1; done
F=~/fcvm-src/target/release/fcvm; sudo $F setup --runtime-dir; ls -ld /run/fcvm-$(id -u); findmnt -no FSTYPE -T /run/fcvm-$(id -u)
for r in 1 2 3; do for v in d m; do unset FCVM_RUNTIME_DIR; [ $v = m ] || export FCVM_RUNTIME_DIR=/mnt/fcvm-btrfs/seq/y/run
  N=rt-$v-$r ARMS=a bash ~/ship/seq.sh 2 2>&1 | grep -E "^a |NOT_|pool not" | sed "s/^/$(date +%T) $v /"; done; done
echo RT_DONE
