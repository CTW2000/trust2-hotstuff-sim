"""Distribution of block-to-commit for batches with no stalled round in between; what the slow ones have in common."""
import glob, sys
from bisect import bisect_right
from collections import Counter, defaultdict
from statistics import mean, median
from multiprocessing import Pool
import latesrc as L

def one(path):
    p = L.parse(path)
    n, created, done = p["n"], p["created"], p["done"]
    f = (n - 1) // 3
    stalled = {r: median(t) for r, t in p["timeouts"].items() if len(t) >= f + 1}
    st = sorted(stalled.values())
    nb = Counter(r for _, r in done.values())
    rows = []
    for r, k in nb.items():
        if r not in created or r not in p["commit"]:
            continue
        c, t = created[r][0], p["commit"][r]
        if bisect_right(st, t) - bisect_right(st, c):
            continue
        # what the next rounds look like
        nxt = tuple((x in created, len(p["timeouts"].get(x, ()))) for x in (r, r + 1, r + 2))
        rows.append((t - c, k, nxt))
    return rows

if __name__ == "__main__":
    with Pool(8) as pool:
        for a in sys.argv[1:]:
            label, patterns = a.split("=", 1)
            paths = sorted(p for pat in patterns.split(",") for p in glob.glob(pat))
            rows = [x for rs in pool.map(one, paths) for x in rs]
            tot = sum(k for _, k, _ in rows)
            print(f"\n{label}: {len(rows)} blocks, {tot} batches; per batch mean {1000*sum(d*k for d,k,_ in rows)/tot:.1f} ms, per block mean {1000*mean(d for d,_,_ in rows):.1f}")
            for lo, hi in ((0, .2), (.2, .3), (.3, .4), (.4, .6), (.6, 1.0), (1.0, 99)):
                sel = [x for x in rows if lo <= x[0] < hi]
                kb = sum(k for _, k, _ in sel)
                print(f"  {lo:.1f}-{hi:.1f} s: blocks {100*len(sel)/len(rows):.1f}%, batches {100*kb/tot:.1f}%, contribution {1000*sum(d*k for d,k,_ in sel)/tot:.1f} ms")
            slow = [x for x in rows if x[0] >= .4]
            pat = Counter()
            for d, k, nxt in slow:
                key = " ".join(("B" if c else "-") + ("" if not t else f"/t{'<11' if t < 11 else '>=11'}") for c, t in nxt)
                pat[key] += k
            print("  slow (>= 0.4 s) by rounds r, r+1, r+2 (B: block created; t: nodes that timed out), batches %:",
                  ", ".join(f"[{k}] {100*v/tot:.2f}" for k, v in pat.most_common(8)))
