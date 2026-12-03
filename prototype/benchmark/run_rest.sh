#!/bin/bash
# 2026-12-03 (prototype/DESIGN.md 15.71): the remaining experiments. The two prototype batches (rmain.py, the leader
# rules under lateness; epochlen.py, the epoch length) run on the build of the last batch in ~/h2h4_p3, the final
# batch of the simulator in ~/t2final300. One at a time. Block 1 of each prototype batch is the pilot; the other
# blocks start after the simulator, and only if both pilots are complete and ~/rest_chain.stop does not exist.
# Log in ~/rest_chain.log. Start detached from the login:
#     (setsid nohup bash ~/h2h4_p3/benchmark/run_rest.sh > /dev/null 2>&1 < /dev/null &)
LOG=~/rest_chain.log
say() { echo "$(date -u '+%F %T') $*" >> $LOG; }
count() { ls $1 2>/dev/null | wc -l | tr -d ' '; }
source ~/.cargo/env 2>/dev/null || true
export CARGO_NET_OFFLINE=true
export TTRU_COMMIT=b468e48
cd ~/h2h4_p3/benchmark || { say 'no ~/h2h4_p3/benchmark'; exit 1; }
say "chain started (pid $$)"
mkdir -p results-rmain results-epoch

say 'step 1: rmain.py, block 1 (pilot)'
python3 rmain.py 1 > results-rmain/run-1.log 2>&1
say "step 1 returned $?; facts of block 1: $(count 'results-rmain/facts/*-b1.json') of 93; FAILED lines: $(grep -c FAILED results-rmain/run-1.log)"

say 'step 2: epochlen.py, block 1 (pilot)'
python3 epochlen.py 1 > results-epoch/run-1.log 2>&1
say "step 2 returned $?; facts of block 1: $(count 'results-epoch/facts/*-b1.json') of 14; FAILED lines: $(grep -c FAILED results-epoch/run-1.log)"

say 'step 3: the final batch of the simulator'
(cd ~/t2final300 && PY=~/hotstuff_sim/venv/bin/python bash sim2/experiments/run_final.sh > run_final.log 2>&1)
say "step 3 returned $?; run_final.done: $(cat ~/t2final300/sim2/results/run_final.done 2>/dev/null || echo missing)"

r=$(count 'results-rmain/facts/*-b1.json'); rf=$(grep -c FAILED results-rmain/run-1.log)
e=$(count 'results-epoch/facts/*-b1.json'); ef=$(grep -c FAILED results-epoch/run-1.log)
if [ -e ~/rest_chain.stop ]; then say 'stop file present: the other blocks are not started'; exit 0; fi
if [ "$r" != 93 ] || [ "$rf" != 0 ] || [ "$e" != 14 ] || [ "$ef" != 0 ]; then
    say "pilots incomplete (rmain $r of 93 facts, $rf FAILED; epochlen $e of 14 facts, $ef FAILED): the other blocks are not started"
    exit 1
fi
say 'pilots complete'

say 'step 4: rmain.py, blocks 2-10'
python3 rmain.py 2-10 > results-rmain/run-2-10.log 2>&1
say "step 4 returned $?; facts: $(count 'results-rmain/facts/*.json') of 930; FAILED lines: $(grep -c FAILED results-rmain/run-2-10.log)"

say 'step 5: epochlen.py, blocks 2-8'
python3 epochlen.py 2-8 > results-epoch/run-2-8.log 2>&1
say "step 5 returned $?; facts: $(count 'results-epoch/facts/*.json') of 112; FAILED lines: $(grep -c FAILED results-epoch/run-2-8.log)"
say 'chain done'
