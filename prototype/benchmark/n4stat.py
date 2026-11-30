"""The runs of DESIGN.md 15.63 (n4pilot.py): per block the three arms, and Trust 2.0 against each baseline arm; for
the normal case by network (n4.csv), for the throughput-latency rates by rate (n4xt.csv), for the database workloads
by workload (n4wl.csv).

Run from prototype/benchmark/:  python3 n4stat.py [results-n4] > results-n4/n4stat.md
Standard library only."""
import csv
import os
import sys
from statistics import median

ARMS = ("baseline", "baseline-drawn", "trust2")


def arm(r):
    if r["build"] == "trust2":
        return "trust2"
    return "baseline-drawn" if r.get("drawn_leaders") == "True" else "baseline"


def section(rows, key, title, extra=None):
    cells = {(r[key], int(r["rep"]), arm(r)): r for r in rows}
    for value in sorted({k[0] for k in cells}, key=lambda v: (len(v), v)):
        blocks = sorted({k[1] for k in cells if k[0] == value})
        print(f"## {title} {value}\n")
        print("| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | "
              "against the baseline, drawn | timeouts (three arms) |" + (f" {extra[0]} |" if extra else ""))
        print("|" + "---|" * (8 if extra else 7))
        diffs = {"baseline": [], "baseline-drawn": []}
        for b in blocks:
            got = {a: cells.get((value, b, a)) for a in ARMS}
            if not all(got.values()):
                continue
            lat = {a: float(r["e2e_latency_ms"]) for a, r in got.items()}
            if not all(lat.values()):
                continue
            show = lambda a: f"{lat[a]:.0f} ({got[a]['rounds_per_s']})"
            rel = {a: 100 * (lat["trust2"] - lat[a]) / lat[a] for a in diffs}
            for a in diffs:
                diffs[a].append(rel[a])
            more = f" {', '.join(str(got[a].get(extra[1], '')) for a in ARMS)} |" if extra else ""
            print(f"| {b} | {show('baseline')} | {show('baseline-drawn')} | {show('trust2')} | {rel['baseline']:+.1f}% | "
                  f"{rel['baseline-drawn']:+.1f}% | {', '.join(got[a]['timeouts'] for a in ARMS)} |{more}")
        for a, d in diffs.items():
            if d:
                print(f"\nTrust 2.0 against {a}: median {median(d):+.1f}%, from {min(d):+.1f}% to {max(d):+.1f}% "
                      f"({len(d)} blocks)")
        print()


def load(out, name):
    path = f"{out}/{name}.csv"
    if not os.path.exists(path):
        return []
    with open(path) as fh:
        return list(csv.DictReader(fh))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "results-n4"
    normal, xt, wl = load(out, "n4"), load(out, "n4xt"), load(out, "n4wl")
    print(f"# n = 4 with the baseline drawing its leaders by hash (DESIGN.md 15.63): {len(normal) + len(xt) + len(wl)} runs\n")
    print("Blocks 1-9: key sets with the slow order of the rotation; blocks 10-12: with the fast one.\n")
    if normal:
        section(normal, "net", "The normal case, network")
    if xt:
        section(xt, "rate", "Throughput-latency, base network, tx/s")
    if wl:
        section(wl, "workload", "Database workload, base network,", extra=("blocks with unequal states (three arms)", "exec_state_mismatches"))
