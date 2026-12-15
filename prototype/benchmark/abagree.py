"""Ledger agreement and commit gaps for the A/B logs (DESIGN.md 15.81)."""
import re, sys, glob, tarfile, statistics as st
from datetime import datetime
C = re.compile(r"^\[(\S+Z) INFO\s+consensus::core\] Committed B(\d+)(?: -> (\S+))?\s*$")
def ts(s): return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
def one(p, E=25):
    rounds = {}; pay = {}; ev0 = {}
    with tarfile.open(p) as t:
        for m in t.getmembers():
            if not re.match(r"logs/node-\d+\.log$", m.name): continue
            node = m.name; seq = []; d = {}
            for raw in t.extractfile(m):
                g = C.match(raw.decode(errors="replace"))
                if not g: continue
                r = int(g.group(2))
                if g.group(3): d.setdefault(r, []).append(g.group(3))
                else:
                    seq.append(r)
                    if node == "logs/node-0.log": ev0.setdefault(g.group(1), []).append(r)
            rounds[node] = seq; pay[node] = d
    seqs = [s for s in rounds.values() if s]
    k = min(len(s) for s in seqs)
    prefix_ok = all(s[:k] == seqs[0][:k] for s in seqs)
    common = set.intersection(*(set(s) for s in seqs))
    pay_ok = all(len({tuple(sorted(pay[n].get(r, []))) for n in pay if rounds[n]}) == 1 for r in common)
    times = sorted((ts(a), b) for a, b in ev0.items())
    near = far = 0.0; bn = bf = 0
    for (t0, _), (t1, rs) in zip(times, times[1:]):
        g = t1 - t0
        if any(min(r % E, E - r % E) <= 2 for r in rs): near += g; bn += g > 1.0
        else: far += g; bf += g > 1.0
    return prefix_ok and pay_ok, len(seqs), k, near, far, bn, bf
d = sys.argv[1]
for arm in ("ask", "noask", "baseline"):
    rows = []
    for p in sorted(glob.glob(f"{d}/{arm}-b*.tgz")):
        r = one(p); rows.append(r)
        if not r[0]: print("DISAGREE", p)
    print(arm, len(rows), "agree", sum(r[0] for r in rows),
          "nodes", min(r[1] for r in rows), "min committed", min(r[2] for r in rows),
          "near s %.1f (>1s total %d)" % (st.median(r[3] for r in rows), sum(r[5] for r in rows)),
          "far s %.1f (>1s total %d)" % (st.median(r[4] for r in rows), sum(r[6] for r in rows)))
