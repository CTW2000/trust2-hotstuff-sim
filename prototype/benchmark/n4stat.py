"""The runs of the pilot of DESIGN.md 15.63 (n4pilot.py): per block and network the three arms, and Trust 2.0 against
each baseline arm.

Run from prototype/benchmark/:  python3 n4stat.py [results-n4] > results-n4/n4stat.md
Standard library only."""
import csv
import sys
from statistics import median


def arm(r):
    if r["build"] == "trust2":
        return "trust2"
    return "baseline-drawn" if r.get("drawn_leaders") == "True" else "baseline"


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "results-n4"
    with open(f"{out}/n4.csv") as fh:
        rows = list(csv.DictReader(fh))
    print(f"# The normal case with the baseline drawing its leaders by hash (DESIGN.md 15.63): {len(rows)} runs\n")
    cells = {}
    for r in rows:
        cells[(r["nodes"], r["net"], int(r["rep"]), arm(r))] = r
    for nodes in sorted({k[0] for k in cells}, key=int):
        for net in ("base", "wide"):
            blocks = sorted({k[2] for k in cells if k[0] == nodes and k[1] == net})
            if not blocks:
                continue
            print(f"## n = {nodes}, {net} network\n")
            print("| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | "
                  "against the baseline, drawn | timeouts (three arms) |")
            print("|" + "---|" * 7)
            diffs = {"baseline": [], "baseline-drawn": []}
            for b in blocks:
                got = {a: cells.get((nodes, net, b, a)) for a in ("baseline", "baseline-drawn", "trust2")}
                if not all(got.values()):
                    continue
                lat = {a: float(r["e2e_latency_ms"]) for a, r in got.items()}
                show = lambda a: f"{lat[a]:.0f} ({got[a]['rounds_per_s']})"
                rel = {a: 100 * (lat["trust2"] - lat[a]) / lat[a] for a in diffs}
                for a in diffs:
                    diffs[a].append(rel[a])
                print(f"| {b} | {show('baseline')} | {show('baseline-drawn')} | {show('trust2')} | {rel['baseline']:+.1f}% | "
                      f"{rel['baseline-drawn']:+.1f}% | {', '.join(got[a]['timeouts'] for a in got)} |")
            for a, d in diffs.items():
                if d:
                    print(f"\nTrust 2.0 against {a}: median {median(d):+.1f}%, from {min(d):+.1f}% to {max(d):+.1f}% "
                          f"({len(d)} blocks)")
            print()
