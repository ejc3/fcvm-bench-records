#!/bin/bash
# slow.sh K: why some snapshots of the image's Python server start slower 100 at once. K snapshots kept side by side; passes in rotated order:
#  t1 t2 timings only    s step logs    k faults and VM exits per burst    n each snapshot's write set replaced by none
set -uo pipefail
IMG=cube-sandbox-int.tencentcloudcr.com/cube-sandbox/sandbox-code:latest; F=~/fcvm-src/target/release/fcvm; B=/mnt/fcvm-btrfs/slow; O=~/out/slow; rm -rf $O $B; mkdir -p $O $B; P=20901; SP=; K=$1
export FCVM_ROOTLESS_STACK=tun CREATE_EXTRA='{"command":"/usr/local/bin/start-lightweight-code-interpreter.sh","health_check":"http://localhost:49999/health"}' DEBIAN_FRONTEND=noninteractive
[ -d /run/fcvm-$(id -u) ] || { echo NO_RUNTIME_DIR; exit 1; }
ls /usr/lib/linux-tools*/perf /usr/lib/linux-tools/*/perf > /dev/null 2>&1; PERF=$(ls /usr/lib/linux-tools/*/perf /usr/lib/linux-tools*/perf 2>/dev/null | tail -1); [ -n "$PERF" ] || { sudo -E apt-get install -y -q linux-tools-common linux-tools-generic > /dev/null 2>&1; PERF=$(ls /usr/lib/linux-tools/*/perf | tail -1); }
full() { local w; for w in $(seq 600); do [ "$(FCVM_NETPOOL_NAME=s$P $F netpool stats 2>/dev/null | jq -r .ready)" -ge 128 ] 2>/dev/null && return; sleep .1; done; echo "pool not full"; }
up() { export FCVM_DATA_DIR=$B/$1; mkdir -p $FCVM_DATA_DIR; RUST_LOG=$2 $F serve --port $P --ready-networks 128 ${X:-} >> $O/serve.$1.$3.log 2>&1 & SP=$!; sleep 1; full; }
down() { [ -z "$SP" ] || { kill $SP; wait $SP; SP=; }; }; trap '[ -z "$SP" ] || kill $SP' EXIT
t() { python3 ~/ship/ttfc.py fcvm http://127.0.0.1:$P $IMG "$@"; }
q=warn,fcvm::commands::serve=info
for i in $(seq $K); do up $i $q make; t --samples 0 --warmups 3 > /dev/null || { echo BROKEN; exit 1; }
  for w in $(seq 900); do grep -q "Recorded the write set" $O/serve.$i.make.log && break; sleep .1; done; grep -q "Recorded the write set" $O/serve.$i.make.log || { echo NOT_RECORDED $i; exit 1; }; down
  S=$(ls -d $B/$i/snapshots/*-startup | head -1); f=$(ls $S/memory.bin.write-set-* | grep -vE '\.(claim|provisional|unrecordable)$' | head -1); cp $f $O/set.$i; du -k $S/memory.bin | cut -f1 | sed "s/^/$i memory KiB /" >> $O/size.txt
  date "+%T made $i"; done
order() { for j in $(seq 0 $((K-1))); do echo $(((j*3+$1)%K+1)); done; }   # K must not be a multiple of 3
n=0; for pass in t1 s k t2 n; do n=$((n+2)); for i in $(order $n); do L=$q; X=
  [ $pass != s ] || L=info; if [ $pass = n ]; then X=--no-record-write-sets; rm -f $B/$i/snapshots/*-startup/memory.bin.write-set-*; touch $O/none; fi
  up $i $L $pass; if [ $pass = k ]; then sudo $PERF stat -a -o $O/stat.$i.txt -e kvm:kvm_exit,kvm:kvm_page_fault,page-faults,context-switches,instructions,cycles -- sleep 11 & W=$!; fi
  t --samples 0 --warmups 0 --rounds 2 --burst 100 | jq -c "{i:$i,p:\"$pass\",round:.round,ms:.wall_ms,ok:.ok,ttfc:.ttfc_ms}" >> $O/r.jsonl
  [ $pass != k ] || wait $W; [ $pass != t2 ] || t --samples 10 --warmups 2 | jq -c "{i:$i,p:\"one\",w:.warmup,ttfc:.ttfc_ms,py:.first_python_ms}" >> $O/one.jsonl
  down; done; date "+%T pass $pass"; done
echo SLOW_DONE
