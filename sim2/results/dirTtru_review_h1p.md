# Parameter review of the recommended protocol (more populations, with 95% intervals)

Recommended protocol: P2; AT share > 2/3, CUSUM q=0.5, ρ̄=0.1, γ=10⁴, D=500, exclusion cap 0.5 by weight; T_tru: r_min=0.7, step 0.1, recovery 0.02 per epoch, B_rep=0.10; NR covers the block; R3 on; no soft evidence, no forwarding. n=31. Intervals are bootstrap 95% intervals over populations; "populations with an honest conviction" gives the count and the Wilson 95% upper bound.


## Disordered period before GST (GST = view 3000, 5000 views in all; colluders framing)

| network of the disordered period | honest AT convictions recorded: before / after GST (total) | AT accusations of honest-led views after GST (total) | max honest weight reduction (budget 0.10) | max colluder share / single-table bound (max excess) | last view with an honest node excluded (max) | QC rate after GST+D |
|---|---|---|---|---|---|---|
| iid | 0 / 0 | 0 | 0.000 [0.000, 0.000] (max 0.000) | 0.232 / 0.258 (-0.0227) | 0 | 1.000 [1.000, 1.000] |
| outage | 188 / 0 | 0 | 0.038 [0.033, 0.042] (max 0.062) | 0.239 / 0.258 (-0.0134) | 3478 | 1.000 [1.000, 1.000] |
| adv | 1424 / 17 | 0 | 0.092 [0.086, 0.096] (max 0.100) | 0.256 / 0.258 (+0.0000) | 3653 | 1.000 [1.000, 1.000] |

## Budget bound (settings of dirTtru.budget_job: P1 collector framing, ρ̄=0.01, R3 off; the budget bound itself does not depend on the protocol; B_rep = 0.10)

| evidence | max colluder share / single-table bound (max excess) | max honest weight reduction | max colluder weight reduction |
|---|---|---|---|
| failed proposer (frameable) | 0.2588 / 0.2588 (+0.00000) | 0.1000 [0.1000, 0.1000] | 0.0000 [0.0000, 0.0000] |
| AT (framing-resistant) | 0.2329 / 0.2588 (-0.02263) | 0.0000 [0.0000, 0.0000] | 0.0000 [0.0000, 0.0000] |
