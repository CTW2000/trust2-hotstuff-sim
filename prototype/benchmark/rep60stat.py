"""The repetitions of DESIGN.md 15.60 (pilot60.py on the trial branch, four arms per block), as fixed there before the
runs: what Trust 2.0 costs over the baseline under 10% late messages, with the two implementation changes (remembered
signature checks, a retry of a missing block after 1 s) in both builds and without them.

Paired by block (rmainstat.py: median of the relative differences, 90% bootstrap interval, exact signed-rank test,
Holm within a table; equivalent only if the interval lies within +-15%). The main analysis takes the blocks that were
not looked at when the plan was fixed (2 and later); the same tables with block 1, the pilot, follow.

Run from prototype/benchmark/:  python3 rep60stat.py [results-pilot60] > results-pilot60/rep60stat.md
Standard library only."""
import csv
import random
import sys
from statistics import median

import epochstat as e
import rmainstat as s

ARMS = ("baseline", "baseline-both", "holder", "holder-both")
LABEL = {"baseline": "baseline", "baseline-both": "baseline, both changes",
         "holder": "Trust 2.0", "holder-both": "Trust 2.0, both changes"}


def arm(r):
    cache = r.get("verified_cache") == "True"
    retry = r.get("sync_retry_delay") not in (None, "", "10000")
    name = "baseline" if r["build"] == "baseline" else "holder"
    return name + ("-both" if cache and retry else "-cache" if cache else "-retry" if retry else "")


def paired(title, unit, rows, rnd):
    """`rows`: (label, the differences by block). Median, 90% interval, signed rank, Holm within the table."""
    rows = [(label, d) for label, d in rows if len(d) >= 2]
    if not rows:
        return
    tests = [s.signed_rank(d) for _, d in rows]
    adj = s.holm([p for _, p, _ in tests])
    print(f"\n### {title}\n")
    print(f"| difference | blocks | median ({unit}) | 90% interval | signed rank W (n) | p | p (Holm) |")
    print("|---|---|---|---|---|---|---|")
    for (label, d), (w, p, n), q in zip(rows, tests, adj):
        med, lo, hi = s.interval(d, rnd)
        print(f"| {label} | {len(d)} | {med:+.1f} | [{lo:+.1f}, {hi:+.1f}] | {w:g} ({n}) | {p:.3f} | {q:.3f} |")


def section(out, rows, blocks, rnd):
    rows = [r for r in rows if int(r["rep"]) in blocks]
    pick = {a: [r for r in rows if arm(r) == a] for a in ARMS}
    by = {a: {int(r["rep"]): r for r in pick[a]} for a in ARMS}
    full = sorted(b for b in blocks if all(b in by[a] for a in ARMS))
    print(f"Blocks with all four arms: {full}.")

    e.table(out, "The arms", [(LABEL[a], pick[a]) for a in ARMS])
    e.compare(out, "Trust 2.0 against the baseline",
              [("without the changes", pick["holder"], pick["baseline"]),
               ("with both changes", pick["holder-both"], pick["baseline-both"])], rnd)
    e.compare(out, "With both changes against without",
              [("the baseline", pick["baseline-both"], pick["baseline"]),
               ("Trust 2.0", pick["holder-both"], pick["holder"])], rnd)

    lat = lambda a, b: e.num(by[a][b], "e2e_latency_ms")
    stalls = lambda a, b: e.num(by[a][b], "stalls")
    cost = lambda t, base, b: 100 * (lat(t, b) - lat(base, b)) / lat(base, b)
    print("\n### By block: end-to-end latency (ms), stalls, and the cost of Trust 2.0 over the baseline\n")
    print("| block | baseline | baseline, both | Trust 2.0 | Trust 2.0, both | cost without | cost with both | "
          "stalls: baseline | baseline, both | Trust 2.0 | Trust 2.0, both |")
    print("|" + "---|" * 11)
    for b in full:
        print(f"| {b} | " + " | ".join(f"{lat(a, b):.0f}" for a in ARMS) +
              f" | {cost('holder', 'baseline', b):+.1f}% | {cost('holder-both', 'baseline-both', b):+.1f}% | " +
              " | ".join(f"{stalls(a, b):.0f}" for a in ARMS) + " |")

    paired("The cost of Trust 2.0 over the baseline, with both changes minus without", "percentage points",
           [("end-to-end latency", [cost("holder-both", "baseline-both", b) - cost("holder", "baseline", b) for b in full])], rnd)
    paired("The gap of Trust 2.0 over the baseline in milliseconds", "ms",
           [("without the changes", [lat("holder", b) - lat("baseline", b) for b in full]),
            ("with both changes", [lat("holder-both", b) - lat("baseline-both", b) for b in full]),
            ("with both minus without", [lat("holder-both", b) - lat("baseline-both", b) - lat("holder", b) + lat("baseline", b)
                                         for b in full])], rnd)
    paired("Stalls per run, Trust 2.0 minus the baseline", "stalls",
           [("without the changes", [stalls("holder", b) - stalls("baseline", b) for b in full]),
            ("with both changes", [stalls("holder-both", b) - stalls("baseline-both", b) for b in full])], rnd)

    print("\n### Counts over the runs of an arm\n")
    print("| arm | runs | honest leaders accused | runs with an accusation | honest members convicted | "
          "ledger conflicts | runs with 31 ledgers | client misses |")
    print("|" + "---|" * 8)
    for a in ARMS:
        rs = pick[a]
        if not rs:
            continue
        if a.startswith("holder"):
            acc = [e.num(r, "honest_accusations") for r in rs]
            cells = (f"{sum(acc):.0f} | {sum(1 for x in acc if x)} | {sum(e.num(r, 'honest_convictions') for r in rs):.0f} | "
                     f"{sum(e.num(r, 'ledger_conflicts') for r in rs):.0f} | {sum(1 for r in rs if r.get('ledger_nodes') == '31')}")
        else:
            cells = "- | - | - | - | -"
        print(f"| {LABEL[a]} | {len(rs)} | {cells} | {sum(e.num(r, 'client_misses') for r in rs):.0f} |")


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "results-pilot60"
    with open(f"{out}/pilot.csv") as fh:
        rows = [r for r in csv.DictReader(fh) if arm(r) in ARMS]
    blocks = sorted({int(r["rep"]) for r in rows})
    print(f"# Two implementation changes, repeated (DESIGN.md 15.60): {len(rows)} runs of the four arms, blocks {blocks}\n")
    print("Median [min, max] over the runs of an arm; differences are paired by block.")
    print("\n## The blocks after the pilot\n")
    section(out, rows, [b for b in blocks if b != 1], random.Random(60))
    if 1 in blocks and len(blocks) > 1:
        print("\n## All blocks, the pilot block included\n")
        section(out, rows, blocks, random.Random(60))
