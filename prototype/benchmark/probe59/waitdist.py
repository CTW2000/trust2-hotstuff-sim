"""Waits of the batches whose block ends an ordinary gap (no stall, no handover, not right after a stall, < 0.2 s)."""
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
    stall_t = sorted(median(t) for r, t in p["timeouts"].items() if len(t) >= f + 1)
    terminals = sorted({t for es in p["entries"].values() for _, _, t in es})
    blocks = sorted({r for _, r in done.values() if r in created})
    ordinary, prev_stall = set(), False
    for a, b in zip(blocks, blocks[1:]):
        s = bisect_right(stalled, b - 1) - bisect_right(stalled, a - 1)
        i = bisect_right(terminals, a - 1)
        handover = i < len(terminals) and terminals[i] < b
        if s == 0 and not handover and not prev_stall and created[b][0] - created[a][0] < .2:
            ordinary.add(b)
        prev_stall = s > 0
    out, total = [], 0
    # entry times of epochs (first node), to see whether a long wait spans a handover
    firsts = sorted({min(t for t, e2, _ in es if e2 == e) for es in p["entries"].values() for _, e, _ in es}) if p["entries"] else []
    ent = sorted(t for es in p["entries"].values() for t, _, _ in es)
    for x, (t, r) in done.items():
        if x in born and r in created:
            total += 1
            if r in ordinary:
                w = created[r][0] - born[x]
                st = bisect_right(stall_t, created[r][0]) - bisect_right(stall_t, born[x])
                out.append((w, st))
    return out, total

if __name__ == "__main__":
    with Pool(8) as pool:
        for a in sys.argv[1:]:
            label, patterns = a.split("=", 1)
            paths = sorted(p for pat in patterns.split(",") for p in glob.glob(pat))
            res = pool.map(one, paths)
            rows = [x for r in res for x in r[0]]
            total = sum(r[1] for r in res)
            print(f"\n{label}: {len(rows)} batches ({100*len(rows)/total:.1f}%) in blocks ending an ordinary gap; mean wait {1000*mean(x[0] for x in rows):.0f} ms, median {1000*median(x[0] for x in rows):.0f}")
            for lo, hi in ((0, .2), (.2, .4), (.4, 1), (1, 2), (2, 4), (4, 99)):
                v = [x for x in rows if lo <= x[0] < hi]
                if v:
                    print(f"  wait {lo}-{hi} s: {100*len(v)/len(rows):.2f}% of them, contribution to the arm's mean wait {1000*sum(x[0] for x in v)/total:.1f} ms; a stall between birth and block in {100*mean(1 if x[1] else 0 for x in v):.0f}%")
