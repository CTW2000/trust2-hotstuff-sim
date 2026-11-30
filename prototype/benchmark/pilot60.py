"""DESIGN.md 15.60, a pilot: two changes of the implementation, in both builds, under 10% late messages.

cache   --verified-cache: a signature check that passed is remembered and not computed again. The question: do the
        two rounds after a stalled round get as short as the others (15.59, item 1)?
retry   --sync-retry-delay 1000: a block still missing after 1 s is asked of every node (before: after 10 s, checked
        every 5 s, later than the late block itself). The question: do the freezes of a node's ledger of about 5 s
        go away, and with them the rounds whose leader cannot act at an epoch boundary and the accusations of
        honest leaders (15.59)?

No rule of the protocol changes. n = 31, base network, epochs of 25 rounds, 10,000 tx/s, 180 s after a warm-up of
10 s; Trust 2.0 runs with --proof-holder-leads (15.58). The runs of a block share their node keys, those of the same
block of results-trial/ when they are there:

late-baseline          the baseline
late-baseline-both     the baseline with both changes
late-holder            Trust 2.0
late-holder-cache      Trust 2.0 with the first change
late-holder-retry      Trust 2.0 with the second
late-holder-both       Trust 2.0 with both

Every run keeps its logs (results-pilot60/pilot_logs/) for latesrc.py and probe59/. One block first:
    mkdir -p results-pilot60 && (setsid nohup python3 pilot60.py 1 > results-pilot60/run-1.log 2>&1 < /dev/null &)
The repetitions (DESIGN.md 15.60, fixed there before the runs): blocks 2-9 with four arms, the baseline and Trust 2.0,
each without the changes and with both; within a block the order of the four rotates with the block number:
    (setsid nohup python3 pilot60.py 2-9 four > results-pilot60/run-rep.log 2>&1 < /dev/null &)
A run whose facts file exists is skipped; while results-pilot60/pause exists the batch waits before its next run."""
import json
import os
import shutil
import sys
import time

os.environ["TTRU_OUT"] = "results-pilot60"
import p5
import rmain                                    # for its facts(); it sets TTRU_OUT for its own batch on import
from stallstat import stats as stall_stats

os.environ["TTRU_OUT"] = "results-pilot60"
OUT = "results-pilot60"
p5.OUT = OUT
DURATION = 180
RETRY = 1000
BASE = dict(nodes=31, net="base", scenario="late", epoch_length=25, late_p=0.1)
HOLDER = dict(build="trust2", proof_holder_leads=True)
FOUR = ("late-baseline", "late-baseline-both", "late-holder", "late-holder-both")


def cells(block, only=None):
    arms = [("late-baseline", dict(build="baseline")),
            ("late-holder", dict(HOLDER)),
            ("late-holder-cache", dict(HOLDER, verified_cache=True)),
            ("late-holder-retry", dict(HOLDER, sync_retry_delay=RETRY)),
            ("late-holder-both", dict(HOLDER, verified_cache=True, sync_retry_delay=RETRY)),
            ("late-baseline-both", dict(build="baseline", verified_cache=True, sync_retry_delay=RETRY))]
    arms = [(tag, arm) for tag, arm in arms if not only or tag in only]
    shift = (block - 1) % len(arms)
    return arms[shift:] + arms[:shift]


def extra_for(config, path):
    def extra(logs):
        stall = stall_stats(logs, 25)
        out = dict(stalls=len(stall["stalls"]), stalls_near=stall["near"], stall_anchors=stall["anchors"])
        if config["build"] == "trust2":
            out.update(p5.local_stats(logs))
            out.update(rmain.facts(logs, path))
        else:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as fh:
                json.dump({}, fh)
        return out
    return extra


def main(blocks, duration=DURATION, only=None):
    for block in blocks:
        keys = os.path.abspath(f"{OUT}/keys/block-{block}")
        shared = f"results-trial/keys/block-{block}"
        if not os.path.isdir(keys) and os.path.isdir(shared):
            shutil.copytree(shared, keys)
        for tag, arm in cells(block, only):
            path = f"{OUT}/facts/{tag}-b{block}.json"
            if os.path.exists(path):
                continue
            while os.path.exists(f"{OUT}/pause"):
                time.sleep(30)
            config = dict(rep=block, keys_dir=keys, **BASE, **arm)
            row = p5.run("pilot", config, duration, keep_logs=f"{tag}-b{block}", extra=extra_for(config, path))
            if row is None:
                print(f"FAILED {tag} block {block}", flush=True)
    print("pilot60 done", flush=True)


def blocks_of(arg):
    if "-" in arg:
        first, last = arg.split("-")
        return range(int(first), int(last) + 1)
    return [int(arg)]


if __name__ == "__main__":      # the pool of the log parser starts a fork server that imports this file again
    if len(sys.argv) > 1 and sys.argv[1] == "smoke":         # two short runs with both changes into results-pilot60-smoke
        OUT = "results-pilot60-smoke"
        os.environ["TTRU_OUT"] = OUT
        p5.OUT = OUT
        shutil.rmtree(OUT, ignore_errors=True)
        main(blocks=(1,), duration=40, only=("late-holder-both", "late-baseline-both"))
    else:
        main(blocks_of(sys.argv[1]) if len(sys.argv) > 1 else [1], only=FOUR if "four" in sys.argv[2:] else None)
