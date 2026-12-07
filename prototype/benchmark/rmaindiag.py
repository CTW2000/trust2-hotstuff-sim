"""A diagnosis for DESIGN.md 15.72, not a batch of results: in the batch of 15.71 Trust 2.0 convicted one honest member
under 10% independently late messages (cell A-P10-trust2, block 6), where three of the 40 runs of the cell P10 had a
node enter a new epoch 9.6 to 19.3 s after the first node and that node was accused 3 to 5 times. No logs of those
runs were kept.

This repeats the cell (Trust 2.0 rule, model P at 10%, the settings of rmain.py) on the keys of blocks 6, 3 and 8 in
turn and keeps the logs of the runs in which it happens again: a handover lag of 9 s or more, or one honest member
accused 3 times or more. It stops after `hits` such runs or `runs` runs. Rows go to results-rmain-diag/diag.csv,
facts to results-rmain-diag/facts/, the logs kept to results-rmain-diag/diag_logs/.
Run from prototype/benchmark/ on the server:
    (setsid nohup python3 rmaindiag.py 30 2 > rmaindiag.log 2>&1 < /dev/null &)"""
import os
import sys

os.environ["TTRU_OUT"] = "results-rmain-diag"
import p5
import rmain

OUT = "results-rmain-diag"
KEYS = (6, 3, 8)

if __name__ == "__main__":      # the pool of the log parser starts a fork server that imports this file again
    os.environ["TTRU_OUT"] = rmain.OUT = p5.OUT = OUT       # importing rmain set it for its batch
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    hits = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    found = 0
    for i in range(1, runs + 1):
        block = KEYS[(i - 1) % len(KEYS)]
        tag = f"diag-P10-trust2-b{block}-{i}"
        path = f"{OUT}/facts/{tag}.json"
        if os.path.exists(path):
            continue
        extra = lambda logs, path=path: {**p5.local_stats(logs), **rmain.facts(logs, path)}
        row = p5.run("diag", dict(rep=i, keys_dir=os.path.abspath(f"results-rmain/keys/block-{block}"), **rmain.BASE,
                                  scenario="P10", leader_rule="trust2", **rmain.lateness("P", 10)),
                     rmain.DURATION, keep_logs=tag, extra=extra)
        if row is None:
            print(f"FAILED {tag}", flush=True)
            continue
        hit = float(row["lag_max_ms"]) >= 9000 or float(row.get("honest_max_accusations_per_node") or 0) >= 3
        print(f"{tag}: lag_max {row['lag_max_ms']} ms, most accusations of one honest member "
              f"{row.get('honest_max_accusations_per_node')}, honest convictions {row.get('honest_convictions')}"
              f"{' -- kept' if hit else ''}", flush=True)
        if hit:
            found += 1
            if found >= hits:
                break
        else:
            os.remove(f"{OUT}/diag_logs/{tag}.tgz")
    print(f"rmaindiag done: {found} runs kept", flush=True)
