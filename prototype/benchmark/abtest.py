"""DESIGN.md 15.81: does the ask-once limit of 19ba7a9 raise the latency under 10% late messages?
Three arms on the same node keys per block (--keys-dir), n = 31, base network, 10,000 tx/s, epochs of 25 rounds, 10% late
messages (model P), 180 s after the warm-up; the order of the arms rotates with the block:
ask       Trust 2.0 of the last batch (19ba7a9: a held-back proposal asks for its block at most once per second)
noask     the same source with that limit taken out of propose(), so the held-back proposal asks again every time, as
          before 19ba7a9; built in another directory
baseline  the upstream baseline
TTRU_ASK_DIR and TTRU_NOASK_DIR name the directories of the two Trust 2.0 builds (each with node and client); a run
points TTRU_TRUST2_DIR (run_local.py) at one of them. The logs of every run are kept in results-ab/ab_logs/.
Run from prototype/benchmark/, block 1 first as a pilot, then the others:
    mkdir -p results-ab && (setsid nohup python3 abtest.py 1 > results-ab/run-1.log 2>&1 < /dev/null &)
    (setsid nohup python3 abtest.py 2-10 > results-ab/run-2-10.log 2>&1 < /dev/null &)
A run already in results-ab/ab.csv is skipped. Statistics: abstat.py."""
import csv
import os
import sys
os.environ["TTRU_OUT"] = "results-ab"
import p5

OUT = "results-ab"
p5.OUT = OUT
ARMS = ("ask", "noask", "baseline")
DURATION = 180


def done():
    path = f"{OUT}/ab.csv"
    if not os.path.exists(path):
        return set()
    with open(path) as fh:
        return {(r["arm"], r["rep"]) for r in csv.DictReader(fh)}


def main(blocks):
    dirs = {"ask": os.environ["TTRU_ASK_DIR"], "noask": os.environ["TTRU_NOASK_DIR"]}
    os.makedirs(OUT, exist_ok=True)
    for block in blocks:
        keys = os.path.abspath(f"{OUT}/keys/block-{block}")
        for arm in ARMS[block % 3:] + ARMS[:block % 3]:
            if (arm, str(block)) in done():
                continue
            if arm == "baseline":
                os.environ.pop("TTRU_TRUST2_DIR", None)
            else:
                os.environ["TTRU_TRUST2_DIR"] = dirs[arm]
            config = dict(scenario="late", build="baseline" if arm == "baseline" else "trust2", nodes=31, net="base",
                          epoch_length=25, late_p=0.1, rep=block, keys_dir=keys)
            row = p5.run("ab", config, DURATION, keep_logs=f"{arm}-b{block}", extra=lambda logs, arm=arm: dict(arm=arm))
            if row is None:
                print(f"FAILED {arm} block {block}", flush=True)
    print("abtest done", flush=True)


if __name__ == "__main__":      # the pool of the log parser starts a fork server that imports this file again
    first, _, last = sys.argv[1].partition("-")
    main(range(int(first), int(last or first) + 1))
