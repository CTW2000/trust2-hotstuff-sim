#!/bin/bash
# 2026-12-10 (prototype/DESIGN.md 15.78): the last batch, on the final build (change 3 of 15.73 and the held share of
# 15.77) in ~/h2h4_final. One run at a time. Block 1 of the leader rules, the epoch length and the framing that reaches
# the budget is the pilot; then the stages of the unified rerun with timeouts (run_final_p3.sh without the n = 10, 31
# control); the other blocks start only if the three pilots are complete and ~/final_chain.stop does not exist.
# The keys of every block are those of the batch before (copied into the new folder), so the two can be paired.
# Log in ~/final_chain.log. Start detached from the login:
#     (setsid nohup bash ~/h2h4_final/benchmark/run_last.sh > /dev/null 2>&1 < /dev/null &)
LOG=~/final_chain.log
say() { echo "$(date -u '+%F %T') $*" >> $LOG; }
count() { ls $1 2>/dev/null | wc -l | tr -d ' '; }
rows() { [ -f "$1" ] && echo $(( $(wc -l < "$1") - 1 )) || echo 0; }
source ~/.cargo/env 2>/dev/null || true
export CARGO_NET_OFFLINE=true
export TTRU_COMMIT=${TTRU_COMMIT:-unknown}
cd ~/h2h4_final/benchmark || { say 'no ~/h2h4_final/benchmark'; exit 1; }
say "chain started (pid $$, commit $TTRU_COMMIT)"
mkdir -p results-rmain results-epoch results-p5

say 'step 1a: rmain.py, block 1 (pilot)'
python3 rmain.py 1 > results-rmain/run-1.log 2>&1
say "step 1a returned $?; facts of block 1: $(count 'results-rmain/facts/*-b1.json') of 93; FAILED lines: $(grep -c FAILED results-rmain/run-1.log)"

say 'step 1b: epochlen.py, block 1 (pilot)'
python3 epochlen.py 1 > results-epoch/run-1.log 2>&1
say "step 1b returned $?; facts of block 1: $(count 'results-epoch/facts/*-b1.json') of 14; FAILED lines: $(grep -c FAILED results-epoch/run-1.log)"

say 'step 1c: p5.py tgtrep, block 1 (pilot)'
python3 p5.py tgtrep 1 > results-p5/tgtrep-1.log 2>&1
say "step 1c returned $?; rows of tgt_rep.csv: $(rows results-p5/tgt_rep.csv) of 2"

say 'step 2: run_final_p3.sh without the n = 10, 31 control'
TTRU_N4=0 bash run_final_p3.sh > /dev/null 2>&1
say "step 2 returned $?; ALLDONE: $([ -e results-final/ALLDONE ] && echo yes || echo no); FAILED lines: $(grep -c FAILED results-final/progress.log)"

r=$(count 'results-rmain/facts/*-b1.json'); rf=$(grep -c FAILED results-rmain/run-1.log)
e=$(count 'results-epoch/facts/*-b1.json'); ef=$(grep -c FAILED results-epoch/run-1.log)
t=$(rows results-p5/tgt_rep.csv)
if [ -e ~/final_chain.stop ]; then say 'stop file present: the other blocks are not started'; exit 0; fi
if [ "$r" != 93 ] || [ "$rf" != 0 ] || [ "$e" != 14 ] || [ "$ef" != 0 ] || [ "$t" != 2 ]; then
    say "pilots incomplete (rmain $r of 93 facts, $rf FAILED; epochlen $e of 14 facts, $ef FAILED; tgtrep $t of 2 rows): the other blocks are not started"
    exit 1
fi
say 'pilots complete'

say 'step 3: rmain.py, blocks 2-10'
python3 rmain.py 2-10 > results-rmain/run-2-10.log 2>&1
say "step 3 returned $?; facts: $(count 'results-rmain/facts/*.json') of 930; FAILED lines: $(grep -c FAILED results-rmain/run-2-10.log)"

say 'step 4: epochlen.py, blocks 2-8'
python3 epochlen.py 2-8 > results-epoch/run-2-8.log 2>&1
say "step 4 returned $?; facts: $(count 'results-epoch/facts/*.json') of 112; FAILED lines: $(grep -c FAILED results-epoch/run-2-8.log)"

say 'step 5: p5.py tgtrep, blocks 2-5'
python3 p5.py tgtrep 2-5 > results-p5/tgtrep-2-5.log 2>&1
say "step 5 returned $?; rows of tgt_rep.csv: $(rows results-p5/tgt_rep.csv) of 10"
say 'chain done'
