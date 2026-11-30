#!/bin/bash
# The pilot of DESIGN.md 15.60 from its kept logs. Run from prototype/benchmark/ on the server:
#   bash probe60.sh > results-pilot60/probe60.txt 2>&1      (also writes results-pilot60/latesrc.md, pilot60stat.md)
L=results-pilot60/pilot_logs
ARMS=("baseline=$L/late-baseline-b[0-9]*.tgz" "baseline-both=$L/late-baseline-both-b[0-9]*.tgz"
      "holder=$L/late-holder-b[0-9]*.tgz" "holder-cache=$L/late-holder-cache-b[0-9]*.tgz"
      "holder-retry=$L/late-holder-retry-b[0-9]*.tgz" "holder-both=$L/late-holder-both-b[0-9]*.tgz")
export PYTHONPATH=.
python3 pilot60stat.py results-pilot60 > results-pilot60/pilot60stat.md
python3 latesrc.py "${ARMS[@]}" > results-pilot60/latesrc.md
for s in poststall holes frozen commitpath; do
    echo "##### $s"
    python3 probe59/$s.py "${ARMS[@]}"
    echo
done
