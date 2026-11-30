"""Stalled rounds whose vote collector (the author of the next block) had a frozen ledger; accusations by cause."""
import glob, json, os, re, sys, tarfile, tempfile, shutil
from bisect import bisect_right
from collections import defaultdict, Counter
from datetime import datetime
from multiprocessing import Pool
from statistics import median
def ts(line): return datetime.fromisoformat(line[1:24]).timestamp()
LAG = 2.0

def one(path):
    d = tempfile.mkdtemp()
    with tarfile.open(path) as tar:
        tar.extractall(d)
    com, created, timeouts, entries, names = defaultdict(dict), {}, defaultdict(list), defaultdict(list), {}
    for log in glob.glob(d + "/logs/node-*.log"):
        node = int(re.search(r"node-(\d+)", log).group(1))
        for line in open(log):
            if "] Committed B" in line:
                body = line[line.index("] Committed B") + 13:].rstrip()
                if body.isdigit():
                    com[int(body)][node] = ts(line)
            elif "] Created B" in line:
                body = line[line.index("] Created B") + 11:].rstrip()
                if body.isdigit():
                    created[int(body)] = (ts(line), node)
            elif "] Timeout reached for round " in line:
                timeouts[int(line.rsplit(" ", 1)[1])].append(ts(line))
            elif "] Entered epoch " in line:
                m = re.search(r"Entered epoch (\d+) at round (\d+) \(terminal block B(\d+)\)", line)
                entries[node].append((ts(line), int(m.group(1)), int(m.group(2)), int(m.group(3))))
            elif "successfully booted" in line:
                m = re.search(r"Node (\S+) successfully booted", line)
                if m: names[m.group(1)] = node
    shutil.rmtree(d, ignore_errors=True)
    n = 31
    rounds = sorted(com)
    first = {r: min(com[r].values()) for r in rounds}
    frozen = defaultdict(list)                    # node -> [(from, to)]
    for node in range(n):
        start = None
        for r in rounds:
            t = com[r].get(node)
            if t is None:
                continue
            if t - first[r] > LAG:
                if start is None:
                    start = first[r]
                end = t
            elif start is not None:
                frozen[node].append((start, end)); start = None
        if start is not None:
            frozen[node].append((start, end))
    def is_frozen(node, t):
        return any(a <= t <= b for a, b in frozen.get(node, ()))
    span = first[rounds[-1]] - first[rounds[0]]
    share = sum(b - a for v in frozen.values() for a, b in v) / (span * n)
    f = 10
    stalled = {r: median(t) for r, t in timeouts.items() if len(t) >= f + 1}
    hit = total = 0
    for r, tau in stalled.items():
        if r + 1 in created:
            total += 1
            if is_frozen(created[r + 1][1], tau - 1.0):
                hit += 1
    # all rounds: share whose next author is frozen when the round begins
    base_hit = base_total = 0
    for r in created:
        if r + 1 in created:
            base_total += 1
            if is_frozen(created[r + 1][1], created[r][0]):
                base_hit += 1
    # accusations: from the facts file next to the logs, if any
    acc = []
    tag = os.path.basename(path)[:-4]
    fp = os.path.join(os.path.dirname(os.path.dirname(path)), "facts", tag + ".json")
    if os.path.exists(fp):
        fj = json.load(open(fp))
        terms = sorted({(e[2], e[3]) for es in entries.values() for e in es})     # (round entered at, terminal)
        firsts = {}
        for es in entries.values():
            for t, e, r, term in es:
                firsts[term] = min(firsts.get(term, 1e18), t)
        for R, name in fj.get("accusations", []):
            node = names.get(name)
            tt = timeouts.get(R)
            t = (min(tt) - 1.0) if tt else None
            prev = [(r, term) for r, term in terms if term < R]
            late_entry = bool(prev) and prev[-1][0] > prev[-1][1] + 2 and R - prev[-1][1] <= 8
            acc.append((R, node, t is not None and node is not None and is_frozen(node, t), late_entry,
                        R - prev[-1][1] if prev else None))
    return dict(share=share, hit=hit, total=total, base_hit=base_hit, base_total=base_total, acc=acc, tag=tag,
                episodes=sum(len(v) for v in frozen.values()), span=span)

if __name__ == "__main__":
    with Pool(8) as pool:
        for a in sys.argv[1:]:
            label, patterns = a.split("=", 1)
            paths = sorted(p for pat in patterns.split(",") for p in glob.glob(pat))
            res = pool.map(one, paths)
            H, T = sum(r["hit"] for r in res), sum(r["total"] for r in res)
            BH, BT = sum(r["base_hit"] for r in res), sum(r["base_total"] for r in res)
            print(f"\n{label}: {len(res)} runs; node-time with the ledger frozen (> {LAG} s behind): {100*sum(r['share']*r['span'] for r in res)/sum(r['span'] for r in res):.2f}%, "
                  f"episodes per 180 s {180*sum(r['episodes'] for r in res)/sum(r['span'] for r in res):.1f}; "
                  f"rounds whose next author is frozen: {BH} of {BT} ({100*BH/BT:.2f}%); stalled rounds whose next author is frozen: {H} of {T} ({100*H/T:.1f}%)")
            for r in res:
                for R, node, fz, late, off in r["acc"]:
                    print(f"   {r['tag']}: accusation of round {R} (node {node}), {off} rounds after the last terminal block; "
                          f"accused frozen: {fz}; epoch entered late (proof formed late): {late}")
