#!/bin/bash
# dab.sh: fcvm with and without the digest fix on this box, --pull host, 6 snapshots each, alternating; the only source difference is src/utils.rs
set -uo pipefail
IMG=cube-sandbox-int.tencentcloudcr.com/cube-sandbox/sandbox-code:latest; B=/mnt/fcvm-btrfs/dab; O=~/out/dab; rm -rf $O $B; mkdir -p $O $B; P=20931; SP=
export RUST_LOG=warn,fcvm::commands::serve=info FCVM_ROOTLESS_STACK=tun; . ~/.cargo/env
cp -a ~/fcvm-src ~/fcvm-old && cp ~/ship/utils.base.rs ~/fcvm-old/src/utils.rs && (cd ~/fcvm-old && rm -rf target && touch src/utils.rs && make build) > $O/build.log 2>&1 || { echo NO_BUILD; exit 1; }
(cd ~/fcvm-old && ./target/release/fcvm setup --config $PWD/rootfs-config.toml) >> $O/build.log 2>&1 || { echo NO_SETUP; exit 1; }
cmp -s ~/fcvm-old/target/release/fcvm ~/fcvm-src/target/release/fcvm && { echo SAME_BINARY; exit 1; }
up() { export FCVM_DATA_DIR=$B/$1$2; mkdir -p $FCVM_DATA_DIR; F=~/fcvm-src/target/release/fcvm; [ $1 = new ] || F=~/fcvm-old/target/release/fcvm; $F serve --port $P --ready-networks 128 --pull host --create-timeout 600 >> $O/serve.$1$2.log 2>&1 & SP=$!; sleep 1
  local w; for w in $(seq 600); do [ "$(FCVM_NETPOOL_NAME=s$P $F netpool stats 2>/dev/null | jq -r .ready)" -ge 128 ] 2>/dev/null && return; sleep .1; done; echo "pool not full"; }
down() { [ -z "$SP" ] || { kill $SP; wait $SP; SP=; }; }; trap down EXIT
t() { python3 ~/ship/ttfc.py fcvm http://127.0.0.1:$P $IMG "$@"; }
recorded() { local w; for w in $(seq 900); do grep -q "Recorded the write set" $O/serve.$1$2.log && return; sleep .1; done; return 1; }
for i in 1 2 3 4 5 6; do o="old new"; [ $((i%2)) = 1 ] || o="new old"; for a in $o; do date "+%T round $i $a"
  up $a $i; t --samples 0 --warmups 3 > /dev/null || { echo "ARM_BROKEN $a"; exit 1; }; recorded $a $i || { echo "NOT_RECORDED $a$i"; exit 1; }; down; up $a $i; sleep 1
  mkdir -p $O/$a; t --samples 10 --warmups 2 | jq -c ".snap=$i" >> $O/$a/one.jsonl; t --samples 0 --warmups 0 --rounds 2 --burst 100 | jq -c ".snap=$i" >> $O/$a/burst.jsonl
  down; rm -rf $FCVM_DATA_DIR; sync; sudo btrfs subvolume sync /mnt/fcvm-btrfs > /dev/null 2>&1; sleep 2
done; done; echo DAB_DONE
