"""How often a node's commits freeze: per node, pauses between consecutive commits that the fastest node did not have."""
import glob, re, sys, tarfile, tempfile, shutil
from collections import defaultdict
from datetime import datetime
from multiprocessing import Pool
from statistics import mean, median
def ts(line): return datetime.fromisoformat(line[1:24]).timestamp()

def one(path):
    d = tempfile.mkdtemp()
    with tarfile.open(path) as tar:
        tar.extractall(d)
    com = defaultdict(dict)                       # round -> node -> time
    for log in glob.glob(d + "/logs/node-*.log"):
        node = int(re.search(r"node-(\d+)", log).group(1))
        for line in open(log):
            if "] Committed B" in line:
                body = line[line.index("] Committed B") + 13:].rstrip()
                if body.isdigit():
                    com[int(body)][node] = ts(line)
    shutil.rmtree(d, ignore_errors=True)
    n = len(glob.glob(d + "/logs/node-*.log")) or 31
    rounds = sorted(com)
    first = {r: min(com[r].values()) for r in rounds}
    lag = []                                      # per (round, node): commit lag behind the first node
    for r in rounds:
        for node, t in com[r].items():
            lag.append(t - first[r])
    span = first[rounds[-1]] - first[rounds[0]]
    # node-time with the ledger more than x behind: integrate lag over rounds (approx. by per-round lag * round spacing)
    behind = defaultdict(float)
    for a, b in zip(rounds, rounds[1:]):
        dt = first[b] - first[a]
        for node, t in com[a].items():
            for x in (0.5, 1.0, 3.0):
                if t - first[a] > x:
                    behind[x] += dt
    episodes = 0
    for node in range(31):
        was = False
        for r in rounds:
            t = com[r].get(node)
            late = t is not None and t - first[r] > 3.0
            if late and not was:
                episodes += 1
            was = late
    return dict(lag=lag, span=span, behind=dict(behind), episodes=episodes, nodes=31)

if __name__ == "__main__":
    with Pool(8) as pool:
        for a in sys.argv[1:]:
            label, patterns = a.split("=", 1)
            paths = sorted(p for pat in patterns.split(",") for p in glob.glob(pat))
            res = pool.map(one, paths)
            lag = [x for r in res for x in r["lag"]]
            node_time = sum(r["span"] * r["nodes"] for r in res)
            print(f"{label}: commits behind the first node by more than 0.5 s {100*sum(1 for x in lag if x > .5)/len(lag):.2f}%, 1 s {100*sum(1 for x in lag if x > 1)/len(lag):.2f}%, "
                  f"3 s {100*sum(1 for x in lag if x > 3)/len(lag):.2f}%; share of node-time with the ledger more than 0.5/1/3 s behind: "
                  + "/".join(f"{100*sum(r['behind'].get(x, 0) for r in res)/node_time:.2f}%" for x in (0.5, 1.0, 3.0))
                  + f"; episodes of more than 3 s per 180 s of a run: {180*sum(r['episodes'] for r in res)/sum(r['span'] for r in res):.1f}")
