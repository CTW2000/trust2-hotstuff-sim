"""Stall rounds (>= f+1 = 11 of 31 nodes time out) by position in the epoch, A/B logs (DESIGN.md 15.81)."""
import re, sys, glob, tarfile, collections
T = re.compile(r"Timeout reached for round (\d+)")
d = sys.argv[1]; E = 25
for arm in ("ask", "noask", "baseline"):
    pos = collections.Counter(); runs = 0
    for p in sorted(glob.glob(f"{d}/{arm}-b*.tgz")):
        runs += 1; who = collections.defaultdict(set)
        with tarfile.open(p) as t:
            for m in t.getmembers():
                if not re.match(r"logs/node-\d+\.log$", m.name): continue
                for raw in t.extractfile(m):
                    g = T.search(raw.decode(errors="replace"))
                    if g: who[int(g.group(1))].add(m.name)
        for r, s in who.items():
            if len(s) >= 11: pos[r % E] += 1
    tot = sum(pos.values())
    near = sum(pos[k] for k in (23, 24, 0, 1, 2))
    print(arm, runs, "stalls", tot, "near(23..2)", near, "else", tot - near,
          "by pos", " ".join(f"{k}:{pos[k]}" for k in range(E)))
