"""INFO logs of a kept run: for a stall (node, after round r0), the times the other nodes committed the rounds
around it, the rounds that timed out, and when the stalled node's ledger moved again.
    python3 longstall.py DIR NODE R0 [NODE R0 ...]"""
import glob, os, re, sys
from datetime import datetime

def ts(line):
    m = re.match(r"^\[(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3})Z ", line)
    return datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S.%f").timestamp() if m else None

def clock(t):
    return datetime.utcfromtimestamp(t).strftime("%M:%S.%f")[:-3]

d = sys.argv[1]
commit, created, timeout = {}, {}, {}
for path in glob.glob(os.path.join(d, "node-*.log")):
    i = int(re.findall(r"\d+", os.path.basename(path))[0])
    seen = set()
    for line in open(path, errors="replace"):
        if " -> " in line:
            m = re.search(r"\] Created B(\d+) -> ", line)
            if m and int(m.group(1)) not in created:
                created[int(m.group(1))] = (ts(line), i)
            continue
        m = re.search(r"\] Committed B(\d+)$", line.rstrip())
        if m:
            r = int(m.group(1))
            if r not in seen:
                seen.add(r)
                commit.setdefault(r, {})[i] = ts(line)
            continue
        m = re.search(r"Timeout reached for round (\d+)", line)
        if m:
            timeout.setdefault(int(m.group(1)), {}).setdefault(i, ts(line))
        m = re.search(r"\] Created B(\d+)$", line.rstrip())
        if m and int(m.group(1)) not in created:
            created[int(m.group(1))] = (ts(line), i)
args = sys.argv[2:]
for node, r0 in zip(map(int, args[0::2]), map(int, args[1::2])):
    print(f"== node {node}, ledger stops after B{r0}")
    rounds = sorted(r for r in set(commit) | set(timeout) | set(created) if r0 - 2 <= r <= r0 + 12)
    for r in rounds:
        c = commit.get(r, {})
        first = min(c.values()) if c else None
        mine = c.get(node)
        cr = created.get(r)
        to = timeout.get(r, {})
        print(f"  round {r}: created {clock(cr[0]) + ' by node %d' % cr[1] if cr else '--':24s} "
              f"first commit {clock(first) if first else '--':10s} this node {clock(mine) if mine else '--':10s} "
              f"{'(+%.2f s)' % (mine - first) if mine and first else '':10s} "
              f"timeouts {len(to)}{' first ' + clock(min(to.values())) if to else ''}"
              f"{' this node ' + clock(to[node]) if node in to else ''}")
