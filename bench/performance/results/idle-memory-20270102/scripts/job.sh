#!/bin/bash
set -uo pipefail
if [ "$1" = check ]; then cd "$(dirname "$0")/files" && bash -n run.sh && for f in *.py; do python3 -I -c 'import ast,sys; ast.parse(open(sys.argv[1]).read())' $f || exit 1; done; echo CHECK-DONE; exit; fi
cd ~/bench; export PATH=$PATH:/usr/sbin:/sbin; ulimit -n 1048576; R=~/bench/results; . ~/.cargo/env
[ -e $R/ready ] || { (cd src/main && make setup-default) > $R/setup-main.log 2>&1 && touch $R/ready || { tail -n 5 $R/setup-main.log; exit 1; }; }
# The image is someone else's: no metadata service for it.
for c in OUTPUT FORWARD; do sudo iptables -C $c -d 169.254.169.254 -j REJECT 2>/dev/null || sudo iptables -I $c -d 169.254.169.254 -j REJECT; sudo ip6tables -C $c -d fd00:ec2::254 -j REJECT 2>/dev/null || sudo ip6tables -I $c -d fd00:ec2::254 -j REJECT; done
if curl -s -m 3 http://169.254.169.254/ > /dev/null; then echo 'metadata service still answers'; exit 1; fi
case $1 in
smoke) rm -rf $R/smoke; bash files/run.sh $R/smoke 1 1 4 && echo SMOKE-DONE;;
run) bash files/run.sh $R/run 5 4 100 && cat $R/run/*.jsonl > $R/all.jsonl && echo RUN-DONE;;
esac
