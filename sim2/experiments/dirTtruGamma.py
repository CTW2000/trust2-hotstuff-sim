"""Threshold sweep of the G2 CUSUM (2026-11-04, after the prototype comparison of leader rules, prototype/DESIGN.md
§15.12): how much faster silent leaders are convicted at a lower threshold h = ln(gamma), and what it costs the
honest replicas. With q = 0.5 and rho_bar = 0.1 a run of bad facts convicts after 6, 5, 4, 3, 2 and 1 leads for the
gammas below (10^4 was the recommended protocol, 10^2 from 2026-11-05, 300 since 2026-11-22, ttru.GAMMA). The sweep
sets h itself. Everything else is dirTtruV12 under the adopted scheme:
  silent   colluding leaders send nothing (target 0.2 / 0.25, eps 0 / 0.1, doubling off);
  frame    colluders claim NR = 1 and withhold votes in honest views, late messages eps 0.1 / 0.2 / 0.3, base
           network only (the wide network gives the same results);
  chaos    GST at view 3000 of 5000 with the framing adversary (iid, outage, adv), doubling off.
Environment: SIM_PROCS (default 8), SIM_SEEDS (default 50; chaos uses half); set SIM_SCHEME=h1p. SIM_GAMMAS (a
comma-separated list) runs only those gammas and keeps the rows of the others that the result files already hold.
Run from the repository root:  python -m sim2.experiments.dirTtruGamma [silent|frame|chaos|all|report]
Out: results/dirTtru_gamma_<part><suffix>.csv and results/dirTtru_gamma<suffix>.md.
"""
import csv
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

from sim2 import ttru
from sim2.experiments import dirTtruV12 as V
from sim2.experiments.dirTtruReview import fmt, poisson_upper, wilson_upper

GAMMAS = (1e4, 1e3, 300.0, 1e2, 20.0, 4.0)
ONLY = tuple(float(g) for g in os.environ.get("SIM_GAMMAS", "").split(",") if g) or GAMMAS
UP = float(np.log(0.5 / 0.1))
_build = V.build


def leads(gamma):
    """Leads with a bad fact each that convict from a zero CUSUM."""
    return int(np.ceil(np.log(gamma) / UP))


def build_with(gamma):
    def build(*args, **kwargs):
        rule, vw = _build(*args, **kwargs)
        rule.h = float(np.log(gamma))
        return rule, vw
    return build


def job(args):
    part, gamma, rest = args
    V.build = build_with(gamma)          # the V12 jobs look up build at call time; one job per worker at a time
    row = {"silent": V.silent_job, "frame": V.frame_job, "chaos": V.chaos_job}[part](rest)
    row["gamma"] = gamma
    return row


def jobs_of(part):
    seeds, half = V.SEEDS, max(1, V.SEEDS // 2)
    if part == "silent":
        return [(part, g, (tg, e, False, s)) for g in ONLY for tg in (0.2, 0.25) for e in (0.0, 0.1) for s in range(seeds)]
    if part == "frame":
        return [(part, g, (tg, e, "base", s)) for g in ONLY for tg in (0.2, 0.25) for e in (0.1, 0.2, 0.3)
                for s in range(seeds)]
    return [(part, g, (nm, False, s)) for g in ONLY for nm in ("iid", "outage", "adv") for s in range(half)]


def name(part):
    return os.path.join(V.OUT, f"dirTtru_gamma_{part}{ttru.suffix()}.csv")


def run(part):
    t0 = time.time()
    with Pool(V.PROCS) as pool:
        rows = pool.map(job, jobs_of(part), chunksize=1)
    if ONLY != GAMMAS and os.path.exists(name(part)):      # a partial sweep: the other gammas keep their rows
        with open(name(part)) as fh:
            rows = [r for r in csv.DictReader(fh) if float(r["gamma"]) not in ONLY] + rows
    with open(name(part), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=sorted({k for r in rows for k in r}))
        w.writeheader()
        w.writerows(rows)
    print(f"{part}: {len(rows)} runs, {time.time() - t0:.0f}s", flush=True)


def load(part):
    if not os.path.exists(name(part)):
        return []
    rows = list(csv.DictReader(open(name(part))))
    for r in rows:
        for k, v in r.items():
            try:
                r[k] = float(v)
            except ValueError:
                pass
    return rows


def report():
    L = ["# G2 CUSUM threshold sweep\n",
         "h = ln γ; with q = 0.5 and ρ̄ = 0.1, conviction follows the number of consecutive leads with adverse facts given below; the recommended protocol uses γ = 300 (since 2026-11-22; before that 10², earlier "
         "10⁴). Otherwise as dirTtruV12 (formula A, "
         "handover rules of the paper), n = 31. Intervals are bootstrap 95% intervals over populations.\n"]
    sl = load("silent")
    if sl:
        L += ["## silent leaders\n",
              "| γ | consecutive adverse facts to convict | ε | colluders convicted | leads before conviction | colluder leader share, second half | commit fraction | honest convictions |",
              "|---|---|---|---|---|---|---|---|"]
        for g in GAMMAS:
            for e in (0.0, 0.1):
                grp = [r for r in sl if (r["gamma"], r["eps"]) == (g, e)]
                if grp:
                    L.append(f"| {g:g} | {leads(g)} | {e} | {fmt([r['byz_convicted'] for r in grp])} | "
                             f"{fmt([r['leads_to_conviction'] for r in grp], 1)} | {fmt([r['byz_lead_late'] for r in grp])} | "
                             f"{fmt([r['commit'] for r in grp])} | {int(sum(r['honest_conv'] for r in grp))} |")
    fr = load("frame")
    if fr:
        L += ["\n## framing plus lateness (base network)\n",
              "| γ | ε | honest convictions / thousand honest-led views (Poisson 95% upper bound) | populations with an honest conviction (upper bound) | max honest weight reduction | "
              "max colluder share / single-table bound (max excess) |", "|---|---|---|---|---|---|"]
        for g in GAMMAS:
            for e in (0.1, 0.2, 0.3):
                grp = [r for r in fr if (r["gamma"], r["eps"]) == (g, e)]
                if not grp:
                    continue
                k = sum(r["honest_conv"] > 0 for r in grp)
                tc, tv = sum(r["honest_conv"] for r in grp), sum(r["honest_led"] for r in grp)
                over = max(r["colluder_share_max"] - r["bound"] for r in grp)
                L.append(f"| {g:g} | {e} | {1000 * tc / tv:.3f} (≤ {1000 * poisson_upper(int(tc)) / tv:.3f}) | "
                         f"{k}/{len(grp)} ({wilson_upper(k, len(grp)):.3f}) | {fmt([r['honest_cut_max'] for r in grp])} | "
                         f"{V.m(grp, 'colluder_share_max')} / {V.m(grp, 'bound')} ({over:+.4f}) |")
    ch = load("chaos")
    if ch:
        L += ["\n## Disordered period before GST (GST = view 3000, 5000 views in all; colluders framing)\n",
              "| γ | network of the disordered period | honest convictions: before / after GST | max honest weight reduction | max colluder share / single-table bound (max excess) | commit fraction after GST+D |",
              "|---|---|---|---|---|---|"]
        for g in GAMMAS:
            for nm in ("iid", "outage", "adv"):
                grp = [r for r in ch if (r["gamma"], r["net"]) == (g, nm)]
                if grp:
                    over = max(r["colluder_share_max"] - r["bound"] for r in grp)
                    L.append(f"| {g:g} | {nm} | {int(sum(r['honest_conv_pre'] for r in grp))} / "
                             f"{int(sum(r['honest_conv_post'] for r in grp))} | {fmt([r['honest_cut_max'] for r in grp])} | "
                             f"{V.m(grp, 'colluder_share_max')} / {V.m(grp, 'bound')} ({over:+.4f}) | "
                             f"{fmt([r['commit_post'] for r in grp])} |")
    with open(os.path.join(V.OUT, f"dirTtru_gamma{ttru.suffix()}.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which == "report":
        report()
    else:
        for part in (("silent", "frame", "chaos") if which == "all" else (which,)):
            run(part)
        report()
