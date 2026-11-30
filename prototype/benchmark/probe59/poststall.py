"""Rounds right after a stalled round: how long they take, by arm; and round length against the size of the block."""
import glob, sys
from collections import Counter, defaultdict
from statistics import mean, median
from multiprocessing import Pool
import latesrc as L

def one(path):
    p = L.parse(path)
    n, created, done = p["n"], p["created"], p["done"]
    f = (n - 1) // 3
    stalled = {r for r, t in p["timeouts"].items() if len(t) >= f + 1}
    tmo = {r: sorted(t) for r, t in p["timeouts"].items()}
    nb = Counter(r for _, r in done.values())
    after, sized = [], []
    for s in stalled:
        if s - 1 in stalled or any(x in stalled for x in (s + 1, s + 2, s + 3)):
            continue
        if not all(x in created for x in (s + 1, s + 2, s + 3, s + 4)):
            continue
        t0 = median(tmo[s])
        after.append((created[s + 1][0] - t0, created[s + 2][0] - created[s + 1][0], created[s + 3][0] - created[s + 2][0],
                      created[s + 4][0] - created[s + 3][0], nb.get(s + 1, 0), s in created,
                      len(tmo.get(s + 1, ())), len(tmo.get(s + 2, ()))))
    for r in created:
        if r + 1 in created and r not in tmo and r - 1 not in stalled and r - 2 not in stalled:
            sized.append((nb.get(r, 0), created[r + 1][0] - created[r][0]))
    return after, sized

if __name__ == "__main__":
    with Pool(8) as pool:
        for a in sys.argv[1:]:
            label, patterns = a.split("=", 1)
            paths = sorted(p for pat in patterns.split(",") for p in glob.glob(pat))
            res = pool.map(one, paths)
            after = [x for r in res for x in r[0]]
            sized = [x for r in res for x in r[1]]
            print(f"\n{label}: {len(after)} lone stalls followed by four blocks")
            for i, name in enumerate(("timeout -> block s+1", "s+1 -> s+2", "s+2 -> s+3", "s+3 -> s+4")):
                v = sorted(x[i] for x in after)
                print(f"  {name}: mean {1000*mean(v):.0f} ms, median {1000*median(v):.0f}, 90th {1000*v[int(.9*len(v))]:.0f}")
            print(f"  batches in block s+1: mean {mean(x[4] for x in after):.0f}; block s existed in {100*mean(x[5] for x in after):.0f}%; "
                  f"nodes timing out in s+1: mean {mean(x[6] for x in after):.2f}, in s+2: {mean(x[7] for x in after):.2f}")
            for with_block in (True, False):
                v = [x[1] for x in after if x[5] == with_block]
                if v:
                    print(f"  s+1 -> s+2 when block s {'existed' if with_block else 'did not exist'}: mean {1000*mean(v):.0f} ms ({len(v)})")
            print("  round length by the number of batches in the block (rounds away from stalls):")
            for lo, hi in ((0, 30), (30, 60), (60, 100), (100, 200), (200, 10**6)):
                v = [d for k, d in sized if lo <= k < hi]
                if v:
                    print(f"    {lo}-{hi}: {len(v)} rounds, mean {1000*mean(v):.0f} ms, median {1000*median(v):.0f}")
