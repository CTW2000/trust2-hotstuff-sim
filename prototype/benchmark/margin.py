"""DESIGN.md 15.65: unresponsive weight that builds up, with and without the reputation budget, on the prototype.

The claim to test (paper, section on the safety boundary of the weights): reductions that fall on nodes which are
down leave the others a quorum beyond one third of unresponsive base weight. So far only the simulator showed it.

31 nodes of equal weight, base network, epochs of 25 rounds, 10,000 tx/s. 9 nodes are never started (29.0%); a
10th, 11th, 12th and 13th node crash one after another (32.3%, 35.5%, 38.7%, 41.9% down), 300 s apart, the first
at 480 s. The two arms of a block share their node keys:

budget       the protocol, B_rep = 0.10
no-budget    --g2-no-reputation: a conviction only excludes from leader election (B_rep = 0)

Expected by the quorum arithmetic: without the budget the chain stops when the 11th node goes down (20 of 31 is
below two thirds); with it the chain goes on with 11 and 12 nodes down and stops at 13.

    mkdir -p results-margin && (setsid nohup python3 margin.py 1 > results-margin/run-1.log 2>&1 < /dev/null &)

Per run, from the log of node 0: the blocks committed in each phase (before the first crash, between crashes, after
the last), the time of the last commit, and the total reduction of the table (base weight times 1 - r, summed; the
budget caps what takes effect) at each crash.
"""
import os
import re
import sys
from datetime import datetime
from glob import glob

os.environ["TTRU_OUT"] = "results-margin"
import p5

OUT = "results-margin"
p5.OUT = OUT
NODES, DOWN, CRASHES = 31, 9, 4
CRASH_AT, STEP, TOTAL = 480, 300, 1680
ARMS = [("budget", {}), ("no-budget", dict(g2_no_reputation=True))]
LINE = re.compile(r"\[(\S+)Z (\w+) +(\S+)\] (.*)$")


def read(path):
    with open(path, errors="replace") as fh:
        for line in fh:
            m = LINE.match(line.rstrip())
            if m:
                yield datetime.fromisoformat(m.group(1)).timestamp(), m.group(4)


def last_time(path):
    stamp = None
    for stamp, _ in read(path):
        pass
    return stamp


def phases(logs):
    """Commits per phase and the reductions at each crash, from node 0 (a client node: it is never crashed)."""
    crashed = sorted(glob(os.path.join(logs, "node-*.log")), key=lambda p: int(re.search(r"-(\d+)\.log$", p).group(1)))
    crashes = sorted(last_time(p) for p in crashed[4:4 + CRASHES])      # the fault nodes follow the 4 client nodes
    start, commits, base, r, cut = None, [], {}, {}, []
    pending = list(crashes)
    for stamp, text in read(os.path.join(logs, "node-0.log")):
        start = start or stamp
        while pending and stamp >= pending[0]:                           # the reductions on the ledger at a crash
            total = sum(b * (1_000_000 - r.get(who, 1_000_000)) for who, b in base.items()) / 1e12
            cut.append(round(total, 4))
            pending.pop(0)
        m = re.match(r"Ledger: B(\d+) ", text)
        if m:
            commits.append((stamp, int(m.group(1))))
            continue
        m = re.match(r"T_tru base weight of (\S+) is (\d+) ppm", text)
        if m:
            base[m.group(1)] = int(m.group(2))
            continue
        m = re.match(r"G2: reputation of (\S+) is (\d+) ppm", text)
        if m:
            r[m.group(1)] = int(m.group(2))
    edges = [start] + crashes + [float("inf")]
    out = {}
    for k in range(len(edges) - 1):
        inside = [(t, b) for t, b in commits if edges[k] <= t < edges[k + 1]]
        out[f"blocks_p{k}"] = len(inside)
        out[f"rounds_p{k}"] = inside[-1][1] - inside[0][1] if inside else 0
        # commits later than 30 s into the phase: the chain went on with this many nodes down
        out[f"late_blocks_p{k}"] = sum(1 for t, _ in inside if t >= edges[k] + 30)
    for k, value in enumerate(cut):
        out[f"cut_at_crash{k + 1}"] = value
    out["crash_s"] = "/".join(str(round(t - start)) for t in crashes)
    out["last_commit_s"] = round(commits[-1][0] - start) if commits else 0
    out["r_min_ppm"] = min(r.values()) if r else 1_000_000
    out["reduced_members"] = sum(1 for v in r.values() if v < 1_000_000)
    return out


def main(blocks):
    for block in blocks:
        keys = os.path.abspath(f"{OUT}/keys/n{NODES}-block-{block}")
        shift = (block - 1) % len(ARMS)
        for tag, arm in ARMS[shift:] + ARMS[:shift]:
            config = dict(scenario=tag, rep=block, keys_dir=keys, nodes=NODES, net="base", epoch_length=25,
                          faults=DOWN, fault="crash", fault_nodes=CRASHES, fault_at=CRASH_AT, fault_step=STEP, **arm)
            if p5.run("margin", config, TOTAL - p5.WARMUP, extra=phases) is None:
                print(f"FAILED {tag} block {block}", flush=True)
    print("margin done", flush=True)


if __name__ == "__main__":
    spec = sys.argv[1] if len(sys.argv) > 1 else "1"
    first, _, last = spec.partition("-")
    main(range(int(first), int(last or first) + 1))
