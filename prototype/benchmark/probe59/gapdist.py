"""Gaps without a stalled round and not across a handover: how long, and what the long ones have in common."""
import glob, sys
from bisect import bisect_right
from collections import Counter, defaultdict
from statistics import mean, median
from multiprocessing import Pool
import latesrc as L

def one(path):
    p = L.parse(path)
    n, created, done, born = p["n"], p["created"], p["done"], p["born"]
    f = (n - 1) // 3
    stalled = sorted(r for r, t in p["timeouts"].items() if len(t) >= f + 1)
    terminals = sorted({t for es in p["entries"].values() for _, _, t in es})
    times = {node: sorted(es) for node, es in p["entries"].items()}
    marks = sorted((t, e) for es in times.values() for t, e, _ in es)
    front_t, front_e = [], []
    for t, e in marks:
        if not front_e or e > front_e[-1]:
            front_t.append(t); front_e.append(e)
    def is_behind(node, t):
        i = bisect_right(front_t, t)
        if i == 0: return False
        es = times.get(node, [])
        j = bisect_right(es, (t, 10**9, 10**9))
        return (es[j - 1][1] if j else 1) < front_e[i - 1]
    blocks = sorted({r for _, r in done.values() if r in created})
    waits = defaultdict(lambda: [0, 0.0])
    for x, (t, r) in done.items():
        if x in born and r in created:
            waits[r][0] += 1; waits[r][1] += created[r][0] - born[x]
    rows = []
    prev_stall = False
    for a, b in zip(blocks, blocks[1:]):
        s = bisect_right(stalled, b - 1) - bisect_right(stalled, a - 1)
        i = bisect_right(terminals, a - 1)
        handover = i < len(terminals) and terminals[i] < b
        if s == 0 and not handover:
            g = created[b][0] - created[a][0]
            part = sum(len(p["timeouts"].get(x, ())) for x in range(a, b))
            off = None
            if terminals:
                j = bisect_right(terminals, b)
                off = b - terminals[j - 1] if j else None
            rows.append((g, waits[b][0], waits[b][1], prev_stall, b - a, part, is_behind(created[b][1], created[a][0]), off))
        prev_stall = s > 0
    total = sum(v[0] for v in waits.values())
    return rows, total

if __name__ == "__main__":
    with Pool(8) as pool:
        for a in sys.argv[1:]:
            label, patterns = a.split("=", 1)
            paths = sorted(p for pat in patterns.split(",") for p in glob.glob(pat))
            res = pool.map(one, paths)
            rows = [x for r in res for x in r[0]]
            total = sum(r[1] for r in res)
            print(f"\n{label}: {len(rows)} gaps without a stall, not across a handover; contribution to the mean wait {1000*sum(x[2] for x in rows)/total:.1f} ms")
            for name, sel in (("right after a gap with a stall", lambda x: x[3]), ("others", lambda x: not x[3])):
                for lo, hi in ((0, .2), (.2, .35), (.35, .7), (.7, 99)):
                    v = [x for x in rows if sel(x) and lo <= x[0] < hi]
                    if not v: continue
                    print(f"  {name}, gap {lo}-{hi} s: {len(v)} ({100*len(v)/len(rows):.2f}%), batches {100*sum(x[1] for x in v)/total:.1f}%, mean wait {1000*sum(x[2] for x in v)/max(1,sum(x[1] for x in v)):.0f} ms, "
                          f"contribution {1000*sum(x[2] for x in v)/total:.1f} ms; rounds spanned mean {mean(x[4] for x in v):.2f}; nodes timing out inside mean {mean(x[5] for x in v):.1f}; "
                          f"author behind {100*mean(x[6] for x in v):.0f}%")
            longs = [x for x in rows if not x[3] and x[0] >= .35]
            offs = Counter(x[7] for x in longs)
            print("  long gaps (>= 0.35 s, not after a stall) by rounds since the last terminal block:", sorted(offs.items(), key=lambda kv: (kv[0] is None, kv[0]))[:30])
