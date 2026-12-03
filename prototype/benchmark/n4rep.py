"""The control with drawn leaders at n = 10 and 31 (DESIGN.md 15.66, repeated in 15.69): 12 key sets per size and
network, three arms per key set (the rotating baseline, the baseline drawing its leaders by hash, Trust 2.0).

Paired by key set (rmainstat.py: median of the relative differences of the end-to-end latency, 90% bootstrap
interval, exact signed-rank test, Holm within the table; equivalent only if the interval lies within +-15%):
Trust 2.0 against the baseline with drawn leaders, Trust 2.0 against the rotating baseline, and the rotating
baseline against the one with drawn leaders. Also the timeouts of every arm.

Run from prototype/benchmark/:  python3 n4rep.py [results-n4] > results-n4/n4repstat.md
Standard library only."""
import csv
import random
import sys
from statistics import median

import rmainstat as s

SIZES = ("10", "31")
NETS = ("base", "wide")


def arm(r):
    if r["build"] == "trust2":
        return "trust2"
    return "baseline-drawn" if r.get("drawn_leaders") == "True" else "baseline"


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "results-n4"
    with open(f"{out}/n4.csv") as fh:
        rows = [r for r in csv.DictReader(fh) if r["nodes"] in SIZES]
    rnd = random.Random(66)
    print(f"# The control with drawn leaders at n = 10 and 31 (DESIGN.md 15.66 and 15.69): {len(rows)} runs\n")
    lines, ps = [], []
    for n in SIZES:
        for net in NETS:
            cell = {(int(r["rep"]), arm(r)): r for r in rows if r["nodes"] == n and r["net"] == net}
            sets = sorted({k[0] for k in cell})
            full = [b for b in sets if all((b, a) in cell for a in ("baseline", "baseline-drawn", "trust2"))]
            lat = {a: [float(cell[(b, a)]["e2e_latency_ms"]) for b in full]
                   for a in ("baseline", "baseline-drawn", "trust2")}
            timeouts = {a: sum(int(float(cell[(b, a)]["timeouts"])) for b in full) for a in lat}
            print(f"n = {n}, {net}: {len(full)} key sets {full}; end-to-end latency, median [min, max] ms: "
                  + "; ".join(f"{a} {median(v):.0f} [{min(v):.0f}, {max(v):.0f}]" for a, v in lat.items())
                  + "; timeouts in all runs: " + ", ".join(f"{a} {t}" for a, t in timeouts.items()) + "\n")
            for label, x, y in (("Trust 2.0 against the baseline, drawn", "trust2", "baseline-drawn"),
                                ("Trust 2.0 against the rotating baseline", "trust2", "baseline"),
                                ("rotating baseline against the baseline, drawn", "baseline", "baseline-drawn")):
                d = [(a - b) / b for a, b in zip(lat[x], lat[y])]
                med, lo, hi = s.interval(d, rnd)
                w, p, k = s.signed_rank(d)
                ps.append(p)
                lines.append((n, net, label, len(d), med, min(d), max(d), lo, hi, w, k, p,
                              sum(1 for v in d if v > 0)))
    adj = s.holm(ps)
    print("| n | network | comparison | key sets | median relative difference | range | 90% interval | "
          "signed rank W (n) | p | p (Holm) | within +-15% | positive |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for (n, net, label, k, med, dmin, dmax, lo, hi, w, kk, p, pos), q in zip(lines, adj):
        inside = "yes" if -s.BOUND <= lo and hi <= s.BOUND else "no"
        print(f"| {n} | {net} | {label} | {k} | {100 * med:+.1f}% | {100 * dmin:+.1f}% to {100 * dmax:+.1f}% | "
              f"[{100 * lo:+.1f}%, {100 * hi:+.1f}%] | {w:g} ({kk}) | {p:.3f} | {q:.3f} | {inside} | {pos} of {k} |")


if __name__ == "__main__":
    main()
