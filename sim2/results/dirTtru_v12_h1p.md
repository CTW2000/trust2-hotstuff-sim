# Protocol-level simulation of the new scheme (v0.12)

Formula A: base weight = CapNorm(stake), without license value; graded penalties (L1–L4, cap of 10% on the simultaneously suspended share, L4 confirmed by governance); AT exclusion-period doubling "off" and "on". Otherwise as the recommended protocol: P2; AT share > 2/3, CUSUM q=0.5, ρ̄=0.1, γ=300 (since 2026-11-22; 10² before, 10⁴ before 2026-11-05), D=500, exclusion cap 0.5 by weight; r_min=0.7, step 0.1, recovery 0.02 per epoch (100 views), B_rep=0.10; NR covers the block; R3. n=31 (10 licensed, 12 uncertified, 9 small nodes), cap=0.10, u_max=0.25. Intervals are bootstrap 95% intervals over populations.

## Framing: colluders misreport NR and withhold votes in honest views, plus independent lateness

| colluder share | network | ε | honest views accused by AT | honest convictions / thousand honest-led views (pooled Poisson 95% upper bound) | populations with an honest conviction (upper bound) | max honest weight reduction | max colluder share / single-table bound (max excess) |
|---|---|---|---|---|---|---|---|
| 0.23 | base | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.048) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.232 / 0.257 (-0.0227) |
| 0.23 | base | 0.2 | 0.003 [0.002, 0.003] | 0.000 (≤ 0.048) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.232 / 0.257 (-0.0227) |
| 0.23 | base | 0.3 | 0.021 [0.019, 0.023] | 0.000 (≤ 0.048) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.232 / 0.257 (-0.0227) |
| 0.23 | wide | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.048) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.232 / 0.257 (-0.0227) |
| 0.23 | wide | 0.2 | 0.003 [0.002, 0.003] | 0.000 (≤ 0.048) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.232 / 0.257 (-0.0227) |
| 0.23 | wide | 0.3 | 0.021 [0.019, 0.023] | 0.000 (≤ 0.048) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.232 / 0.257 (-0.0227) |
| 0.27 | base | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.273 / 0.304 (-0.0278) |
| 0.27 | base | 0.2 | 0.005 [0.005, 0.006] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.273 / 0.304 (-0.0278) |
| 0.27 | base | 0.3 | 0.034 [0.032, 0.036] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.273 / 0.304 (-0.0278) |
| 0.27 | wide | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.273 / 0.304 (-0.0278) |
| 0.27 | wide | 0.2 | 0.005 [0.005, 0.006] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.273 / 0.304 (-0.0278) |
| 0.27 | wide | 0.3 | 0.034 [0.032, 0.036] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.273 / 0.304 (-0.0278) |

In total 600 runs, 889584 honest-led views, honest convictions 0 (95% upper bound per thousand views 0.0041).

## Silent leaders (AT exclusion-period doubling: off / on)

| colluder share | ε | doubling | colluders convicted | leads before conviction | colluder leader share, second half | commit fraction | honest convictions | colluder share: base → final |
|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.0 | off | 1.000 [1.000, 1.000] | 4.0 [4.0, 4.0] | 0.033 [0.031, 0.034] | 0.973 [0.972, 0.975] | 0 | 0.232 → 0.175 |
| 0.23 | 0.0 | on | 1.000 [1.000, 1.000] | 4.0 [4.0, 4.0] | 0.016 [0.016, 0.017] | 0.982 [0.981, 0.983] | 0 | 0.232 → 0.180 |
| 0.23 | 0.1 | off | 1.000 [1.000, 1.000] | 4.0 [4.0, 4.0] | 0.033 [0.031, 0.034] | 0.968 [0.966, 0.969] | 0 | 0.232 → 0.175 |
| 0.23 | 0.1 | on | 1.000 [1.000, 1.000] | 4.0 [4.0, 4.0] | 0.016 [0.016, 0.017] | 0.976 [0.975, 0.977] | 0 | 0.232 → 0.180 |
| 0.27 | 0.0 | off | 0.992 [0.982, 1.000] | 4.0 [4.0, 4.0] | 0.041 [0.039, 0.042] | 0.966 [0.965, 0.968] | 0 | 0.273 → 0.210 |
| 0.27 | 0.0 | on | 0.995 [0.988, 1.000] | 4.0 [4.0, 4.0] | 0.021 [0.020, 0.022] | 0.977 [0.976, 0.978] | 0 | 0.273 → 0.215 |
| 0.27 | 0.1 | off | 0.992 [0.982, 1.000] | 4.0 [4.0, 4.0] | 0.041 [0.039, 0.042] | 0.961 [0.959, 0.962] | 0 | 0.273 → 0.210 |
| 0.27 | 0.1 | on | 0.995 [0.988, 1.000] | 4.0 [4.0, 4.0] | 0.021 [0.020, 0.022] | 0.971 [0.970, 0.972] | 0 | 0.273 → 0.215 |

## Disordered period before GST (GST = view 3000, 5000 views in all; colluders framing; doubling: off / on)

| network of the disordered period | doubling | honest convictions: before / after GST (total) | AT accusations of honest-led views after GST | max honest weight reduction | max colluder share / single-table bound (max excess) | last view with an honest node excluded (max) | honest weight excluded at once after GST (max) | QC rate after GST+D | commit fraction after GST+D |
|---|---|---|---|---|---|---|---|---|---|
| iid | off | 0 / 0 | 0 | 0.000 [0.000, 0.000] (max 0.000) | 0.233 / 0.259 (-0.0227) | 0 | 0.000 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| iid | on | 0 / 0 | 0 | 0.000 [0.000, 0.000] (max 0.000) | 0.233 / 0.259 (-0.0227) | 0 | 0.000 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| outage | off | 490 / 0 | 0 | 0.068 [0.063, 0.073] (max 0.100) | 0.245 / 0.259 (+0.0000) | 3485 | 0.328 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| outage | on | 403 / 0 | 0 | 0.065 [0.060, 0.069] (max 0.094) | 0.245 / 0.259 (-0.0026) | 4988 | 0.410 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| adv | off | 1867 / 0 | 0 | 0.092 [0.087, 0.096] (max 0.100) | 0.256 / 0.259 (+0.0000) | 3498 | 0.436 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| adv | on | 1373 / 0 | 0 | 0.085 [0.079, 0.091] (max 0.100) | 0.254 / 0.259 (+0.0000) | 4990 | 0.477 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |

## Budget bound (P1 collector framing, ρ̄=0.01, R3 off; B_rep = 0.10)

| evidence | max colluder share / single-table bound (max excess) | max honest weight reduction | max colluder weight reduction |
|---|---|---|---|
| failed proposer (frameable) | 0.2574 / 0.2574 (+0.00000) | 0.1000 [0.1000, 0.1000] | 0.0000 [0.0000, 0.0000] |
| AT (framing-resistant) | 0.2316 / 0.2574 (-0.02265) | 0.0000 [0.0000, 0.0000] | 0.0000 [0.0000, 0.0000] |

## Liveness-class G1 (greedy NR liars): graded penalties against the old rule (zero on first proof)

| greedy fraction | network | rule | colluders proven / colluders | honest nodes proven | colluder share: base → final (min) | fraction of epochs with colluders suspended | highest grade | colluder leader share, second half | honest views accused by AT | QC rate | commit fraction |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.5 | S | old rule | 2.0 / 3.5 | 0 | 0.233 → 0.114 (0.114) | — | — | 0.117 | 0.0000 | 1.000 | 1.000 |
| 0.5 | S | graded | 2.0 / 3.5 | 0 | 0.233 → 0.176 (0.176) | 0.300 | L3 | 0.177 | 0.0000 | 1.000 | 1.000 |
| 0.5 | eps0.05 | old rule | 2.0 / 3.5 | 0 | 0.233 → 0.114 (0.114) | — | — | 0.117 | 0.0000 | 0.987 | 0.987 |
| 0.5 | eps0.05 | graded | 2.0 / 3.5 | 0 | 0.233 → 0.176 (0.176) | 0.300 | L3 | 0.177 | 0.0000 | 0.991 | 0.991 |
| 0.5 | async300 | old rule | 2.0 / 3.5 | 0 | 0.233 → 0.114 (0.114) | — | — | 0.117 | 0.0000 | 0.987 | 0.985 |
| 0.5 | async300 | graded | 2.0 / 3.5 | 0 | 0.233 → 0.176 (0.176) | 0.300 | L3 | 0.178 | 0.0001 | 0.989 | 0.987 |
| 1.0 | S | old rule | 3.5 / 3.5 | 0 | 0.233 → 0.000 (0.000) | — | — | 0.000 | 0.0000 | 1.000 | 1.000 |
| 1.0 | S | graded | 3.5 / 3.5 | 0 | 0.233 → 0.176 (0.176) | 0.300 | L3 | 0.177 | 0.0000 | 1.000 | 1.000 |
| 1.0 | eps0.05 | old rule | 3.5 / 3.5 | 0 | 0.233 → 0.000 (0.000) | — | — | 0.000 | 0.0000 | 0.999 | 0.999 |
| 1.0 | eps0.05 | graded | 3.5 / 3.5 | 0 | 0.233 → 0.176 (0.176) | 0.300 | L3 | 0.177 | 0.0000 | 1.000 | 1.000 |
| 1.0 | async300 | old rule | 3.5 / 3.5 | 0 | 0.233 → 0.000 (0.000) | — | — | 0.000 | 0.0000 | 0.995 | 0.995 |
| 1.0 | async300 | graded | 3.5 / 3.5 | 0 | 0.233 → 0.175 (0.175) | 0.291 | L3 | 0.176 | 0.0001 | 0.997 | 0.995 |

## Injected safety-class G1 (colluders framing at the same time)

| scenario | injected share | max simultaneously suspended share | longest queue (epochs) | graded L2 / L3 / L4 (entities, mean) | lowered by governance | evicted (honest) | CapNorm infeasible | max colluder share / bound 1 / bound 2 | max uncertified share | max entity share | QC rate: before / after the event | commit fraction |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| isolated faults (10% per epoch) | 0.086 | 0.100 | 128 | 2.7 / 1.7 / 0.0 | 0.0 | 0.0 (0) | 0/25 | 0.304 / 0.259 / 0.291 (max excess over bound 2, compared run by run -0.0300) | 0.278 | 0.111 | 0.904 / 0.899 | 0.903 |
| three faults by one entity (no recomputation after eviction, current rule) | 0.090 | 0.100 | 0 | 1.0 / 1.0 / 1.0 | 1.0 | 0.0 (0) | 0/25 | 0.299 / 0.259 / 0.291 (max excess over bound 2, compared run by run -0.0285) | 0.278 | 0.111 | 0.897 / 0.888 | 0.890 |
| three faults by one entity (caps recomputed after eviction, control) | 0.090 | 0.100 | 0 | 1.0 / 1.0 / 1.0 | 1.0 | 0.0 (0) | 0/25 | 0.299 / 0.259 / 0.291 (max excess over bound 2, compared run by run -0.0285) | 0.278 | 0.111 | 0.897 / 0.888 | 0.890 |
| decoy suspensions | 0.156 | 0.096 | 124 | 1.2 / 2.6 / 0.0 | 0.0 | 0.0 (0) | 0/25 | 0.296 / 0.259 / 0.291 (max excess over bound 2, compared run by run -0.0510) | 0.277 | 0.111 | 0.947 / 0.963 | 0.960 |
| client defect (≥40% of the weight) | 0.418 | 0.100 | 64 | 0.0 / 0.0 / 4.5 | 4.5 | 0.0 (0) | 0/25 | 0.329 / 0.259 / 0.291 (max excess over bound 2, compared run by run -0.0283) | 0.278 | 0.111 | 0.906 / 0.856 | 0.881 |
| fork (culprits > 1/3, caps recomputed) | 0.000 | 0.000 | 0 | 0.0 / 0.0 / 5.9 | 0.0 | 5.9 (61) | 25/25 | 0.296 / 0.259 / 0.291 (max excess over bound 2, compared run by run -0.0510) | 0.455 | 0.182 | 0.906 / 0.986 | 0.969 |

Bound 1 = β0/(1−B_rep), bound 2 = β0/(1−B_rep−L_max) (when the suspended weight is honest).

## Deposit allocation (static, 500 populations per size, base weights by formula A)

Minimum deposit needed to assemble a base share > θ (fraction of all deposits, median [min, max]). Lemma: > θ when proportional to weight; ≤ θ + cap under other allocations.

| size | θ | proportional to weight | equal per entity | by raw stake | licensed institutions only | populations where another allocation is below proportional |
|---|---|---|---|---|---|---|
| n31 | 0.333 | 0.334 [0.334, 0.392] | 0.129 [0.129, 0.129] | 0.160 [0.001, 0.316] | 0.128 [0.114, 0.395] | 500/500 |
| n31 | 0.300 | 0.300 [0.300, 0.301] | 0.129 [0.129, 0.129] | 0.142 [0.001, 0.285] | 0.080 [0.070, 0.314] | 500/500 |
| n31 | 0.267 | 0.267 [0.267, 0.292] | 0.097 [0.097, 0.129] | 0.126 [0.001, 0.253] | 0.064 [0.028, 0.294] | 500/500 |
| n100 | 0.333 | 0.334 [0.334, 0.346] | 0.070 [0.070, 0.080] | 0.105 [0.000, 0.187] | 0.125 [0.122, 0.347] | 500/500 |
| n100 | 0.300 | 0.300 [0.300, 0.300] | 0.070 [0.070, 0.070] | 0.094 [0.000, 0.168] | 0.081 [0.078, 0.301] | 500/500 |
| n100 | 0.267 | 0.267 [0.267, 0.296] | 0.060 [0.060, 0.060] | 0.083 [0.000, 0.149] | 0.037 [0.034, 0.297] | 500/500 |
