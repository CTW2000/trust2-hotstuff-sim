"""A diagnosis, not a batch of results (DESIGN.md 15.73): the cell P10 (Trust 2.0 rule, model P at 10%, the settings
of rmain.py) with the nodes logging at debug level, to see what a node waits for while its ledger stands still.
Repeats on the keys of blocks 6, 3 and 8 in turn and keeps the logs of the runs with a handover lag of 9 s or more, one
honest member accused 3 times or more, or a stall of a ledger of 6.5 s or more; of every run it keeps the summary of
dbgroot.py. It stops after `hits` such runs or `runs` runs. Rows go to results-stalldbg/dbg.csv.
Run from prototype/benchmark/ on the server:
    (setsid nohup python3 stalldbg.py 20 2 > stalldbg.log 2>&1 < /dev/null &)"""
import os
import re
import subprocess
import sys

os.environ["TTRU_OUT"] = "results-stalldbg"
import p5
import rmain

OUT = "results-stalldbg"
KEYS = (6, 3, 8)

def accused(logs, path):
    """The most accusations of one member and the members excluded, from node 0's ledger (rmain.facts does not read
    logs at debug level)."""
    count, excluded = {}, 0
    with open(f"{logs}/node-0.log", errors="replace") as fh:
        for line in fh:
            m = re.search(r"G2: accusation of round \d+ led by (\S+)", line)
            if m:
                count[m.group(1)] = count.get(m.group(1), 0) + 1
            if "excluded from leading" in line:
                excluded += 1
    with open(path, "w") as fh:
        fh.write(repr(count))
    return dict(honest_max_accusations_per_node=max(count.values(), default=0), honest_convictions=excluded)


if __name__ == "__main__":      # the pool of the log parser starts a fork server that imports this file again
    os.environ["TTRU_OUT"] = rmain.OUT = p5.OUT = OUT       # importing rmain set it for its batch
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    hits = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    first = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    found = 0
    os.makedirs(f"{OUT}/facts", exist_ok=True)
    for i in range(first, first + runs):
        block = KEYS[(i - 1) % len(KEYS)]
        tag = f"dbg-P10-trust2-b{block}-{i}"
        path = f"{OUT}/facts/{tag}.json"
        if os.path.exists(path):
            continue
        extra = lambda logs, path=path: accused(logs, path)
        row = p5.run("dbg", dict(rep=i, keys_dir=os.path.abspath(f"results-rmain/keys/block-{block}"), **rmain.BASE,
                                 scenario="P10", leader_rule="trust2", debug=True, **rmain.lateness("P", 10)),
                     rmain.DURATION, keep_logs=tag, extra=extra)
        if row is None:
            print(f"FAILED {tag}", flush=True)
            continue
        root = subprocess.run(["python3", "dbgroot.py", "logs", "4.5"], capture_output=True, text=True).stdout
        with open(f"{OUT}/root-{tag}.txt", "w") as fh:
            fh.write(root)
        longest = max([float(x) for x in re.findall(r"stall\s+([\d.]+) s", root)] or [0.0])
        hit = (float(row["lag_max_ms"]) >= 9000 or float(row.get("honest_max_accusations_per_node") or 0) >= 3
               or longest >= 6.5)
        print(f"{tag}: lag_max {row['lag_max_ms']} ms, longest stall {longest} s, most accusations of one honest "
              f"member {row.get('honest_max_accusations_per_node')}, honest convictions "
              f"{row.get('honest_convictions')}{' -- kept' if hit else ''}", flush=True)
        if hit:
            found += 1
            if found >= hits:
                break
        else:
            os.remove(f"{OUT}/dbg_logs/{tag}.tgz")
    print(f"stalldbg done: {found} runs kept", flush=True)
