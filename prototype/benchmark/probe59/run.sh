#!/bin/bash
# The diagnostics of DESIGN.md 15.59, from the kept logs. Run from prototype/benchmark/ on the server:
#   bash probe59/run.sh > results-trial/probe59.txt 2>&1      (latesrc.py writes results-trial/latesrc.md)
F=${F:-$HOME/h2h4_fix/benchmark}
BASE="$F/results-final/lc_logs/baseline-e25-*.tgz,$F/results-epoch/epoch_logs/late-baseline-b1.tgz,results-trial/trial_logs/late-baseline-b1.tgz"
E0="$F/results-final/lc_logs/trust2-e0-*.tgz,$F/results-epoch/epoch_logs/late-e0-b1.tgz,results-trial/trial_logs/late-e0-b1.tgz"
E25="results-trial/trial_logs/late-e25-b*.tgz"
HOLDER="results-trial/trial_logs/late-e25-holder-b*.tgz"
export PYTHONPATH=.
python3 latesrc.py baseline="$BASE" e0="$E0" e25="$E25" holder="$HOLDER" > results-trial/latesrc.md
for s in commitpath b2cdist poststall gapdist waitdist holes frozen; do
    echo "##### $s"
    python3 probe59/$s.py baseline="$BASE" e0="$E0" e25="$E25" holder="$HOLDER"
    echo
done
echo "##### acctrace"
python3 probe59/acctrace.py late-e25-holder-b3 late-e25-holder-b6 late-e25-holder-b7
echo "##### accnode"
python3 probe59/accnode.py late-e25-holder-b3 5 250
python3 probe59/accnode.py late-e25-holder-b3 6 978
python3 probe59/accnode.py late-e25-holder-b6 17 531
python3 probe59/accnode.py late-e25-holder-b7 17 659
python3 probe59/accnode.py late-e25-holder-b7 3 1160
