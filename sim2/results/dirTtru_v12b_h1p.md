# Supplementary simulations of the new scheme (v0.12): long horizons, parameter sensitivity, n=100

Recommended protocol and graded penalties as in `dirTtru_v12.md` (AT exclusion-period doubling off; CapNorm recomputed only on eviction for a fork; queued entities keep proposing until their suspension starts). Colluders are the nodes with the least stake per unit of base weight, base share 0.2; in the injection scenarios colluders also frame. Intervals are bootstrap 95% intervals over populations. Default parameters: L_max 0.10, suspension 4 / 32 epochs, on-chain window 32, look-back period 64, governance delay 2 epochs.

## Long horizon (n=31, 10000 views = 100 epochs, default parameters; old rule: non-malicious repeat offenders are also evicted)

**Liveness-class G1 (greedy NR liars)**

| fraction of epochs with colluders suspended | suspensions per colluder | highest grade | honest nodes penalized | colluder share: base → second-half mean (max) | max simultaneously suspended share | longest queue (epochs) | colluder leader share, second half | commit fraction | max colluder share / excess 1 / excess 2 / distance to 1/3 |
|---|---|---|---|---|---|---|---|---|---|
| 0.305 [0.285, 0.325] | 1.2 | L3 | 0 | 0.233 → 0.175 (0.296) | 0.097 | 384 | 0.176 | 1.000 [1.000, 1.000] | 0.296 / -0.023 / -0.051 / +0.037 |

**Injected safety-class G1**

| scenario | grade sequence of the target entity (example) | target entity evicted | evicted (honest) | max simultaneously suspended share | longest queue / still queued at the end | all in effect / all restored (epochs after the event, max) | honest share suspended or evicted: mean / max | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|---|---|
| isolated faults (10% per epoch) | — | — | 0.7 (14) | 0.100 | 248 / 5 | — / — | 0.031 / 0.244 | 0.304 / +0.046 / +0.016 / +0.029 | 0.898 [0.880, 0.915] |
| one honest entity, epochs 3, 75 (gap longer than the look-back period) | L2,L2 | 0.00 | 0.0 (0) | 0.100 | 0 / 0 | 302 / 318 | 0.003 / 0.100 | 0.299 / +0.000 / -0.028 / +0.035 | 0.900 [0.878, 0.921] |
| one honest entity, epochs 3, 40, 90 | L2,L3,L3 | 0.00 | 0.0 (0) | 0.100 | 0 / 0 | 362 / 290 | 0.014 / 0.100 | 0.299 / +0.000 / -0.028 / +0.035 | 0.894 [0.872, 0.914] |
| client defect (≥40% of the weight, epoch 10) | L4 | 0.00 | 0.0 (0) | 0.100 | 64 / 0 | 74 / 90 | 0.017 / 0.100 | 0.329 / +0.000 / -0.028 / +0.004 | 0.893 [0.870, 0.913] |
| colluding decoy reoffends every 6 epochs (malicious) | L2,L3,L4 | 1.00 | 2.6 (0) | 0.096 | 28 / 0 | 38 / 42 | 0.000 / 0.000 | 0.296 / -0.023 / -0.051 / +0.037 | 0.987 [0.984, 0.990] |

In the isolated-fault scenario, of the 178 first faults of honest entities, the number counted as correlated by coincidence (graded L3 or above) was 124; across 24 populations, 14 honest entities in total were evicted for repeat offenses.

Excess 1 and excess 2 are the largest excesses compared run by run: bound 1 = β0/(1−B_rep), bound 2 = β0/(1−B_rep−L_max); distance to 1/3 is the smallest gap between the colluder share and 1/3. "Honest share suspended or evicted" includes honest entities evicted for repeat offenses.

## Non-malicious repeat offenders lowered to L3 (rule adopted on 2026-10-28, n=31, 10000 views)

An entity that reaches L4 by repeat offenses alone, with neither evidence of malice nor a fork, is lowered to L3 by governance by default and enters the suspension queue; forks and confirmed malice are still evicted. Compared with the old rule (eviction on repeat offense) on the same populations.

| scenario | rule | populations | evicted (honest) | max simultaneously suspended share | longest queue / still queued at the end | honest share suspended or evicted: mean / max | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|---|
| iso | old rule (eviction on repeat offense) | 24 | 0.67 (14) | 0.100 | 248 / 5 | 0.031 / 0.244 | 0.304 / +0.046 / +0.016 / +0.029 | 0.898 [0.880, 0.915] |
| iso | current rule (non-malicious repeat offenses lowered to L3) | 24 | 0.00 (0) | 0.100 | 248 / 6 | 0.025 / 0.100 | 0.329 / +0.000 / -0.029 / +0.004 | 0.899 [0.880, 0.917] |
| flaky | current rule (non-malicious repeat offenses lowered to L3) | 16 | 0.00 (0) | 0.100 | 0 / 0 | 0.012 / 0.100 | 0.299 / +0.000 / -0.028 / +0.035 | 0.883 [0.857, 0.909] |
| repeat | current rule (non-malicious repeat offenses lowered to L3) | 16 | 0.00 (0) | 0.100 | 0 / 0 | 0.011 / 0.100 | 0.299 / +0.000 / -0.028 / +0.035 | 0.884 [0.859, 0.909] |

## n=100 (20 licensed, 50 uncertified, 30 small nodes; cap = 0.05, u_max = 0.25)

Stake distribution: Pareto tail α = 1.16 (as for n=31) and a heavier tail α = 0.8.


### α = 1.16

**Framing (colluders misreport NR and withhold votes, plus independent lateness; 2000 views)**

| colluder share | ε | honest views accused by AT | honest convictions / thousand honest-led views (95% upper bound) | populations with an honest conviction | max honest weight reduction | max colluder share / single-table bound (max excess) | commit fraction |
|---|---|---|---|---|---|---|---|
| 0.21 | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.197) | 0/12 (0.243) | 0.000 [0.000, 0.000] | 0.215 / 0.239 (-0.0225) | 0.842 [0.816, 0.864] |
| 0.21 | 0.3 | 0.002 [0.001, 0.003] | 0.000 (≤ 0.197) | 0/12 (0.243) | 0.000 [0.000, 0.000] | 0.215 / 0.239 (-0.0225) | 0.176 [0.167, 0.188] |
| 0.28 | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.213) | 0/12 (0.243) | 0.000 [0.000, 0.000] | 0.275 / 0.306 (-0.0278) | 0.586 [0.546, 0.629] |
| 0.28 | 0.3 | 0.008 [0.006, 0.010] | 0.000 (≤ 0.213) | 0/12 (0.243) | 0.000 [0.000, 0.000] | 0.275 / 0.306 (-0.0278) | 0.176 [0.170, 0.182] |

**Silent leaders (3000 views)**

| colluder share | colluders convicted | leads before conviction | colluder leader share, second half | commit fraction | honest convictions | colluder share: base → final |
|---|---|---|---|---|---|---|
| 0.21 | 1.000 [1.000, 1.000] | 4.0 [4.0, 4.0] | 0.041 [0.038, 0.044] | 0.958 [0.956, 0.961] | 0 | 0.215 → 0.163 |
| 0.28 | 1.000 [1.000, 1.000] | 4.0 [4.0, 4.0] | 0.050 [0.048, 0.052] | 0.948 [0.945, 0.950] | 0 | 0.275 → 0.212 |

**Budget bound (P1 collector framing, ρ̄=0.01, R3 off)**

| evidence | max colluder share / single-table bound (max excess) | max honest weight reduction | max colluder weight reduction |
|---|---|---|---|
| failed proposer (frameable) | 0.2389 / 0.2389 (+0.00000) | 0.1000 [0.1000, 0.1000] | 0.0000 [0.0000, 0.0000] |
| AT (framing-resistant) | 0.2150 / 0.2389 (-0.02251) | 0.0000 [0.0000, 0.0000] | 0.0000 [0.0000, 0.0000] |

**Liveness-class G1 (greedy NR liars, 3000 views)**

| rule | colluders proven / colluders | honest nodes proven | colluder share: base → second half (max) | fraction of epochs with colluders suspended | highest grade | max simultaneously suspended share | colluder leader share, second half | commit fraction |
|---|---|---|---|---|---|---|---|---|
| old rule | 6.6 / 6.6 | 0 | 0.215 → 0.000 (0.240) | — | — | — | 0.000 | 1.000 [1.000, 1.000] |
| graded | 6.6 / 6.6 | 0 | 0.215 → 0.141 (0.240) | 0.388 | L3 | 0.100 | 0.139 | 1.000 [1.000, 1.000] |

**Injected safety-class G1 (4000 views)**

| scenario | injected share | max simultaneously suspended share | longest queue (epochs) | evicted (honest) | CapNorm infeasible / entity cap after relaxing | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|
| isolated faults (10% per epoch) | 0.011 | 0.052 | 0 | 0.0 (0) | 0/12 / 0.050 | 0.241 / -0.011 / -0.040 / +0.092 | 0.974 [0.965, 0.981] |
| three faults by one entity | 0.017 | 0.050 | 0 | 0.0 (0) | 0/12 / 0.050 | 0.250 / -0.012 / -0.041 / +0.083 | 0.970 [0.959, 0.978] |
| decoy suspensions | 0.142 | 0.098 | 120 | 0.0 (0) | 0/12 / 0.050 | 0.240 / -0.023 / -0.051 / +0.093 | 0.996 [0.994, 0.997] |
| client defect (≥40% of the weight) | 0.437 | 0.100 | 64 | 0.0 (0) | 0/12 / 0.050 | 0.266 / +0.000 / -0.028 / +0.067 | 0.957 [0.946, 0.966] |
| fork (culprits > 1/3) | 0.000 | 0.000 | 0 | 11.5 (culprits) | 12/12 / 0.050 | 0.240 / -0.023 / -0.051 / +0.093 | 0.992 [0.989, 0.994] |

### α = 0.8

**Framing (colluders misreport NR and withhold votes, plus independent lateness; 2000 views)**

| colluder share | ε | honest views accused by AT | honest convictions / thousand honest-led views (95% upper bound) | populations with an honest conviction | max honest weight reduction | max colluder share / single-table bound (max excess) | commit fraction |
|---|---|---|---|---|---|---|---|
| 0.22 | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.197) | 0/12 (0.243) | 0.000 [0.000, 0.000] | 0.218 / 0.242 (-0.0223) | 0.836 [0.803, 0.865] |
| 0.22 | 0.3 | 0.004 [0.002, 0.005] | 0.000 (≤ 0.197) | 0/12 (0.243) | 0.000 [0.000, 0.000] | 0.218 / 0.242 (-0.0223) | 0.180 [0.175, 0.186] |
| 0.27 | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.212) | 0/12 (0.243) | 0.000 [0.000, 0.000] | 0.274 / 0.304 (-0.0281) | 0.609 [0.562, 0.659] |
| 0.27 | 0.3 | 0.011 [0.007, 0.015] | 0.000 (≤ 0.212) | 0/12 (0.243) | 0.000 [0.000, 0.000] | 0.274 / 0.304 (-0.0281) | 0.177 [0.170, 0.183] |

**Silent leaders (3000 views)**

| colluder share | colluders convicted | leads before conviction | colluder leader share, second half | commit fraction | honest convictions | colluder share: base → final |
|---|---|---|---|---|---|---|
| 0.22 | 1.000 [1.000, 1.000] | 4.0 [4.0, 4.0] | 0.044 [0.041, 0.048] | 0.954 [0.950, 0.958] | 0 | 0.218 → 0.166 |
| 0.27 | 1.000 [1.000, 1.000] | 4.0 [4.0, 4.0] | 0.056 [0.052, 0.060] | 0.943 [0.938, 0.948] | 0 | 0.274 → 0.212 |

**Budget bound (P1 collector framing, ρ̄=0.01, R3 off)**

| evidence | max colluder share / single-table bound (max excess) | max honest weight reduction | max colluder weight reduction |
|---|---|---|---|
| failed proposer (frameable) | 0.2418 / 0.2418 (+0.00000) | 0.1000 [0.1000, 0.1000] | 0.0000 [0.0000, 0.0000] |
| AT (framing-resistant) | 0.2176 / 0.2418 (-0.02232) | 0.0000 [0.0000, 0.0000] | 0.0000 [0.0000, 0.0000] |

**Liveness-class G1 (greedy NR liars, 3000 views)**

| rule | colluders proven / colluders | honest nodes proven | colluder share: base → second half (max) | fraction of epochs with colluders suspended | highest grade | max simultaneously suspended share | colluder leader share, second half | commit fraction |
|---|---|---|---|---|---|---|---|---|
| old rule | 7.3 / 7.3 | 0 | 0.218 → 0.000 (0.250) | — | — | — | 0.000 | 1.000 [1.000, 1.000] |
| graded | 7.3 / 7.3 | 0 | 0.218 → 0.148 (0.250) | 0.365 | L3 | 0.100 | 0.148 | 1.000 [1.000, 1.000] |

**Injected safety-class G1 (4000 views)**

| scenario | injected share | max simultaneously suspended share | longest queue (epochs) | evicted (honest) | CapNorm infeasible / entity cap after relaxing | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|
| isolated faults (10% per epoch) | 0.010 | 0.050 | 0 | 0.0 (0) | 0/12 / 0.050 | 0.256 / -0.014 / -0.048 / +0.077 | 0.965 [0.948, 0.978] |
| three faults by one entity | 0.016 | 0.050 | 0 | 0.0 (0) | 0/12 / 0.050 | 0.250 / -0.012 / -0.040 / +0.083 | 0.962 [0.946, 0.975] |
| decoy suspensions | 0.140 | 0.100 | 120 | 0.0 (0) | 0/12 / 0.050 | 0.250 / -0.022 / -0.050 / +0.083 | 0.994 [0.992, 0.996] |
| client defect (≥40% of the weight) | 0.448 | 0.100 | 64 | 0.0 (0) | 0/12 / 0.050 | 0.278 / +0.000 / -0.028 / +0.056 | 0.945 [0.922, 0.961] |
| fork (culprits > 1/3) | 0.000 | 0.000 | 0 | 12.3 (culprits) | 12/12 / 0.050 | 0.250 / -0.022 / -0.050 / +0.083 | 0.989 [0.984, 0.993] |
