#!/bin/bash
# The runs of DESIGN.md 15.60 from their kept logs. Run from prototype/benchmark/ on the server:
#   bash probe60.sh > results-pilot60/probe60.txt 2>&1                 the pilot (block 1, six arms); also writes
#                                                                      results-pilot60/latesrc.md, pilot60stat.md
#   bash probe60.sh "[2-9]" rep > results-pilot60/probe60-rep.txt 2>&1 the repetitions (four arms); also writes
#                                                                      latesrc-rep.md, rep60stat.md, pilot60stat.md
B=${1:-[0-9]*}
SUFFIX=${2:+-$2}
L=results-pilot60/pilot_logs
ARMS=("baseline=$L/late-baseline-b$B.tgz" "baseline-both=$L/late-baseline-both-b$B.tgz"
      "holder=$L/late-holder-b$B.tgz" "holder-both=$L/late-holder-both-b$B.tgz")
if [ -z "$2" ]; then
    ARMS+=("holder-cache=$L/late-holder-cache-b$B.tgz" "holder-retry=$L/late-holder-retry-b$B.tgz")
else
    python3 rep60stat.py results-pilot60 > results-pilot60/rep60stat.md
fi
export PYTHONPATH=.
python3 pilot60stat.py results-pilot60 > results-pilot60/pilot60stat.md
python3 latesrc.py "${ARMS[@]}" > results-pilot60/latesrc$SUFFIX.md
for s in poststall holes frozen commitpath; do
    echo "##### $s"
    python3 probe59/$s.py "${ARMS[@]}"
    echo
done
