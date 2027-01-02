#!/bin/bash
# run.sh OUT ROUNDS N...: every case in turn, each round from a snapshot of its own.
set -uo pipefail
O=$1; R=$2; shift 2; H=$(cd "$(dirname "$0")" && pwd); F=$HOME/bench/src/main/target/release/fcvm; P=23661; SP=
export RUST_LOG=warn; mkdir -p "$O"; trap '[ -z "$SP" ] || kill $SP' EXIT
serve() { $F serve --port $P --pull host >> "$O/serve.log" 2>&1 & SP=$!; for _ in $(seq 600); do curl -s -o /dev/null http://127.0.0.1:$P/ && break; sleep .1; done; sleep 5; }
stop() { kill $SP; wait $SP; SP=; }
m() { python3 -I "$H/mem.py" "$@"; }
for i in docker.io/library/alpine:3.22 docker.io/library/nginx:1.29-alpine docker.io/library/python:3.13-alpine; do podman image exists $i || podman pull -q $i > /dev/null || exit 1; done
C=(idle nginx nginx2g python)
for r in $(seq $R); do for k in 0 1 2 3; do c=${C[$(((k + r) % 4))]}; [ -e "$O/$c.$r.done" ] && continue
  export FCVM_DATA_DIR=/mnt/fcvm-btrfs/mem-$c-$r; rm -rf "$FCVM_DATA_DIR"; mkdir -p "$FCVM_DATA_DIR"
  # the snapshot and its write set are made by a server that then ends, so that neither is in the figures
  serve; echo '{"host":0,"all":0,"procs":{}}' > "$O/zero"; m $c http://127.0.0.1:$P "$O/zero" 2 > /dev/null || { echo "$c did not start"; tail -n 8 "$O/serve.log"; exit 1; }
  sleep 15; stop; serve; m base "$O/$c.$r.base"
  m $c http://127.0.0.1:$P "$O/$c.$r.base" "$@" > "$O/$c.$r.jsonl" || { tail -n 8 "$O/serve.log"; exit 1; }
  stop; rm -rf "$FCVM_DATA_DIR"; touch "$O/$c.$r.done"; echo "$(date -u +%T) $c $r"; tail -n 1 "$O/$c.$r.jsonl"; sleep 3
done; done
