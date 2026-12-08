"""Ablation of reputation in the voting power (prototype DESIGN.md §15.18; the mock review's A3): what lowering r
adds to excluding a convicted leader from leading. The cells of dirTtruSens with B_rep = 0 (convictions still exclude,
nothing is cut from the voting power) on the same seeds as its default cell (B_rep = 0.10), so the two compare run by
run: silent leaders, the pre-GST chaos with framing, framing at 30% late, and the framable-evidence budget runs.
Each run is done twice in this script, with the protocol and with B_rep = 0. Run from the repository root:
    SIM_SCHEME=h1p python -m sim2.experiments.dirTtruAblation [silent|chaos|frame|budget|all|report]
Out: results/dirTtru_ablation_<part><suffix>.csv and results/dirTtru_ablation<suffix>.md."""
import csv
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

from sim2 import ttru
from sim2.experiments import dirTtruSens as T
from sim2.experiments import dirTtruV12 as V

PARTS = ("silent", "chaos", "frame", "budget")


def jobs_of(part):
    """Each run of the default cell of dirTtruSens twice: as is, and with B_rep = 0."""
    base = [j for j in T.jobs_of(part) if (j[1], j[2]) == ("default", 0.0)]
    return base + [(part, "b_rep", 0.0, j[3]) for j in base]


def name(part):
    return os.path.join(V.OUT, f"dirTtru_ablation_{part}{ttru.suffix()}.csv")


def run(part):
    t0 = time.time()
    with Pool(V.PROCS) as pool:
        rows = pool.map(T.job, jobs_of(part), chunksize=1)
    with open(name(part), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=sorted({k for r in rows for k in r}))
        w.writeheader()
        w.writerows(rows)
    print(f"{part}: {len(rows)} runs, {time.time() - t0:.0f}s", flush=True)


def load(path, keep=lambda r: True):
    if not os.path.exists(path):
        return []
    rows = []
    for r in csv.DictReader(open(path)):
        for k, v in r.items():
            try:
                r[k] = float(v)
            except ValueError:
                pass
        if keep(r):
            rows.append(r)
    return rows


def report():
    L = ["# Ablation: reputation in the voting power\n",
         "Current rule (B_rep = 0.10) against exclusion from leadership only (B_rep = 0: conviction still removes leader eligibility, reputation does not drop); otherwise as dirTtruV12 (γ = 300, "
         "handover rules of the paper), n = 31, the same seeds compared run by run. “Colluder share / base share” is the voting share of the colluders divided by their base share; “final” takes the last three tables, "
         "“whole run” the mean over all tables (when participation rewards are paid by table share, this is the reward of the colluders relative to no weight reduction).\n",
         "| scenario | rule | runs | colluders convicted | colluder share / base share: final (whole run) | commit fraction | max honest weight reduction | max colluder share − 1/3 |",
         "|---|---|---|---|---|---|---|---|"]
    for part in PARTS:
        rows_all = load(name(part))
        base = [r for r in rows_all if r["param"] == "default"]
        abl = [r for r in rows_all if r["param"] == "b_rep"]
        for label, rows in (("current rule", base), ("leader exclusion only", abl)):
            if not rows:
                continue
            conv = np.mean([r["byz_convicted"] for r in rows]) if "byz_convicted" in rows[0] else float("nan")
            end = np.median([r["colluder_share_end"] / r["beta"] for r in rows])
            mean = np.median([r.get("colluder_share_mean", float("nan")) / r["beta"] for r in rows])
            commit = np.mean([r["commit"] for r in rows]) if "commit" in rows[0] else (
                np.mean([r["commit_post"] for r in rows]) if "commit_post" in rows[0] else float("nan"))
            cut = max(r["honest_cut_max"] for r in rows)
            over = max(r["colluder_share_max"] for r in rows) - 1 / 3
            L.append(f"| {part} | {label} | {len(rows)} | {conv:.3f} | {end:.3f} ({mean:.3f}) | {commit:.3f} | "
                     f"{cut:.3f} | {over:+.3f} |")
    with open(os.path.join(V.OUT, f"dirTtru_ablation{ttru.suffix()}.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which == "report":
        report()
    else:
        for part in (PARTS if which == "all" else (which,)):
            run(part)
        report()
