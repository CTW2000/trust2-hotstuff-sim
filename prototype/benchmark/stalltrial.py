"""A pilot, not a batch of results (DESIGN.md 15.73): the cell P10 (Trust 2.0 rule, model P at 10%, the settings of
rmain.py) on the trial build, one run per arm, the nodes logging at debug level:
    current   the behaviour of the main line (both switches off)
    refetch   --refetch
    retry1    --sync-retry-delay 1000
    both      --refetch --sync-retry-delay 1000
    once      --ask-once
    ours      --refetch --ask-once                              (the two changes in the handover code of Trust 2.0)
    all       --refetch --ask-once --sync-retry-delay 1000
Of every run it keeps the summary of dbgroot.py (stalls of 2.5 s or more) and the logs. Rows go to
results-stalltrial/trial.csv. Run from prototype/benchmark/ of the trial directory on the server:
    (setsid nohup python3 stalltrial.py 3 1 > stalltrial.log 2>&1 < /dev/null &)"""
import os
import re
import subprocess
import sys

os.environ["TTRU_OUT"] = "results-stalltrial"
import p5
import rmain

OUT = "results-stalltrial"
ARMS = {"current": {}, "refetch": dict(refetch=True), "retry1": dict(sync_retry_delay=1000),
        "both": dict(refetch=True, sync_retry_delay=1000), "once": dict(ask_once=True),
        "ours": dict(refetch=True, ask_once=True), "all": dict(refetch=True, ask_once=True, sync_retry_delay=1000)}


def accused(logs, path):
    count, excluded, no_table, waits, copies = {}, 0, 0, {}, {}
    for name in sorted(os.listdir(logs)):
        if not name.startswith("node-"):
            continue
        with open(f"{logs}/{name}", errors="replace") as fh:
            for line in fh:
                if name == "node-0.log":
                    m = re.search(r"G2: accusation of round \d+ led by (\S+)", line)
                    if m:
                        count[m.group(1)] = count.get(m.group(1), 0) + 1
                    if "excluded from leading" in line:
                        excluded += 1
                if "No weight table" in line:
                    no_table += 1
                m = re.search(r"Proposal for round (\d+) waits for", line)
                if m:       # a held-back proposal: one line per try, and without --ask-once one request per try
                    waits[(name, m.group(1))] = waits.get((name, m.group(1)), 0) + 1
                m = re.search(r"Processing (\S+): B\(", line)
                if m:       # every copy of a block that reaches the node
                    copies[(name, m.group(1))] = copies.get((name, m.group(1)), 0) + 1
    with open(path, "w") as fh:
        fh.write(repr(count))
    return dict(honest_max_accusations_per_node=max(count.values(), default=0), honest_accusations=sum(count.values()),
                honest_convictions=excluded, no_table=no_table, waits_most=max(waits.values(), default=0),
                waits_over_50=sum(1 for n in waits.values() if n > 50),
                copies_most=max(copies.values(), default=0))


if __name__ == "__main__":      # the pool of the log parser starts a fork server that imports this file again
    os.environ["TTRU_OUT"] = rmain.OUT = p5.OUT = OUT       # importing rmain set it for its batch
    block = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    rep = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    arms = sys.argv[3].split(",") if len(sys.argv) > 3 else list(ARMS)
    os.makedirs(f"{OUT}/facts", exist_ok=True)
    for arm in arms:
        tag = f"trial-{arm}-b{block}-{rep}"
        path = f"{OUT}/facts/{tag}.txt"
        if os.path.exists(path):
            continue
        extra = lambda logs, path=path: accused(logs, path)
        row = p5.run("trial", dict(rep=rep, keys_dir=os.path.abspath(f"results-rmain/keys/block-{block}"),
                                   **rmain.BASE, scenario=f"P10-{arm}", leader_rule="trust2", debug=True,
                                   **rmain.lateness("P", 10), **ARMS[arm]),
                     rmain.DURATION, keep_logs=tag, extra=extra)
        if row is None:
            print(f"FAILED {tag}", flush=True)
            continue
        root = subprocess.run(["python3", "dbgroot.py", "logs", "2.5"], capture_output=True, text=True).stdout
        with open(f"{OUT}/root-{tag}.txt", "w") as fh:
            fh.write(root)
        stalls = sorted(float(x) for x in re.findall(r"stall\s+([\d.]+) s", root))
        print(f"{tag}: e2e {row['e2e_latency_ms']} ms, rounds {row['top_round']}, timeout rounds "
              f"{row['timeout_rounds']}, lag median {row['lag_median_ms']} max {row['lag_max_ms']} ms, "
              f"ledger stalls >= 2.5 s: {len(stalls)} (>= 4.5 s: {sum(1 for s in stalls if s >= 4.5)}, longest "
              f"{stalls[-1] if stalls else 0}), no-table refusals {row['no_table']}, accusations "
              f"{row['honest_accusations']} (most of one member {row['honest_max_accusations_per_node']}), "
              f"convictions {row['honest_convictions']}, most tries of one held-back proposal {row['waits_most']} "
              f"(over 50 tries: {row['waits_over_50']} proposals), most copies of one block at one node "
              f"{row['copies_most']}",
              flush=True)
        print("   " + root.splitlines()[0] if root else "   no summary", flush=True)
    print("stalltrial done", flush=True)
