#!/bin/bash
# final6.sh K: the published comparison, over K snapshots or templates per arm, all made for this run. One boot, the arms' order rotated each round. fcvm pulls the image on the host.
#  y fcvm, container idle            e Corevelos, only its command agent (envd) in the template
#  s fcvm, the image's own server    c Corevelos, the image's own server (envd and the Python interpreter)
set -uo pipefail
K=$1; OWN='{"command":"/usr/local/bin/start-lightweight-code-interpreter.sh","health_check":"http://localhost:49999/health"}'
IMG=cube-sandbox-int.tencentcloudcr.com/cube-sandbox/sandbox-code:latest; F=~/fcvm-src/target/release/fcvm; B=/mnt/fcvm-btrfs/final4
CM=$(sudo find /usr/local/services/cubetoolbox -name cubemastercli -type f | head -1); FC=
export CUBE_API_KEY=e2b_000000 RUST_LOG=warn,fcvm::commands::serve=info FCVM_ROOTLESS_STACK=tun; O=~/out/final4; rm -rf $O $B; mkdir -p $O $B; P=20901; SP=; T=
full() { local w; for w in $(seq 600); do [ "$(FCVM_NETPOOL_NAME=s$P $F netpool stats 2>/dev/null | jq -r .ready)" -ge 128 ] 2>/dev/null && return; sleep .1; done; echo "pool not full"; }
up() { unset FCVM_RUNTIME_DIR; export FCVM_DATA_DIR=$B/$1$2; mkdir -p $FCVM_DATA_DIR; $F serve --port $P --ready-networks 128 --pull host --create-timeout 600 >> $O/serve.$1$2.log 2>&1 & SP=$!; sleep 1; full; }
down() { [ -z "$SP" ] || { kill $SP; wait $SP; SP=; }; }; trap '[ -z "$SP" ] || kill $SP' EXIT
t() { local a=$1; shift; case $a in e|c) python3 ~/ship/ttfc.py cube http://127.0.0.1:3000 $T "$@";; y) python3 ~/ship/ttfc.py fcvm http://127.0.0.1:$P $IMG "$@";; s) CREATE_EXTRA="$OWN" python3 ~/ship/ttfc.py fcvm http://127.0.0.1:$P $IMG "$@";; esac; }
template() { local x="--probe 49999"; [ $1 = c ] || x="--probe 49983 --cmd /usr/bin/envd --arg=-isnotfc --arg=-port --arg=49983"
  sudo $CM tpl create-from-image --image $IMG --writable-layer-size 1G --expose-port 49999 --expose-port 49983 --cpu 2000 --memory 512 $x > $O/tpl.$1$2.txt 2>&1; T=$(grep -oE "tpl-[0-9a-f]+" $O/tpl.$1$2.txt | tail -1); grep -q "job succeeded" $O/tpl.$1$2.txt; }
recorded() { local w; for w in $(seq 900); do grep -q "Recorded the write set" $O/serve.$1$2.log && return; sleep .1; done; return 1; }
# Where one running VM's snapshot pages lie: numa_maps N0=/N1= of the memory file's mapping, the file's extents, and the write set's size
where() { local m f p; m=$(ls -d $FCVM_DATA_DIR/snapshots/*-startup | head -1); f=$(ls $m/memory.bin.write-set-* 2>/dev/null | grep -vE '\.(claim|provisional|unrecordable)$' | head -1)
  sleep 7; for p in $(pgrep -x firecracker | head -3); do echo "image mappings $(grep -c storage-v /proc/$p/maps)"; grep memory.bin /proc/$p/numa_maps | tr ' ' '\n' | grep -E '^(N[0-9]|anon|mapped|dirty)=' | tr '\n' ' '; echo; done > $O/numa.$1$2.txt 2>&1
  { filefrag $m/memory.bin | awk '{print $2, "extents"}'; awk '{n+=$2} END {print NR" ranges", n/1048576" MiB"}' $f; } >> $O/numa.$1$2.txt 2>&1; }
[ "$(findmnt -no FSTYPE -T /run/fcvm-$(id -u) 2>/dev/null)" = tmpfs ] && [ -d /run/fcvm-$(id -u) ] || { echo NO_RUNTIME_DIR; exit 1; }
ss -ltn | grep -q ":$P " && { echo PORT_TAKEN; exit 1; }
podman image exists $IMG || podman pull -q $IMG > /dev/null || { echo NO_IMAGE; exit 1; }
{ uname -r; nproc; lscpu | grep -E "Model name|NUMA"; uptime; podman image inspect $IMG --format '{{.Digest}} {{.Size}}'; cat ~/fcvm-src/REV; } > $O/box.txt
orders=("y e s c" "e s c y" "s c y e" "c y e s")
for i in $(seq $K); do for a in ${orders[$(((i-1)%4))]}; do
  mkdir -p $O/$a; date "+%T round $i $a"
  case $a in e|c) template $a $i || { tail -3 $O/tpl.$a$i.txt; echo NO_TEMPLATE; exit 1; }; t $a --samples 0 --warmups 3 > /dev/null || { echo "ARM_BROKEN $a"; exit 1; };;
    *) up $a $i; t $a --samples 0 --warmups 3 > /dev/null || { echo "ARM_BROKEN $a"; exit 1; }; recorded $a $i || { echo "NOT_RECORDED $a$i"; exit 1; }; down; up $a $i;; esac
  sleep 1; t $a --samples 10 --warmups 2 | jq -c ".snap=$i" >> $O/$a/one.jsonl; t $a --samples 0 --warmups 0 --rounds 2 --burst 1 10 40 100 | jq -c ".snap=$i" >> $O/$a/burst.jsonl
  case $a in y|s) where $a $i & W=$!;; *) W=;; esac
  t $a --samples 0 --warmups 0 --density 100 | jq -c ".snap=$i" >> $O/$a/density.jsonl; [ -z "$W" ] || wait $W
  case $a in y|s) down; rm -rf $FCVM_DATA_DIR;; *) sudo $CM tpl delete $T >> $O/tpl.$a$i.txt 2>&1 || true;; esac
  sync; sudo btrfs subvolume sync /mnt/fcvm-btrfs > /dev/null 2>&1; sleep 3
done; done
uptime >> $O/box.txt; echo FINAL4_DONE
