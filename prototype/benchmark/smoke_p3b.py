"""DESIGN.md 15.68: smoke runs of the build with P3, second part. Checks, not results.

`pair`: the normal case at n = 31, wide network, on the node keys of block 1 of the pilot of DESIGN.md 15.66; run from
the benchmark directory of either build (the caller alternates the two).
`stall`: 9 of 31 nodes never start and 2 more crash, without the reputation budget: 20 of 31 is below two thirds,
so the chain stops in one round and every timer fires again and again there. Debug logs, to count the TCs handed on.
"""
import os
import sys

os.environ["TTRU_OUT"] = "results-p3"
import p5

p5.OUT = "results-p3"
KEYS = "/home/bcds/h2h4_p3/benchmark/results-p3/keys/n31-block-1"

if __name__ == "__main__":
    what, rep = sys.argv[1], int(sys.argv[2])
    if what == "pair":
        p5.run("p3pair", dict(scenario=sys.argv[3], rep=rep, keys_dir=KEYS, nodes=31, net="wide", epoch_length=25,
                              build="trust2"), 30)
    else:
        p5.run("p3stall", dict(scenario="stall", rep=rep, nodes=31, net="base", epoch_length=25, build="trust2",
                               faults=9, fault="crash", fault_nodes=2, fault_at=33 + 7 * rep, g2_no_reputation=True,
                               debug=True), 80)
