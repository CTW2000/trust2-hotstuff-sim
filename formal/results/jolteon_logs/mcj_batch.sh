#!/bin/bash
# TLC runs of JolteonAccountability.tla (single table), one after another; one log per configuration (DESIGN 15.78).
cd ~/t2mcj && mkdir -p logs
java -cp tools/tla2tools.jar tlc2.TLC -h > /dev/null 2>&1
for c in noR3 base base4; do
  rm -rf states_$c
  /usr/bin/time -v ~/opt/jre21/bin/java -XX:+UseParallelGC -Xmx20g -cp tools/tla2tools.jar tlc2.TLC -workers 8 \
      -metadir states_$c -config JolteonAccountability_$c.cfg JolteonAccountability.tla > logs/tlc_$c.log 2> logs/tlc_$c.err
  echo "EXIT=$?" >> logs/tlc_$c.log
  rm -rf states_$c
done
sha256sum JolteonAccountability.tla JolteonAccountability_*.cfg tools/tla2tools.jar > logs/inputs.sha256
echo done > logs/tlc.done
