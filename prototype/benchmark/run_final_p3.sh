#!/bin/bash
# The last batch (DESIGN.md §15.69), on the build with P3 (§15.68), one run at a time on the lab server:
#
#   1. unresponsive weight that builds up, with and without the budget (§15.65): blocks 1-5;
#   2. the drawn-leader control at n = 10 and 31 (§15.66): blocks 3-12, after the two blocks of the pilot;
#   3. the stages of the unified rerun (§15.64) in which a Trust 2.0 run had a timeout. Without a timeout there is
#      no TC, and P3 has nothing to act on: the stages where no run had one (the unit-test measurements, the normal
#      case r7x2, scale, sync, wl) keep the results of the fourth rerun, copied in from $TTRU_KEPT.
#
#   nohup setsid bash run_final_p3.sh > /dev/null 2>&1 &
#
# Progress: results-final/progress.log (one line per batch); the output of the runs: results-final/run.log.
# results-final/ALLDONE is written at the end. A batch that fails is logged and the script goes on.
# TTRU_COMMIT names the commit the copy was made from; TTRU_KEPT the results folder of the fourth rerun.
set -u
cd "$(dirname "$0")"
source ~/.cargo/env 2>/dev/null || true
export CARGO_NET_OFFLINE=true
export TTRU_OUT=results-final
KEPT=${TTRU_KEPT:-$HOME/h2h4_cache/benchmark/results-final}
mkdir -p $TTRU_OUT results-margin results-n4
rm -f $TTRU_OUT/ALLDONE
log() { echo "$(date '+%F %T') $*" | tee -a $TTRU_OUT/progress.log; }
step() { log "start: $*"; if "$@" >> $TTRU_OUT/run.log 2>&1; then log "end:   $*"; else log "FAILED: $*"; fi; }
p5() { python3 p5.py "$1"; }
g1() { name=$1; shift; python3 run_local.py "$@" > $TTRU_OUT/$name.out 2>&1; python3 g1stat.py logs > $TTRU_OUT/$name.stat 2>&1; }

log "commit ${TTRU_COMMIT:-unknown}"
(cd ../node && cargo build --release --features benchmark) >> $TTRU_OUT/run.log 2>&1 || { log "FAILED: build of the node"; exit 1; }
(cd ../baseline/node && cargo build --release --features benchmark) >> $TTRU_OUT/run.log 2>&1 || { log "FAILED: build of the baseline"; exit 1; }

# The stages without any timeout: the results of the fourth rerun, as they are.
for f in r7_x2.csv scale.csv sync.csv wl.csv package_cost.txt x1_overhead_baseline_1.txt x1_overhead_baseline_2.txt \
         x1_overhead_baseline_3.txt x1_overhead_trust2_1.txt x1_overhead_trust2_2.txt x1_overhead_trust2_3.txt; do
  cp "$KEPT/$f" $TTRU_OUT/ 2>/dev/null || log "FAILED: no $f in $KEPT"
done
log "kept from the fourth rerun ($KEPT): r7_x2 scale sync wl, the unit-test measurements"

# 1. Unresponsive weight that builds up (two runs of 28 minutes per block).
log "start: margin 1-5"
python3 margin.py 1-5 > results-margin/run-1-5.log 2>&1 || log "FAILED: margin.py"
log "end:   margin 1-5 ($(grep -c FAILED results-margin/run-1-5.log) failed runs)"

# 2. The drawn-leader control at n = 10 and 31 (skipped with TTRU_N4=0: none of its runs had a timeout, DESIGN.md §15.78).
[ "${TTRU_N4:-1}" = 0 ] && log "control n = 10, 31: skipped (TTRU_N4=0)"
[ "${TTRU_N4:-1}" = 0 ] || for nodes in 10 31; do
  log "start: control n = $nodes, blocks 3-12"
  python3 n4pilot.py 3-12 $nodes > results-n4/run-n$nodes-rep.log 2>&1 || log "FAILED: n4pilot.py $nodes"
  log "end:   control n = $nodes ($(grep -c FAILED results-n4/run-n$nodes-rep.log) failed runs)"
done

# 3. The stages of the unified rerun with timeouts, in the order and with the settings of run_final2.sh.
step p5 r7xt
step python3 cpustat.py
TTRU_REPS=5 step p5 h5live
step p5 wlsat

step p5 f25
step p5 silent2
step p5 lc
step p5 a3

log "start: g1"
g1 fin_g1_a --nodes 31 --rate 10000 --duration 90 --epoch-length 25 --equivocate 3 --lie-nr 3
g1 fin_g1_b --nodes 31 --rate 10000 --duration 120 --epoch-length 25 --invalid-block 3 --regress 3
g1 fin_g1_c --nodes 4 --rate 10000 --duration 60 --epoch-length 25 --equivocate 1
log "end:   g1"
step p5 a1
python3 a1stat.py $TTRU_OUT/a1_logs > $TTRU_OUT/a1_stat.txt 2>&1 || log "FAILED: a1stat"

step p5 r2
step p5 r3
step p5 r3
step p5 r4
step p5 r4k
step p5 r34x
step python3 otxcpu.py
step p5 thr
step p5 thr2
step p5 tgt

log "start: forks within one epoch"
for rep in 1 2 3; do
  for population in equal weighted; do
    for scenario in s1 s2 s3; do
      python3 fork_local.py --scenario $scenario --population $population --duration 60 --rep $rep --out fork.jsonl >> $TTRU_OUT/run.log 2>&1 || log "FAILED: fork $scenario $population $rep"
    done
  done
done
log "end:   forks within one epoch"
log "start: forks across epochs with packages"
REPS="1 2 3 4 5 6" bash run_fork_package.sh >> $TTRU_OUT/run.log 2>&1 || log "FAILED: run_fork_package.sh"
log "end:   forks across epochs with packages"

python3 p5.py report >> $TTRU_OUT/run.log 2>&1 || log "FAILED: report"
python3 final_numbers.py $TTRU_OUT > $TTRU_OUT/NUMBERS.txt 2>> $TTRU_OUT/run.log || log "FAILED: final_numbers"
log "ALLDONE"
touch $TTRU_OUT/ALLDONE
