# Sensitivity to cap, u_max, B_rep and r_min

One parameter changed at a time, the others at their defaults (cap 0.10, u_max 0.25, B_rep 0.10, r_min 0.7); otherwise as dirTtruV12 (formula A, γ = 300, handover rules of the paper), n = 31 (10 licensed, 12 uncertified, 9 small nodes). Bold rows are the defaults.

## Base weights: n = 31 (10 licensed, 12 uncertified, 9 small nodes; cap default 0.1; static, 500 populations per value)

Tolerable β0 = (1 − B_rep)/3. “Minimum stake”: the stake fraction of the cheapest entity set whose base share exceeds the tolerable β0 (median, 5%–95% quantiles in parentheses); without caps and with stake voting this fraction equals the tolerable β0. “Minimum licensed culprits”: any set whose base share exceeds the threshold contains at least this many licensed entities, formula ⌊(θ − u_max)/cap⌋ + 1 / minimum over 500 populations; θ = (1 − B_rep)/3, and with L_max counted (1 − B_rep − L_max)/3.

“Rejected rosters”: populations rejected by CapNorm / all populations (the caps cannot fit, i.e. n_L·cap < 1 − U); the other columns count accepted populations only.

| parameter | value | rejected rosters | tolerable β0 | uncertified share | max entity share | min entities above 1/3 | minimum stake | minimum licensed culprits: formula / measured | with L_max counted |
|---|---|---|---|---|---|---|---|---|---|
| cap | 0.08 | 92 / 500 | 0.300 | 0.250 | 0.080 | 5 | 0.129 (0.051–0.193) | 1 / 1 | 1 / 1 |
| **cap** | **0.1** | 0 / 500 | 0.300 | 0.250 | 0.100 | 4 | 0.142 (0.033–0.232) | 1 / 1 | 1 / 1 |
| cap | 0.15 | 0 / 500 | 0.300 | 0.250 | 0.150 | 3 | 0.185 (0.049–0.269) | 1 / 1 | 1 / 1 |
| cap | 0.2 | 0 / 500 | 0.300 | 0.250 | 0.200 | 2 | 0.211 (0.062–0.291) | 1 / 1 | 1 / 1 |
| u_max | 0.1 | 0 / 500 | 0.300 | 0.100 | 0.100 | 4 | 0.101 (0.030–0.162) | 3 / 3 | 2 / 2 |
| u_max | 0.15 | 0 / 500 | 0.300 | 0.150 | 0.100 | 4 | 0.116 (0.033–0.187) | 2 / 2 | 2 / 2 |
| u_max | 0.2 | 0 / 500 | 0.300 | 0.200 | 0.100 | 4 | 0.130 (0.033–0.209) | 2 / 2 | 1 / 1 |
| **u_max** | **0.25** | 0 / 500 | 0.300 | 0.250 | 0.100 | 4 | 0.142 (0.033–0.232) | 1 / 1 | 1 / 1 |
| u_max | 0.29 | 0 / 500 | 0.300 | 0.290 | 0.100 | 4 | 0.152 (0.033–0.250) | 1 / 1 | 0 / 0 |
| B_rep | 0.05 | 0 / 500 | 0.317 | 0.250 | 0.100 | 4 | 0.151 (0.033–0.245) | 1 / 1 | 1 / 1 |
| **B_rep** | **0.1** | 0 / 500 | 0.300 | 0.250 | 0.100 | 4 | 0.142 (0.033–0.232) | 1 / 1 | 1 / 1 |
| B_rep | 0.15 | 0 / 500 | 0.283 | 0.250 | 0.100 | 4 | 0.134 (0.030–0.218) | 1 / 1 | 0 / 0 |
| B_rep | 0.2 | 0 / 500 | 0.267 | 0.250 | 0.100 | 4 | 0.126 (0.028–0.206) | 1 / 1 | 0 / 0 |
## Base weights: n = 100 (20 licensed, 50 uncertified, 30 small nodes; cap default 0.05; static, 500 populations per value)

Tolerable β0 = (1 − B_rep)/3. “Minimum stake”: the stake fraction of the cheapest entity set whose base share exceeds the tolerable β0 (median, 5%–95% quantiles in parentheses); without caps and with stake voting this fraction equals the tolerable β0. “Minimum licensed culprits”: any set whose base share exceeds the threshold contains at least this many licensed entities, formula ⌊(θ − u_max)/cap⌋ + 1 / minimum over 500 populations; θ = (1 − B_rep)/3, and with L_max counted (1 − B_rep − L_max)/3.

“Rejected rosters”: populations rejected by CapNorm / all populations (the caps cannot fit, i.e. n_L·cap < 1 − U); the other columns count accepted populations only.

| parameter | value | rejected rosters | tolerable β0 | uncertified share | max entity share | min entities above 1/3 | minimum stake | minimum licensed culprits: formula / measured | with L_max counted |
|---|---|---|---|---|---|---|---|---|---|
| cap | 0.04 | 19 / 500 | 0.300 | 0.250 | 0.040 | 9 | 0.076 (0.034–0.110) | 2 / 2 | 1 / 1 |
| **cap** | **0.05** | 0 / 500 | 0.300 | 0.250 | 0.050 | 7 | 0.094 (0.032–0.136) | 2 / 2 | 1 / 1 |
| cap | 0.075 | 0 / 500 | 0.300 | 0.250 | 0.075 | 5 | 0.121 (0.043–0.173) | 1 / 1 | 1 / 1 |
| cap | 0.1 | 0 / 500 | 0.300 | 0.250 | 0.100 | 4 | 0.138 (0.049–0.196) | 1 / 1 | 1 / 1 |
| u_max | 0.1 | 0 / 500 | 0.300 | 0.100 | 0.050 | 7 | 0.064 (0.025–0.095) | 5 / 5 | 4 / 4 |
| u_max | 0.15 | 0 / 500 | 0.300 | 0.150 | 0.050 | 7 | 0.073 (0.027–0.107) | 4 / 4 | 3 / 3 |
| u_max | 0.2 | 0 / 500 | 0.300 | 0.200 | 0.050 | 7 | 0.083 (0.029–0.121) | 3 / 3 | 2 / 2 |
| **u_max** | **0.25** | 0 / 500 | 0.300 | 0.250 | 0.050 | 7 | 0.094 (0.032–0.136) | 2 / 2 | 1 / 1 |
| u_max | 0.29 | 0 / 500 | 0.300 | 0.290 | 0.050 | 7 | 0.104 (0.034–0.150) | 1 / 1 | 0 / 0 |
| B_rep | 0.05 | 0 / 500 | 0.317 | 0.250 | 0.050 | 7 | 0.099 (0.034–0.143) | 2 / 2 | 1 / 1 |
| **B_rep** | **0.1** | 0 / 500 | 0.300 | 0.250 | 0.050 | 7 | 0.094 (0.032–0.136) | 2 / 2 | 1 / 1 |
| B_rep | 0.15 | 0 / 500 | 0.283 | 0.250 | 0.050 | 7 | 0.089 (0.031–0.128) | 1 / 1 | 0 / 0 |
| B_rep | 0.2 | 0 / 500 | 0.267 | 0.250 | 0.050 | 7 | 0.083 (0.029–0.121) | 1 / 1 | 0 / 0 |

## Protocol level (per cell: silent and framing 2 × 50 populations, disordered period 2 × 25, budget 2 × 50)

Silent: colluders are silent leaders, base share about 0.2 / 0.25, no lateness, 2000 views; “final share / base share” is the ratio of the colluder voting share in the last three tables to their base share (median). Disordered period: GST at view 3000 (of 5000), adversarial scheduling and regional failures pooled; “max excess” = max colluder share − β0/(1 − B_rep), ≤ 0 means no excess. Budget: max colluder share minus the bound under frameable evidence (failed proposal) (mean / max), and the max honest weight reduction under AT. Framing: 30% late, colluders misreport NR and withhold votes. “Rejected rosters” is the number of runs rejected by CapNorm / all runs in each part; the other columns count accepted runs only.

| parameter | value | rejected rosters | silent: colluders convicted | silent: final share / base share | silent: commit fraction | disordered: max honest reduction / B_rep | disordered: max excess | disordered: commit fraction after GST | budget: frameable evidence, share − bound (mean / max) | budget: AT max honest reduction | framing 30%: honest convictions / thousand views (95% upper bound) | framing 30%: max honest reduction |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap | 0.08 | 56 / 350 | 1.000 | 0.762 | 0.972 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.030) | 0.0000 |
| **cap** | **0.1** | 0 / 350 | 0.996 | 0.761 | 0.970 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| cap | 0.15 | 0 / 350 | 0.998 | 0.766 | 0.970 | 0.100 / 0.10 | +0.0000 | 0.975 | +0.0000 / +0.0000 | 0.000 | 0.013 (≤ 0.049) | 0.0055 |
| cap | 0.2 | 0 / 350 | 0.999 | 0.768 | 0.970 | 0.100 / 0.10 | +0.0000 | 0.998 | +0.0000 / +0.0000 | 0.000 | 0.047 (≤ 0.098) | 0.0164 |
| u_max | 0.1 | 0 / 350 | 0.982 | 0.760 | 0.974 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.020 (≤ 0.060) | 0.0081 |
| u_max | 0.15 | 0 / 350 | 0.995 | 0.761 | 0.972 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.007 (≤ 0.038) | 0.0004 |
| u_max | 0.2 | 0 / 350 | 0.992 | 0.762 | 0.970 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.007 (≤ 0.038) | 0.0000 |
| **u_max** | **0.25** | 0 / 350 | 0.996 | 0.761 | 0.970 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| u_max | 0.29 | 0 / 350 | 0.995 | 0.761 | 0.969 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| B_rep | 0.05 | 0 / 350 | 0.996 | 0.845 | 0.970 | 0.050 / 0.05 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| **B_rep** | **0.1** | 0 / 350 | 0.996 | 0.761 | 0.970 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| B_rep | 0.15 | 0 / 350 | 0.996 | 0.761 | 0.970 | 0.150 / 0.15 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| B_rep | 0.2 | 0 / 350 | 0.996 | 0.761 | 0.970 | 0.154 / 0.20 | -0.0148 | 1.000 | -0.0076 / -0.0007 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| r_min | 0.5 | 0 / 350 | 0.996 | 0.713 | 0.970 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| r_min | 0.6 | 0 / 350 | 0.996 | 0.713 | 0.970 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| **r_min** | **0.7** | 0 / 350 | 0.996 | 0.761 | 0.970 | 0.100 / 0.10 | +0.0000 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| r_min | 0.8 | 0 / 350 | 0.996 | 0.844 | 0.970 | 0.093 / 0.10 | -0.0018 | 1.000 | +0.0000 / +0.0000 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
| r_min | 0.9 | 0 / 350 | 0.996 | 0.924 | 0.970 | 0.057 / 0.10 | -0.0113 | 1.000 | -0.0081 / -0.0062 | 0.000 | 0.000 (≤ 0.025) | 0.0000 |
