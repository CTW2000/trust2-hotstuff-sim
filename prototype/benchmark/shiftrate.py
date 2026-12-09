# -*- coding: utf-8 -*-
"""Expected false convictions of honest entities from handover shifts after GST (independence model).

Paper: proof of Proposition 10, part (d) ("1.3 convictions ... per year at n=31 and 0.11 at n=100"); DESIGN 15.75.

Shift (DESIGN 15.62): the new-table leader C after the first block B of an epoch withholds QC(B) while
Byzantine old-table leaders stay silent; after C releases QC(B) their views count against new-table leaders.
Each epoch: one handover. A shift needs C (new-table leader at v_B+1) and O1 Byzantine (p each); then a run of
r further Byzantine old-table leaders, P(r=j)=p^j(1-p); r facts land on the new-table leaders N_2..N_{r+1},
each equal to X with probability w. The adversary always shifts the whole run. X then leads Binomial(L-1-r, w)
views successfully. CUSUM in millionths as in consensus/src/reputation.rs; conviction resets to 0 (exclusion
ignored, which overstates the rate). Choosing among candidate tables is not modelled.
Usage: python3 shiftrate.py (pure Python, no packages).
"""
import math, sys
UP, DOWN, TH = 1_609_438, -587_787, 5_703_782

def binom(n, k, q):
    return math.comb(n, k) * q**k * (1-q)**(n-k)

def rate(p, w, L=25, jmax=12, epochs=150):
    trans = []  # (prob, facts, successes)
    p0 = 1 - p*p
    for s in range(0, L):
        trans.append((p0 * binom(L-1, s, w), 0, s))
    for j in range(0, jmax+1):
        pj = p*p * p**j * (1-p)
        for f in range(0, j+1):
            pf = binom(j, f, w)
            for s in range(0, L-1-j+1):
                trans.append((pj*pf*binom(L-1-j, s, w), f, s))
    dist = {0: 1.0}
    conv_rate = 0.0
    for t in range(epochs):
        nd, conv = {}, 0.0
        for S, m in dist.items():
            for pr, f, s in trans:
                mass = m*pr
                if mass < 1e-24:
                    continue
                x = S; hit = False
                for _ in range(f):
                    x += UP
                    if x >= TH:
                        hit = True; break
                if hit:
                    conv += mass; x = 0
                else:
                    x = max(0, x + s*DOWN)
                nd[x] = nd.get(x, 0.0) + mass
        dist = {k: v for k, v in nd.items() if v > 1e-40}
        conv_rate = conv
    return conv_rate

for n, views_per_s in ((31, 9.0), (100, 9.2)):
    w = 1.0/n
    for p in (0.2, 0.3, 1/3):
        r = rate(p, w)
        honest = n*(1-p)
        per_epoch = r*honest
        epochs_per_year = views_per_s*86400*365/25
        print(f"n={n} p={p:.3f}: per honest entity per epoch {r:.3e}; all honest per year {per_epoch*epochs_per_year:.3e}")
