"""DESIGN.md 15.68: smoke runs of the build with P3. Checks that nothing broke, not results.

1. The normal case at n = 31 on the node keys of block 1 of the pilot of DESIGN.md 15.66 (base and wide network,
   30 s): the rows of that pilot, made with the build before P3, are the reference.
2. One run under 30% late messages (120 s, debug logs): rounds that outlive a second timer are where P3 acts.
"""
import os

os.environ["TTRU_OUT"] = "results-p3"
import p5

p5.OUT = "results-p3"

if __name__ == "__main__":
    keys = os.path.abspath("results-p3/keys/n31-block-1")
    for net in ("base", "wide"):
        p5.run("p3n", dict(scenario="normal", rep=1, keys_dir=keys, nodes=31, net=net, epoch_length=25, build="trust2"), 30)
    p5.run("p3late", dict(scenario="late30", rep=1, nodes=31, net="base", epoch_length=25, build="trust2", late_p=0.3,
                          debug=True), 120)
    print("SMOKEDONE", flush=True)
