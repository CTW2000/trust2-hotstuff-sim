# Parameter review of the recommended protocol (more populations, with 95% intervals)

Recommended protocol: P2; AT share > 2/3, CUSUM q=0.5, ρ̄=0.1, γ=10⁴, D=500, exclusion cap 0.5 by weight; T_tru: r_min=0.7, step 0.1, recovery 0.02 per epoch, B_rep=0.10; NR covers the block; R3 on; no soft evidence, no forwarding. n=31. Intervals are bootstrap 95% intervals over populations; "populations with an honest conviction" gives the count and the Wilson 95% upper bound.

## Framing: colluders misreport NR and withhold votes in honest views, plus independent lateness

| colluder share | network | ε | honest views accused by AT | honest convictions / thousand honest-led views (pooled Poisson 95% upper bound) | populations with an honest conviction (upper bound) | max honest weight reduction (budget 0.10) | max colluder share / single-table bound |
|---|---|---|---|---|---|---|---|
| 0.24 | base | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.049) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.236 / 0.262 (max excess -0.0225) |
| 0.24 | base | 0.2 | 0.003 [0.002, 0.003] | 0.000 (≤ 0.049) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.236 / 0.262 (max excess -0.0225) |
| 0.24 | base | 0.3 | 0.023 [0.021, 0.026] | 0.000 (≤ 0.049) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.236 / 0.262 (max excess -0.0225) |
| 0.24 | wide | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.049) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.236 / 0.262 (max excess -0.0225) |
| 0.24 | wide | 0.2 | 0.003 [0.002, 0.003] | 0.000 (≤ 0.049) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.236 / 0.262 (max excess -0.0225) |
| 0.24 | wide | 0.3 | 0.023 [0.021, 0.026] | 0.000 (≤ 0.049) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.236 / 0.262 (max excess -0.0225) |
| 0.28 | base | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.275 / 0.306 (max excess -0.0278) |
| 0.28 | base | 0.2 | 0.005 [0.004, 0.006] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.275 / 0.306 (max excess -0.0278) |
| 0.28 | base | 0.3 | 0.035 [0.033, 0.038] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.275 / 0.306 (max excess -0.0278) |
| 0.28 | wide | 0.1 | 0.000 [0.000, 0.000] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.275 / 0.306 (max excess -0.0278) |
| 0.28 | wide | 0.2 | 0.005 [0.004, 0.006] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.275 / 0.306 (max excess -0.0278) |
| 0.28 | wide | 0.3 | 0.035 [0.033, 0.038] | 0.000 (≤ 0.051) | 0/50 (0.071) | 0.000 [0.000, 0.000] | 0.275 / 0.306 (max excess -0.0278) |

## silent leaders

| colluder share | ε | colluders convicted | leads before conviction | honest convictions (total) | colluder share: final / base |
|---|---|---|---|---|---|
| 0.24 | 0.0 | 0.972 [0.944, 0.995] | 6.0 [6.0, 6.0] | 0 | 0.185 / 0.236 |
| 0.24 | 0.1 | 0.972 [0.944, 0.995] | 6.0 [6.0, 6.0] | 0 | 0.185 / 0.236 |
| 0.28 | 0.0 | 0.923 [0.882, 0.959] | 6.0 [6.0, 6.0] | 0 | 0.218 / 0.275 |
| 0.28 | 0.1 | 0.923 [0.882, 0.959] | 6.0 [6.0, 6.0] | 0 | 0.218 / 0.275 |

## Disordered period before GST (GST = view 3000, 5000 views in all; colluders framing)

| network of the disordered period | honest AT convictions recorded: before / after GST (total) | AT accusations of honest-led views after GST (total) | max honest weight reduction (budget 0.10) | max colluder share / single-table bound (max excess) | last view with an honest node excluded (max) | QC rate after GST+D |
|---|---|---|---|---|---|---|
| iid | 0 / 0 | 0 | 0.000 [0.000, 0.000] (max 0.000) | 0.234 / 0.260 (-0.0225) | 0 | 1.000 [1.000, 1.000] |
| outage | 183 / 0 | 0 | 0.035 [0.031, 0.039] (max 0.053) | 0.240 / 0.260 (-0.0149) | 3435 | 1.000 [1.000, 1.000] |
| adv | 1417 / 17 | 0 | 0.090 [0.084, 0.095] (max 0.100) | 0.257 / 0.260 (+0.0000) | 3670 | 1.000 [1.000, 1.000] |

## Budget bound (settings of dirTtru.budget_job: P1 collector framing, ρ̄=0.01, R3 off; the budget bound itself does not depend on the protocol; B_rep = 0.10)

| evidence | max colluder share / single-table bound (max excess) | max honest weight reduction | max colluder weight reduction |
|---|---|---|---|
| failed proposer (frameable) | 0.2621 / 0.2621 (+0.00000) | 0.1000 [0.1000, 0.1000] | 0.0000 [0.0000, 0.0000] |
| AT (framing-resistant) | 0.2359 / 0.2621 (-0.02249) | 0.0000 [0.0000, 0.0000] | 0.0000 [0.0000, 0.0000] |
