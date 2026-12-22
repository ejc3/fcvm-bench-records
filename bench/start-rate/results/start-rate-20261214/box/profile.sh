#!/bin/bash
# profile.sh DIR START [DELAY DUR]: the profiled cell's record, run as root. Waits until START + DELAY (epoch s), then
# for DUR seconds, together: perf record -a -g at 99 Hz (event PERF_EVENT if set, else perf's default), perf lock contention -a -b (BPF), and box/prof-offlock.bt
trap 'chown -R ${SUDO_UID:-1000}:${SUDO_GID:-1000} "$D" 2>/dev/null' EXIT
# (off-CPU and lock contention by stack); PERF_ONLY=1 runs perf record alone. Then writes the reports next to the data. Prints PROFILE-OK or
# PROFILE-FAILED with what produced nothing.
set -uo pipefail
D=$1 S=$2 DELAY=${3:-5} DUR=${4:-20}; B=$(dirname "$(readlink -f "$0")")
P=$(ls /usr/lib/linux-tools/*/perf 2>/dev/null | sort -V | tail -1); [ -x "$P" ] || { echo "PROFILE-FAILED no perf binary"; exit 1; }
mkdir -p $D; echo 0 > /proc/sys/kernel/kptr_restrict; echo -1 > /proc/sys/kernel/perf_event_paranoid
bp=""; if [ "${PERF_ONLY:-0}" != 1 ]; then
BPFTRACE_MAX_MAP_KEYS=200000 bpftrace $B/prof-offlock.bt > $D/offlock.txt 2> $D/offlock.err & bp=$!
for i in $(seq 1 240); do grep -q '^attached' $D/offlock.txt 2>/dev/null && break; sleep 0.25; done
fi
now=$(date +%s.%N); w=$(echo "$S + $DELAY - $now" | bc); case $w in -*) w=0;; esac; sleep $w
echo "window $(date +%s.%N) for $DUR s (start-at $S + $DELAY)" > $D/window.txt
$P record -a -g ${PERF_EVENT:+-e $PERF_EVENT} -F 99 -o $D/perf.data -- sleep $DUR > $D/perf-record.log 2>&1 & pr=$!
pl=""; [ "${PERF_ONLY:-0}" = 1 ] || { $P lock contention -a -b -E 40 -v --max-stack 16 -- sleep $DUR > $D/lock-contention.txt 2>&1 & pl=$!; }
wait $pr $pl
[ -n "$bp" ] && { kill -INT $bp; wait $bp; }
echo "window end $(date +%s.%N)" >> $D/window.txt
$P report -i $D/perf.data --stdio --no-children --sort sym -g none --percent-limit 0.2 > $D/report-sym.txt 2> $D/report.err
$P report -i $D/perf.data --stdio --no-children --sort comm,sym -g none --percent-limit 0.2 > $D/report-comm-sym.txt 2>> $D/report.err
$P report -i $D/perf.data --stdio --no-children --sort sym -g caller,0.5,callee,function,percent --max-stack 24 --percent-limit 1 > $D/report-stacks.txt 2>> $D/report.err
bad=""
grep -q '^ *[0-9.]*%' $D/report-sym.txt || bad="$bad perf-record"
if [ "${PERF_ONLY:-0}" = 1 ]; then pl="not run (PERF_ONLY=1)"; else
grep -q '^@off\[' $D/offlock.txt || bad="$bad offcpu"
grep -q '^@lock\[' $D/offlock.txt || bad="$bad bpf-lock"
pl=yes; grep -qE '^ *[0-9]+ ' $D/lock-contention.txt || pl="no (bpftrace's lock record stands in)"
fi
[ -z "$bad" ] && echo "PROFILE-OK $(du -sh $D | cut -f1), perf lock contention output: $pl" || echo "PROFILE-FAILED:$bad"
