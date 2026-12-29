#!/bin/bash
# seq.sh K: 100 at once from one idle snapshot, by what the same server did just before
#  a nothing   b 12 single sandboxes   c bursts of 1 and 10   d a burst of 40   e all of these, as the comparison does   f as e, then 20 s of rest
set -uo pipefail
IMG=cube-sandbox-int.tencentcloudcr.com/cube-sandbox/sandbox-code:latest; F=${F:-$HOME/fcvm-src/target/release/fcvm}; B=/mnt/fcvm-btrfs/seq
export RUST_LOG=warn,fcvm::commands::serve=info FCVM_ROOTLESS_STACK=tun; O=~/out/${N:-seq}; rm -rf $O $B; mkdir -p $O $B; P=20901; SP=
st() { FCVM_NETPOOL_NAME=s$P $F netpool stats 2>/dev/null; }
full() { local w; for w in $(seq 600); do [ "$(st | jq -r .ready)" -ge 128 ] 2>/dev/null && return; sleep .1; done; echo "pool not full"; }
up() { $F serve --port $P --ready-networks 128 >> $L 2>&1 & SP=$!; sleep 1; full; }
down() { [ -z "$SP" ] || { kill $SP; wait $SP; SP=; }; }; trap '[ -z "$SP" ] || kill $SP' EXIT
t() { python3 ~/ship/ttfc.py fcvm http://127.0.0.1:$P $IMG "$@"; }
export FCVM_DATA_DIR=$B/y; mkdir -p $FCVM_DATA_DIR; L=$O/serve.log
up; t --samples 0 --warmups 3 > /dev/null; for k in $(seq 900); do grep -q "Recorded the write set" $L && break; sleep .1; done; grep -q "Recorded the write set" $L || { echo NOT_RECORDED; exit 1; }; down
for r in $(seq $1); do for a in ${ARMS:-a b c d e f}; do up
  case $a in b|e|f) t --samples 10 --warmups 2 > /dev/null;; esac
  case $a in c) t --samples 0 --warmups 0 --rounds 2 --burst 1 10 > /dev/null;; d) t --samples 0 --warmups 0 --rounds 2 --burst 40 > /dev/null;; e|f) t --samples 0 --warmups 0 --rounds 2 --burst 1 10 40 > /dev/null;; esac
  [ $a != f ] || sleep 20
  echo "$(date +%T) $r $a before $(st | cut -c1-400)"
  t --samples 0 --warmups 0 --rounds 2 --burst 100 | jq -c "{a:\"$a\",r:$r,ms:.wall_ms,ok:.ok}" >> $O/r.jsonl; echo "   after $(st | cut -c1-400)"; down; done; done
python3 - $O <<'X'
import json,statistics as st,sys
R=[json.loads(l) for l in open(sys.argv[1]+'/r.jsonl')]
for a in sorted({x['a'] for x in R}): v=[round(x['ms']) for x in R if x['a']==a]; print(a,round(st.median(v)),v)
X
echo SEQ_DONE
