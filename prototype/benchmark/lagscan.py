"""Who lags at which handover in one kept run, and what its ledger and its led views did: python3 lagscan.py DIR"""
import re, sys, glob, collections, statistics
d = sys.argv[1]
T = lambda s: int(s[0:2]) * 3600 + int(s[3:5]) * 60 + float(s[6:])
pat = re.compile(r"\[\d+-\d+-\d+T([\d:.]+)Z \w+\s+\S+\] (.*)")
enter = collections.defaultdict(dict)            # epoch -> node -> time
ledger = collections.defaultdict(list)           # node -> [(time, block)]
prop = collections.defaultdict(dict)             # node -> round -> time
tmo = collections.defaultdict(lambda: collections.defaultdict(list))   # node -> round -> [times]
names, acc0 = {}, []
for log in glob.glob(d + "/logs/node-*.log"):
    n = int(re.search(r"node-(\d+)", log).group(1))
    for line in open(log):
        if " -> " in line:
            continue
        m = pat.match(line)
        if not m:
            continue
        t, msg = T(m.group(1)), m.group(2)
        if msg.startswith("Ledger: B"):
            ledger[n].append((t, int(msg.split()[1][1:])))
        elif msg.startswith("Entered epoch"):
            k = re.match(r"Entered epoch (\d+) at round (\d+)", msg)
            enter[int(k.group(1))][n] = t
        elif msg.startswith("Proposed B"):
            prop[n][int(re.match(r"Proposed B(\d+)", msg).group(1))] = t
        elif msg.startswith("Timeout reached for round"):
            tmo[n][int(msg.split()[-1])].append(t)
        elif "successfully booted" in msg and msg.startswith("Node "):
            names[msg.split()[1]] = n
        elif n == 0 and msg.startswith("G2: "):
            acc0.append((t, msg))
t0 = min(min(v.values()) for v in enter.values())
f = lambda t: f"{t - t0:7.2f}"
lag = collections.defaultdict(dict)
for e, v in enter.items():
    first = min(v.values())
    for n, t in v.items():
        lag[n][e] = t - first
worst = sorted(((max(v.values()), n) for n, v in lag.items()), reverse=True)[:3]
print("largest lag of a node at any handover (s, node):", [(round(a, 2), n) for a, n in worst])
for a, n in worst[:2]:
    big = {e: round(x, 2) for e, x in sorted(lag[n].items()) if x > 1.0}
    print(f"\n== node {n}: lag at handovers above 1 s (epoch: s): {big}")
    L = ledger[n]
    stalls = [(L[i][0], L[i + 1][0], L[i][1], L[i + 1][1]) for i in range(len(L) - 1) if L[i + 1][0] - L[i][0] > 2.0]
    print("   ledger stalls over 2 s (from, to, s, after block, next block):", [(f(a).strip(), f(b).strip(), round(b - a, 2), x, y) for a, b, x, y in stalls])
    lo = min((a for a, b, x, y in stalls), default=t0) - 3
    hi = max((b for a, b, x, y in stalls), default=t0) + 6
    for r, t in sorted(prop[n].items()):
        if lo <= t <= hi:
            firsts = sorted(min(v[r]) for m2, v in tmo.items() if m2 != n and r in v)
            others = f"first timeout elsewhere {f(firsts[0]).strip()}, at the 21st node {f(firsts[20]).strip()}" if len(firsts) > 20 else f"timeouts elsewhere at {len(firsts)} nodes"
            print(f"   proposed B{r} at {f(t).strip()}; {others}")
    for e in sorted(enter):
        if n in enter[e] and lo <= enter[e][n] <= hi + 5:
            print(f"   entered epoch {e} at {f(enter[e][n]).strip()}, first node at {f(min(enter[e].values())).strip()}, median {f(statistics.median(enter[e].values())).strip()}")
print("\naccusations and exclusions on the ledger of node 0:")
for t, msg in acc0:
    if "accusation" in msg or "excluded" in msg or "convicted" in msg:
        k = re.search(r"led by (\S+)", msg)
        who = f" (node {names.get(k.group(1))})" if k else ""
        print("  ", f(t).strip(), msg[:90] + who)
