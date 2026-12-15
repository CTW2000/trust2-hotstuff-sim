"""Statistics of DESIGN.md 15.81 (abtest.py): per arm median [min, max] over the blocks; paired by block (rmainstat.py:
median of the relative differences, 90% bootstrap interval, exact signed-rank test, Holm within the table) ask against
noask, ask against the baseline and noask against the baseline.
Run from prototype/benchmark/:  python3 abstat.py [results-ab] > results-ab/abstat.md"""
import csv
import random
import sys

import rmainstat as s

NAN = float("nan")


def num(r, key):
    try:
        return float(r.get(key) or 0)
    except ValueError:
        return 0.0


def metrics(r):
    top = num(r, "top_round")
    return dict(e2e=num(r, "e2e_latency_ms") or NAN, rps=num(r, "rounds_per_s"),
                m1=1000 * num(r, "timeout_rounds") / top if top else NAN, stalls=num(r, "stalls"),
                near=num(r, "stalls_near"), lag=num(r, "lag_max_ms"))


def main(out):
    with open(f"{out}/ab.csv") as fh:
        rows = list(csv.DictReader(fh))
    by = {}
    for r in rows:
        by.setdefault(r["arm"], {})[r["rep"]] = metrics(r)
    print(f"# DESIGN.md 15.81: ask-once against the request before it (10% late messages, epochs of 25 rounds; "
          f"{len(rows)} runs)\n")
    print("| arm | runs | rounds/s | timed-out rounds per 1000 | end-to-end ms | stalls | stalls next to a handover | "
          "lag max ms |")
    print("|---|---|---|---|---|---|---|---|")
    for arm in ("ask", "noask", "baseline"):
        ms = list(by.get(arm, {}).values())
        if ms:
            print(f"| {arm} | {len(ms)} | {s.mr([m['rps'] for m in ms])} | {s.mr([m['m1'] for m in ms])} | "
                  f"{s.mr([m['e2e'] for m in ms], 0)} | {s.mr([m['stalls'] for m in ms], 0)} | "
                  f"{s.mr([m['near'] for m in ms], 0)} | {s.mr([m['lag'] for m in ms], 0)} |")
    rnd = random.Random(81)
    lines, ps = [], []
    for a, b in (("ask", "noask"), ("ask", "baseline"), ("noask", "baseline")):
        ma, mb = by.get(a, {}), by.get(b, {})
        blocks = sorted(set(ma) & set(mb), key=int)
        for key, name in (("e2e", "end-to-end latency"), ("rps", "rounds/s"), ("m1", "timed-out rounds per 1000")):
            d = [(ma[k][key] - mb[k][key]) / mb[k][key] for k in blocks
                 if mb[k][key] and mb[k][key] == mb[k][key] and ma[k][key] == ma[k][key]]
            if len(d) < 2:
                continue
            med, lo, hi = s.interval(d, rnd)
            w, p, n = s.signed_rank(d)
            ps.append(p)
            lines.append((f"{a} against {b}", name, len(d), med, lo, hi, w, n, p))
    if not lines:
        return
    print("\n| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | "
          "p (Holm) |")
    print("|---|---|---|---|---|---|---|---|")
    for (label, name, k, med, lo, hi, w, n, p), q in zip(lines, s.holm(ps)):
        print(f"| {label} | {name} | {k} | {100 * med:+.1f}% | [{100 * lo:+.1f}%, {100 * hi:+.1f}%] | {w:g} ({n}) | "
              f"{p:.3f} | {q:.3f} |")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "results-ab")
