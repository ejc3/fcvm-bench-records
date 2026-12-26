#!/bin/bash
# Phase 3, after the reboot: the measurements, one at a time. Each writes its own file and done marker.
set -uo pipefail
W=/mnt/work/dogfood-1226-3031
R=$W/results
. ~/.cargo/env
cd /mnt/fcvm-btrfs/src/fcvm
uname -r > $R/kernel.txt
[ -e /dev/userfaultfd ] || sudo mknod /dev/userfaultfd c 10 126
sudo chmod 666 /dev/userfaultfd
sudo ./target/release/fcvm setup --runtime-dir
quiet() {
  for _ in $(seq 120); do
    awk '{exit !($1<1.0)}' /proc/loadavg && break
    sleep 5
  done
  echo "$(date -u +%T) $1 load $(cat /proc/loadavg) kernel $(uname -r)" >> $R/load.txt
}
step() { [ -e $R/$1.done ] && return 0; quiet $1; "do_$1" > $W/logs/$1.log 2>&1; echo $? > $R/$1.done; }
# Cold-booted baselines: snapshot create records a working set only for one of those.
do_mem() {
  for s in $(ls /mnt/fcvm-btrfs/snapshots | grep '^mem-snap-[0-9]*$'); do ./target/release/fcvm snapshots delete --force $s; done
  FCVM_NO_SNAPSHOT=1 python3 -I $W/mem.py 7 $R
}
do_mem2() { python3 -I $W/mem2.py 7 $R; }
do_disk() { python3 -I $W/disk.py > $R/disk.txt; }
net_test() {
  make test-root FILTER="-E 'test(=test_nested_l2_network_fuse)'" STREAM=1
}
do_net() {
  net_test > $W/logs/net-warmup.log 2>&1 || return 1
  for i in 1 2 3 4 5 6 7; do
    quiet net-$i
    FCVM_NET_BENCH_SECS=10 net_test > $R/net-run-$i.log 2>&1 || return 1
    grep -h -E 'NET_(E|IN)GRESS_L[12]_|Transfer length' $R/net-run-$i.log | sed "s/.*stdout\]//; s/^/run $i /" >> $R/nested-network.txt
  done
}
do_clonelat() {
  bash bench/clone-latency.sh cn 40 > $R/clone-latency.txt 2>&1 && cp /tmp/fcvm-clone-latency-cn/samples.tsv $R/clone-latency-samples.tsv
}
do_startrate() {
  local sr=/mnt/fcvm-btrfs/sr
  make bench-start-rate-prep OUT=$sr/prep NETWORK=rootless UFFD=1 || return 1
  make bench-start-rate-run PREP=$sr/prep/prep.json OUT=$sr/c1 COUNT=30 CONCURRENCY=1 || return 1
  make bench-start-rate-run PREP=$sr/prep/prep.json OUT=$sr/c10 COUNT=100 CONCURRENCY=10 || return 1
  make bench-start-rate-teardown PREP=$sr/prep/prep.json || return 1
  for c in c1 c10; do for f in summary.json phases.json samples.jsonl; do cp $sr/$c/$f $R/start-rate-$c-$f; done; done
}
do_fuse() { make bench && python3 -I $W/fuse.py > $R/fuse-medians-ns.txt; }
do_nested() {
  for i in 1 2 3 4 5 6 7 8 9 10; do
    quiet nested-$i
    make test-root FILTER="--run-ignored all -E 'test(=test_nested_l2_with_benchmarks)'" STREAM=1 > $W/logs/nested-$i.log 2>&1 || return 1
    grep -h -E '(LOCAL_WRITE|LOCAL_READ|FUSE_WRITE|FUSE_ASYNC|FUSE_READ|FUSE_STAT|FUSE_SMALLREAD|MEM)_L[12]=' $W/logs/nested-$i.log \
      | sed "s/.*stdout\]//" | sed 's/^ *//' | sort -u -t= -k1,1 | sed "s/^/run $i /" >> $R/nested-bench.txt
  done
}
for s in ${STEPS:-mem net clonelat startrate mem2 disk fuse nested}; do step $s; done
echo done > $R/all.done
for s in /mnt/fcvm-btrfs/disk-bench/sub/disk /mnt/fcvm-btrfs/disk-bench/sub; do sudo btrfs subvolume delete $s; done
rm -f /mnt/fcvm-btrfs/disk-bench/full /mnt/fcvm-btrfs/disk-bench/ref $R/disk.done $R/disk.txt
step disk
echo done > $R/all.done2
