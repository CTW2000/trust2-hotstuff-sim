"""The runs of the pilot of DESIGN.md 15.60 (pilot60.py, on the trial branch), one line per run, from its CSV.

Run from prototype/benchmark/:  python3 pilot60stat.py [results-pilot60]
Standard library only."""
import csv
import sys


def arm(r):
    name = "baseline" if r["build"] == "baseline" else "Trust 2.0"
    changes = [c for c, on in (("remembered checks", r.get("verified_cache") == "True"),
                               ("retry after 1 s", r.get("sync_retry_delay") not in (None, "", "10000"))) if on]
    return name + (", " + " and ".join(changes) if changes else "")


def num(r, key):
    try:
        return float(r.get(key) or 0)
    except ValueError:
        return 0.0


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "results-pilot60"
    with open(f"{out}/pilot.csv") as fh:
        rows = list(csv.DictReader(fh))
    print(f"# The pilot of two implementation changes (DESIGN.md 15.60): {len(rows)} runs\n")
    print("| block | arm | rounds/s | timed-out rounds per 1000 | stalls | end-to-end ms | consensus ms | tx/s end to end | "
          "client misses | honest leaders accused | honest members convicted | ledgers (nodes, conflicts) |")
    print("|" + "---|" * 12)
    for r in sorted(rows, key=lambda r: (int(r["rep"]), r["build"], r.get("verified_cache", ""), r.get("sync_retry_delay", ""))):
        top = num(r, "top_round")
        trust2 = r["build"] == "trust2"
        print(f"| {r['rep']} | {arm(r)} | {r['rounds_per_s']} | {1000 * num(r, 'timeout_rounds') / top:.1f} | "
              f"{r.get('stalls', '')} | {r['e2e_latency_ms']} | {r['consensus_latency_ms']} | {r['e2e_tps']} | "
              f"{r['client_misses']} | {r.get('honest_accusations', '') if trust2 else '-'} | "
              f"{r.get('honest_convictions', '') if trust2 else '-'} | "
              f"{(r.get('ledger_nodes', '') + ', ' + r.get('ledger_conflicts', '')) if trust2 else '-'} |")
