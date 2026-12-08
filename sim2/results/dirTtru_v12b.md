# Supplementary simulations of the new scheme (v0.12): long horizons, parameter sensitivity, n=100

Recommended protocol and graded penalties as in `dirTtru_v12.md` (AT exclusion-period doubling off; CapNorm recomputed only on eviction for a fork; queued entities keep proposing until their suspension starts). Colluders are the nodes with the least stake per unit of base weight, base share 0.2; in the injection scenarios colluders also frame. Intervals are bootstrap 95% intervals over populations. Default parameters: L_max 0.10, suspension 4 / 32 epochs, on-chain window 32, look-back period 64, governance delay 2 epochs.

## Long horizon (n=31, 10000 views = 100 epochs, default parameters; old rule: non-malicious repeat offenders are also evicted)

**Liveness-class G1 (greedy NR liars)**

| fraction of epochs with colluders suspended | suspensions per colluder | highest grade | honest nodes penalized | colluder share: base → second-half mean (max) | max simultaneously suspended share | longest queue (epochs) | colluder leader share, second half | commit fraction | max colluder share / excess 1 / excess 2 / distance to 1/3 |
|---|---|---|---|---|---|---|---|---|---|
| 0.305 [0.285, 0.326] | 1.2 | L3 | 0 | 0.233 → 0.175 (0.296) | 0.097 | 96 | 0.000 | 1.000 [1.000, 1.000] | 0.296 / -0.023 / -0.051 / +0.037 |

**Injected safety-class G1**

| scenario | grade sequence of the target entity (example) | target entity evicted | evicted (honest) | max simultaneously suspended share | longest queue / still queued at the end | all in effect / all restored (epochs after the event, max) | honest share suspended or evicted: mean / max | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|---|---|
| isolated faults (10% per epoch) | — | — | 0.7 (14) | 0.100 | 62 / 5 | — / — | 0.031 / 0.244 | 0.304 / +0.046 / +0.016 / +0.029 | 0.897 [0.880, 0.914] |
| one honest entity, epochs 3, 75 (gap longer than the look-back period) | L2,L2 | 0.00 | 0.0 (0) | 0.100 | 0 / 0 | 76 / 80 | 0.003 / 0.100 | 0.299 / +0.000 / -0.028 / +0.035 | 0.900 [0.878, 0.921] |
| one honest entity, epochs 3, 40, 90 | L2,L3,L3 | 0.00 | 0.0 (0) | 0.100 | 0 / 0 | 91 / 73 | 0.014 / 0.100 | 0.299 / +0.000 / -0.028 / +0.035 | 0.894 [0.872, 0.914] |
| client defect (≥40% of the weight, epoch 10) | L4 | 0.00 | 0.0 (0) | 0.100 | 16 / 0 | 19 / 23 | 0.017 / 0.100 | 0.329 / +0.000 / -0.028 / +0.004 | 0.895 [0.873, 0.915] |
| colluding decoy reoffends every 6 epochs (malicious) | L2,L3,L4 | 1.00 | 2.6 (0) | 0.096 | 7 / 0 | 10 / 11 | 0.000 / 0.000 | 0.296 / -0.023 / -0.051 / +0.037 | 0.986 [0.983, 0.989] |

In the isolated-fault scenario, of the 178 first faults of honest entities, the number counted as correlated by coincidence (graded L3 or above) was 123; across 24 populations, 14 honest entities in total were evicted for repeat offenses.

Excess 1 and excess 2 are the largest excesses compared run by run: bound 1 = β0/(1−B_rep), bound 2 = β0/(1−B_rep−L_max); distance to 1/3 is the smallest gap between the colluder share and 1/3. "Honest share suspended or evicted" includes honest entities evicted for repeat offenses.

## Parameter sensitivity (n=31, 10000 views, one parameter changed at a time, the others at their defaults; old rule: non-malicious repeat offenders are also evicted)


**cap on the simultaneously suspended share L_max (constraint: cap = 0.10 ≤ L_max < 1 − B_rep − 3u_max = 0.15)**

| value | scenario | max simultaneously suspended share | longest queue / still queued at the end | all in effect / all restored (epochs after the event, max) | honest share suspended or evicted: mean / max | fraction of epochs with colluders suspended | first faults graded as correlated: honest (count) / target group (fraction) | evicted (honest) | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | iso | 0.048 | 40 / 10 | — / — | 0.012 / 0.191 | 0.008 | 84/118 | 0.81 (11) | 0.304 / +0.027 / +0.013 / +0.029 | 0.887 [0.863, 0.912] |
| 0.05 | bug | 0.000 | 0 / 5 | — / — | 0.000 / 0.000 | 0.000 | — | 0.00 (0) | 0.296 / -0.023 / -0.036 / +0.037 | 0.907 [0.886, 0.928] |
| 0.05 | decoy | 0.049 | 3 / 2 | 5 / 33 | 0.000 / 0.000 | 0.021 | — | 0.00 (0) | 0.296 / -0.023 / -0.036 / +0.037 | 0.882 [0.853, 0.911] |
| 0.1 (default) | iso | 0.100 | 62 / 5 | — / — | 0.031 / 0.244 | 0.028 | 84/118 | 0.81 (11) | 0.304 / +0.046 / +0.016 / +0.029 | 0.886 [0.865, 0.909] |
| 0.1 (default) | bug | 0.100 | 16 / 0 | 19 / 23 | 0.017 / 0.100 | 0.000 | — | 0.00 (0) | 0.329 / +0.000 / -0.028 / +0.004 | 0.883 [0.857, 0.909] |
| 0.1 (default) | decoy | 0.096 | 62 / 0 | 65 / 97 | 0.000 / 0.000 | 0.235 | — | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 0.947 [0.928, 0.961] |
| 0.125 | iso | 0.124 | 34 / 4 | — / — | 0.039 / 0.227 | 0.036 | 84/118 | 0.81 (11) | 0.324 / +0.040 / +0.001 / +0.010 | 0.884 [0.864, 0.904] |
| 0.125 | bug | 0.117 | 16 / 0 | 19 / 23 | 0.017 / 0.117 | 0.000 | — | 0.00 (0) | 0.329 / +0.005 / -0.037 / +0.004 | 0.883 [0.857, 0.909] |
| 0.125 | decoy | 0.124 | 62 / 0 | 65 / 97 | 0.000 / 0.000 | 0.258 | — | 0.00 (0) | 0.296 / -0.023 / -0.059 / +0.037 | 0.943 [0.928, 0.957] |
| 0.14 | iso | 0.138 | 32 / 4 | — / — | 0.040 / 0.227 | 0.038 | 84/118 | 0.81 (11) | 0.324 / +0.040 / -0.005 / +0.010 | 0.884 [0.864, 0.904] |
| 0.14 | bug | 0.139 | 16 / 0 | 19 / 23 | 0.017 / 0.139 | 0.000 | — | 0.00 (0) | 0.329 / +0.013 / -0.035 / +0.004 | 0.883 [0.857, 0.909] |
| 0.14 | decoy | 0.134 | 62 / 0 | 65 / 97 | 0.000 / 0.000 | 0.288 | — | 0.00 (0) | 0.296 / -0.023 / -0.065 / +0.037 | 0.954 [0.938, 0.966] |
| 0.2 | iso | 0.200 | 27 / 2 | — / — | 0.046 / 0.262 | 0.044 | 84/118 | 0.81 (11) | 0.324 / +0.050 / -0.015 / +0.010 | 0.885 [0.867, 0.903] |
| 0.2 | bug | 0.200 | 8 / 0 | 11 / 15 | 0.017 / 0.200 | 0.000 | — | 0.00 (0) | 0.371 / +0.041 / -0.037 / -0.037 | 0.883 [0.856, 0.910] |
| 0.2 | decoy | 0.199 | 30 / 0 | 34 / 66 | 0.000 / 0.000 | 0.320 | — | 0.00 (0) | 0.296 / -0.023 / -0.088 / +0.037 | 0.949 [0.937, 0.961] |

**suspension length L2 / L3 (epochs)**

| value | scenario | max simultaneously suspended share | longest queue / still queued at the end | all in effect / all restored (epochs after the event, max) | honest share suspended or evicted: mean / max | fraction of epochs with colluders suspended | first faults graded as correlated: honest (count) / target group (fraction) | evicted (honest) | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|---|---|---|
| 2/16 | live | 0.097 | 48 / 3 | — / — | 0.000 / 0.000 | 0.296 | — | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 1.000 [1.000, 1.000] |
| 2/16 | iso | 0.100 | 54 / 2 | — / — | 0.028 / 0.227 | 0.027 | 84/118 | 0.81 (11) | 0.324 / +0.040 / +0.010 / +0.010 | 0.887 [0.868, 0.907] |
| 2/16 | bug | 0.100 | 8 / 0 | 11 / 13 | 0.008 / 0.100 | 0.000 | — | 0.00 (0) | 0.329 / +0.000 / -0.028 / +0.004 | 0.887 [0.861, 0.912] |
| 4/32 (default) | live | 0.097 | 96 / 3 | — / — | 0.000 / 0.000 | 0.299 | — | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 1.000 [1.000, 1.000] |
| 4/32 (default) | iso | 0.100 | 62 / 5 | — / — | 0.031 / 0.244 | 0.028 | 84/118 | 0.81 (11) | 0.304 / +0.046 / +0.016 / +0.029 | 0.886 [0.865, 0.909] |
| 4/32 (default) | bug | 0.100 | 16 / 0 | 19 / 23 | 0.017 / 0.100 | 0.000 | — | 0.00 (0) | 0.329 / +0.000 / -0.028 / +0.004 | 0.883 [0.857, 0.909] |
| 8/64 | live | 0.096 | 64 / 3 | — / — | 0.000 / 0.000 | 0.294 | — | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 1.000 [1.000, 1.000] |
| 8/64 | iso | 0.100 | 60 / 6 | — / — | 0.030 / 0.244 | 0.031 | 84/118 | 0.81 (11) | 0.304 / +0.046 / +0.016 / +0.029 | 0.887 [0.865, 0.910] |
| 8/64 | bug | 0.100 | 32 / 0 | 35 / 43 | 0.033 / 0.100 | 0.000 | — | 0.00 (0) | 0.329 / +0.000 / -0.028 / +0.004 | 0.875 [0.848, 0.899] |

**on-chain window W (epochs; the scheme requires W to be at least the longest suspension)**

| value | scenario | max simultaneously suspended share | longest queue / still queued at the end | all in effect / all restored (epochs after the event, max) | honest share suspended or evicted: mean / max | fraction of epochs with colluders suspended | first faults graded as correlated: honest (count) / target group (fraction) | evicted (honest) | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | stagger | 0.097 | 0 / 0 | 21 / 25 | 0.000 / 0.000 | 0.025 | — / 0.00 | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 0.897 [0.872, 0.922] |
| 8 | iso | 0.100 | 59 / 5 | — / — | 0.023 / 0.226 | 0.012 | 27/117 | 0.31 (4) | 0.329 / +0.039 / +0.009 / +0.004 | 0.884 [0.862, 0.905] |
| 32 (default) | stagger | 0.097 | 54 / 0 | 75 / 75 | 0.000 / 0.000 | 0.211 | — / 1.00 | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 0.947 [0.931, 0.961] |
| 32 (default) | iso | 0.100 | 62 / 5 | — / — | 0.031 / 0.244 | 0.028 | 84/118 | 0.81 (11) | 0.304 / +0.046 / +0.016 / +0.029 | 0.886 [0.865, 0.909] |
| 64 | stagger | 0.097 | 54 / 0 | 75 / 75 | 0.000 / 0.000 | 0.211 | — / 1.00 | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 0.947 [0.931, 0.961] |
| 64 | iso | 0.100 | 62 / 6 | — / — | 0.033 / 0.244 | 0.033 | 104/118 | 0.88 (12) | 0.304 / +0.046 / +0.016 / +0.029 | 0.886 [0.864, 0.910] |

**look-back period (epochs)**

| value | scenario | max simultaneously suspended share | longest queue / still queued at the end | all in effect / all restored (epochs after the event, max) | honest share suspended or evicted: mean / max | fraction of epochs with colluders suspended | first faults graded as correlated: honest (count) / target group (fraction) | evicted (honest) | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|---|---|---|
| 32 | live | 0.097 | 96 / 3 | — / — | 0.000 / 0.000 | 0.299 | — | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 1.000 [1.000, 1.000] |
| 32 | flaky | 0.100 | 0 / 0 | 79 / 89 | 0.014 / 0.100 | 0.000 | 0/39 | 0.56 (9) | 0.299 / +0.000 / -0.028 / +0.035 | 0.883 [0.857, 0.908] |
| 64 (default) | live | 0.097 | 96 / 3 | — / — | 0.000 / 0.000 | 0.299 | — | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 1.000 [1.000, 1.000] |
| 64 (default) | flaky | 0.100 | 0 / 0 | 69 / 80 | 0.016 / 0.100 | 0.000 | 0/42 | 0.69 (11) | 0.299 / +0.000 / -0.028 / +0.035 | 0.881 [0.855, 0.906] |
| 128 | live | 0.097 | 96 / 3 | — / — | 0.000 / 0.000 | 0.299 | — | 0.00 (0) | 0.296 / -0.023 / -0.051 / +0.037 | 1.000 [1.000, 1.000] |
| 128 | flaky | 0.100 | 0 / 0 | 69 / 80 | 0.016 / 0.100 | 0.000 | 0/42 | 0.69 (11) | 0.299 / +0.000 / -0.028 / +0.035 | 0.881 [0.855, 0.906] |

**governance delay (epochs)**

| value | scenario | max simultaneously suspended share | longest queue / still queued at the end | all in effect / all restored (epochs after the event, max) | honest share suspended or evicted: mean / max | fraction of epochs with colluders suspended | first faults graded as correlated: honest (count) / target group (fraction) | evicted (honest) | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bug | 0.100 | 16 / 0 | 18 / 22 | 0.017 / 0.100 | 0.000 | — | 0.00 (0) | 0.329 / +0.000 / -0.028 / +0.004 | 0.883 [0.857, 0.909] |
| 1 | fork | 0.000 | 0 / 0 | — / 2 | 0.148 / 0.245 | 0.890 | — | 6.00 (culprits) | 0.296 / -0.023 / -0.051 / +0.037 | 0.981 [0.977, 0.984] |
| 2 (default) | bug | 0.100 | 16 / 0 | 19 / 23 | 0.017 / 0.100 | 0.000 | — | 0.00 (0) | 0.329 / +0.000 / -0.028 / +0.004 | 0.883 [0.857, 0.909] |
| 2 (default) | fork | 0.000 | 0 / 0 | — / 3 | 0.146 / 0.245 | 0.880 | — | 6.00 (culprits) | 0.296 / -0.023 / -0.051 / +0.037 | 0.980 [0.976, 0.984] |
| 8 | bug | 0.100 | 16 / 0 | 25 / 29 | 0.017 / 0.100 | 0.000 | — | 0.00 (0) | 0.329 / +0.000 / -0.028 / +0.004 | 0.883 [0.857, 0.908] |
| 8 | fork | 0.000 | 0 / 0 | — / 9 | 0.136 / 0.245 | 0.820 | — | 6.00 (culprits) | 0.296 / -0.023 / -0.051 / +0.037 | 0.974 [0.968, 0.979] |

## Non-malicious repeat offenders lowered to L3 (rule adopted on 2026-10-28, n=31, 10000 views)

An entity that reaches L4 by repeat offenses alone, with neither evidence of malice nor a fork, is lowered to L3 by governance by default and enters the suspension queue; forks and confirmed malice are still evicted. Compared with the old rule (eviction on repeat offense) on the same populations.

| scenario | rule | populations | evicted (honest) | max simultaneously suspended share | longest queue / still queued at the end | honest share suspended or evicted: mean / max | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|---|
| iso | old rule (eviction on repeat offense) | 24 | 0.67 (14) | 0.100 | 62 / 5 | 0.031 / 0.244 | 0.304 / +0.046 / +0.016 / +0.029 | 0.897 [0.880, 0.914] |
| iso | current rule (non-malicious repeat offenses lowered to L3) | 24 | 0.00 (0) | 0.100 | 62 / 6 | 0.025 / 0.100 | 0.314 / +0.000 / -0.028 / +0.019 | 0.905 [0.882, 0.924] |
| flaky | old rule (eviction on repeat offense) | 16 | 0.69 (11) | 0.100 | 0 / 0 | 0.016 / 0.100 | 0.299 / +0.000 / -0.028 / +0.035 | 0.881 [0.855, 0.906] |
| flaky | current rule (non-malicious repeat offenses lowered to L3) | 16 | 0.00 (0) | 0.100 | 0 / 0 | 0.012 / 0.100 | 0.284 / +0.000 / -0.028 / +0.049 | 0.901 [0.874, 0.928] |
| repeat | current rule (non-malicious repeat offenses lowered to L3) | 16 | 0.00 (0) | 0.100 | 0 / 0 | 0.011 / 0.100 | 0.284 / +0.000 / -0.028 / +0.049 | 0.903 [0.876, 0.929] |

## n=100 (20 licensed, 50 uncertified, 30 small nodes; cap = 0.05, u_max = 0.25)

Stake distribution: Pareto tail α = 1.16 (as for n=31) and a heavier tail α = 0.8.


### α = 1.16

**Framing (colluders misreport NR and withhold votes, plus independent lateness; 2000 views)**

| colluder share | ε | honest views accused by AT | honest convictions / thousand honest-led views (95% upper bound) | populations with an honest conviction | max honest weight reduction | max colluder share / single-table bound (max excess) | commit fraction |
|---|---|---|---|---|---|---|---|
| 0.21 | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.294) | 0/8 (0.324) | 0.000 [0.000, 0.000] | 0.212 / 0.236 (-0.0225) | 0.850 [0.825, 0.873] |
| 0.21 | 0.3 | 0.002 [0.001, 0.003] | 0.000 (≤ 0.294) | 0/8 (0.324) | 0.000 [0.000, 0.000] | 0.212 / 0.236 (-0.0225) | 0.175 [0.168, 0.181] |
| 0.28 | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.320) | 0/8 (0.324) | 0.000 [0.000, 0.000] | 0.276 / 0.307 (-0.0278) | 0.576 [0.536, 0.623] |
| 0.28 | 0.3 | 0.007 [0.005, 0.009] | 0.000 (≤ 0.320) | 0/8 (0.324) | 0.000 [0.000, 0.000] | 0.276 / 0.307 (-0.0278) | 0.178 [0.171, 0.185] |

**Silent leaders (3000 views)**

| colluder share | colluders convicted | leads before conviction | colluder leader share, second half | commit fraction | honest convictions | colluder share: base → final |
|---|---|---|---|---|---|---|
| 0.21 | 1.000 [1.000, 1.000] | 6.0 [6.0, 6.0] | 0.060 [0.055, 0.065] | 0.941 [0.937, 0.944] | 0 | 0.212 → 0.166 |
| 0.28 | 1.000 [1.000, 1.000] | 6.0 [6.0, 6.0] | 0.076 [0.073, 0.080] | 0.923 [0.919, 0.926] | 0 | 0.276 → 0.219 |

**Budget bound (P1 collector framing, ρ̄=0.01, R3 off)**

| evidence | max colluder share / single-table bound (max excess) | max honest weight reduction | max colluder weight reduction |
|---|---|---|---|
| failed proposer (frameable) | 0.2360 / 0.2360 (+0.00000) | 0.1000 [0.1000, 0.1000] | 0.0000 [0.0000, 0.0000] |
| AT (framing-resistant) | 0.2124 / 0.2360 (-0.02251) | 0.0000 [0.0000, 0.0000] | 0.0000 [0.0000, 0.0000] |

**Liveness-class G1 (greedy NR liars, 3000 views)**

| rule | colluders proven / colluders | honest nodes proven | colluder share: base → second half (max) | fraction of epochs with colluders suspended | highest grade | max simultaneously suspended share | colluder leader share, second half | commit fraction |
|---|---|---|---|---|---|---|---|---|
| old rule | 6.8 / 6.8 | 0 | 0.212 → 0.000 (0.228) | — | — | — | 0.000 | 1.000 [1.000, 1.000] |
| graded | 6.8 / 6.8 | 0 | 0.212 → 0.141 (0.228) | 0.375 | L3 | 0.094 | 0.000 | 1.000 [1.000, 1.000] |

**Injected safety-class G1 (4000 views)**

| scenario | injected share | max simultaneously suspended share | longest queue (epochs) | evicted (honest) | CapNorm infeasible / entity cap after relaxing | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|
| isolated faults (10% per epoch) | 0.008 | 0.024 | 0 | 0.0 (0) | 0/8 / 0.050 | 0.229 / -0.019 / -0.050 / +0.104 | 0.977 [0.968, 0.984] |
| three faults by one entity | 0.019 | 0.050 | 0 | 0.0 (0) | 0/8 / 0.050 | 0.235 / -0.012 / -0.041 / +0.099 | 0.974 [0.966, 0.981] |
| decoy suspensions | 0.143 | 0.098 | 30 | 0.0 (0) | 0/8 / 0.050 | 0.228 / -0.023 / -0.051 / +0.106 | 0.996 [0.995, 0.998] |
| client defect (≥40% of the weight) | 0.438 | 0.100 | 16 | 0.0 (0) | 0/8 / 0.050 | 0.253 / +0.000 / -0.028 / +0.080 | 0.966 [0.956, 0.974] |
| fork (culprits > 1/3) | 0.000 | 0.000 | 0 | 11.9 (culprits) | 8/8 / 0.107 | 0.228 / -0.023 / -0.051 / +0.106 | 0.993 [0.990, 0.995] |

### α = 0.8

**Framing (colluders misreport NR and withhold votes, plus independent lateness; 2000 views)**

| colluder share | ε | honest views accused by AT | honest convictions / thousand honest-led views (95% upper bound) | populations with an honest conviction | max honest weight reduction | max colluder share / single-table bound (max excess) | commit fraction |
|---|---|---|---|---|---|---|---|
| 0.22 | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.296) | 0/8 (0.324) | 0.000 [0.000, 0.000] | 0.217 / 0.241 (-0.0223) | 0.843 [0.805, 0.874] |
| 0.22 | 0.3 | 0.003 [0.002, 0.004] | 0.000 (≤ 0.296) | 0/8 (0.324) | 0.000 [0.000, 0.000] | 0.217 / 0.241 (-0.0223) | 0.180 [0.173, 0.188] |
| 0.27 | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.318) | 0/8 (0.324) | 0.000 [0.000, 0.000] | 0.273 / 0.304 (-0.0281) | 0.622 [0.562, 0.679] |
| 0.27 | 0.3 | 0.010 [0.006, 0.014] | 0.000 (≤ 0.318) | 0/8 (0.324) | 0.000 [0.000, 0.000] | 0.273 / 0.304 (-0.0281) | 0.176 [0.167, 0.187] |

**Silent leaders (3000 views)**

| colluder share | colluders convicted | leads before conviction | colluder leader share, second half | commit fraction | honest convictions | colluder share: base → final |
|---|---|---|---|---|---|---|
| 0.22 | 1.000 [1.000, 1.000] | 6.0 [6.0, 6.0] | 0.066 [0.060, 0.072] | 0.933 [0.927, 0.938] | 0 | 0.217 → 0.172 |
| 0.27 | 1.000 [1.000, 1.000] | 6.0 [6.0, 6.0] | 0.085 [0.078, 0.092] | 0.914 [0.909, 0.920] | 0 | 0.273 → 0.218 |

**Budget bound (P1 collector framing, ρ̄=0.01, R3 off)**

| evidence | max colluder share / single-table bound (max excess) | max honest weight reduction | max colluder weight reduction |
|---|---|---|---|
| failed proposer (frameable) | 0.2410 / 0.2410 (+0.00000) | 0.1000 [0.1000, 0.1000] | 0.0000 [0.0000, 0.0000] |
| AT (framing-resistant) | 0.2169 / 0.2410 (-0.02232) | 0.0000 [0.0000, 0.0000] | 0.0000 [0.0000, 0.0000] |

**Liveness-class G1 (greedy NR liars, 3000 views)**

| rule | colluders proven / colluders | honest nodes proven | colluder share: base → second half (max) | fraction of epochs with colluders suspended | highest grade | max simultaneously suspended share | colluder leader share, second half | commit fraction |
|---|---|---|---|---|---|---|---|---|
| old rule | 7.9 / 7.9 | 0 | 0.217 → 0.000 (0.250) | — | — | — | 0.000 | 1.000 [1.000, 1.000] |
| graded | 7.9 / 7.9 | 0 | 0.217 → 0.148 (0.250) | 0.378 | L3 | 0.096 | 0.000 | 1.000 [1.000, 1.000] |

**Injected safety-class G1 (4000 views)**

| scenario | injected share | max simultaneously suspended share | longest queue (epochs) | evicted (honest) | CapNorm infeasible / entity cap after relaxing | max colluder share / excess 1 / excess 2 / distance to 1/3 | commit fraction |
|---|---|---|---|---|---|---|---|
| isolated faults (10% per epoch) | 0.006 | 0.021 | 0 | 0.0 (0) | 0/8 / 0.050 | 0.250 / -0.020 / -0.050 / +0.083 | 0.968 [0.951, 0.980] |
| three faults by one entity | 0.018 | 0.050 | 0 | 0.0 (0) | 0/8 / 0.050 | 0.250 / -0.012 / -0.040 / +0.083 | 0.966 [0.950, 0.977] |
| decoy suspensions | 0.134 | 0.100 | 29 | 0.0 (0) | 0/8 / 0.050 | 0.250 / -0.022 / -0.050 / +0.083 | 0.994 [0.989, 0.997] |
| client defect (≥40% of the weight) | 0.449 | 0.100 | 16 | 0.0 (0) | 0/8 / 0.050 | 0.278 / +0.000 / -0.028 / +0.056 | 0.947 [0.917, 0.964] |
| fork (culprits > 1/3) | 0.000 | 0.000 | 0 | 12.9 (culprits) | 8/8 / 0.107 | 0.250 / -0.022 / -0.050 / +0.083 | 0.990 [0.984, 0.994] |
