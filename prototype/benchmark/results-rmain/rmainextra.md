## honest convictions: runs with at least one, convicted members, per scenario and rule
P10           trust2 runs 10 convictions 1 in 1 runs; members 1; max per run 1; cut max 0.32%; leads 12102
P20           failed runs 10 convictions 105 in 10 runs; members 105; max per run 15; cut max 4.84%; leads 2569
S2            trust2 runs 10 convictions 1 in 1 runs; members 1; max per run 1; cut max 0.32%; leads 12228
S5            failed runs 10 convictions 3 in 3 runs; members 3; max per run 1; cut max 0.32%; leads 8356
S5            trust2 runs 10 convictions 1 in 1 runs; members 1; max per run 1; cut max 0.31%; leads 8307
S10           failed runs 10 convictions 11 in 8 runs; members 11; max per run 2; cut max 0.65%; leads 5847
S10           trust2 runs 10 convictions 6 in 4 runs; members 6; max per run 2; cut max 0.65%; leads 5696
S20           failed runs 10 convictions 21 in 10 runs; members 21; max per run 4; cut max 1.29%; leads 3821
S20           trust2 runs 10 convictions 20 in 9 runs; members 20; max per run 3; cut max 0.97%; leads 3834
B20           failed runs 10 convictions 10 in 7 runs; members 10; max per run 2; cut max 0.65%; leads 6423
Q2            failed runs 10 convictions 12 in 3 runs; members 12; max per run 8; cut max 2.58%; leads 9525
framers-next  failed runs 10 convictions 90 in 10 runs; members 90; max per run 12; cut max 3.87%; leads 2535
framers-all   failed runs 10 convictions 39 in 10 runs; members 39; max per run 6; cut max 1.94%; leads 1824
framers-all   trust2 runs 10 convictions 4 in 3 runs; members 4; max per run 2; cut max 0.65%; leads 1798

## byzantine members: restricted share (aptos: member-epochs at failed weight; others: exclusions)
silent-next   aptos  byzantine member-epochs at failed weight: median 80.3% [76.9, 84.0]
silent-next   failed exclusions of byzantine members per run: median 6.0 [5, 6], total 59
silent-next   trust2 exclusions of byzantine members per run: median 6.0 [6, 6], total 60
silent-all    aptos  byzantine member-epochs at failed weight: median 80.6% [77.0, 86.1]
silent-all    failed exclusions of byzantine members per run: median 6.0 [6, 7], total 61
silent-all    trust2 exclusions of byzantine members per run: median 6.0 [6, 7], total 62
framers-next  aptos  byzantine member-epochs at failed weight: median 68.1% [51.4, 81.9]
framers-next  failed exclusions of byzantine members per run: median 3.0 [0, 5], total 28
framers-next  trust2 exclusions of byzantine members per run: median 0.0 [0, 0], total 0
framers-all   aptos  byzantine member-epochs at failed weight: median 68.8% [48.6, 77.3]
framers-all   failed exclusions of byzantine members per run: median 2.0 [0, 3], total 14
framers-all   trust2 exclusions of byzantine members per run: median 0.0 [0, 1], total 2

## totals of the trust2 and failed arms by model (part A)
P failed runs 40 honest leads 46962 accusations 38 convictions 105
P trust2 runs 40 honest leads 47094 accusations 31 convictions 1
S failed runs 40 honest leads 29675 accusations 2069 convictions 35
S trust2 runs 40 honest leads 30065 accusations 2046 convictions 28
B failed runs 40 honest leads 47850 accusations 133 convictions 10
B trust2 runs 40 honest leads 47788 accusations 137 convictions 0
Q failed runs 40 honest leads 44602 accusations 1 convictions 12
Q trust2 runs 40 honest leads 43806 accusations 5 convictions 0

## throughput and timeouts per run (part A, trust2): committed tps median, runs without commits
P2    trust2 e2e tps median 9990 [9928, 9993]; runs without a latency 0; ledger conflicts 0
P5    trust2 e2e tps median 9994 [9989, 9999]; runs without a latency 0; ledger conflicts 0
P10   trust2 e2e tps median 9975 [9871, 10127]; runs without a latency 0; ledger conflicts 0
P20   trust2 e2e tps median 5856 [5179, 6713]; runs without a latency 0; ledger conflicts 0
S2    trust2 e2e tps median 9986 [9966, 10002]; runs without a latency 0; ledger conflicts 0
S5    trust2 e2e tps median 9978 [9814, 10005]; runs without a latency 0; ledger conflicts 0
S10   trust2 e2e tps median 9904 [9544, 10003]; runs without a latency 0; ledger conflicts 0
S20   trust2 e2e tps median 9514 [8691, 9792]; runs without a latency 0; ledger conflicts 0
B2    trust2 e2e tps median 9986 [9857, 9995]; runs without a latency 0; ledger conflicts 0
B5    trust2 e2e tps median 9840 [9734, 9969]; runs without a latency 0; ledger conflicts 0
B10   trust2 e2e tps median 9672 [9230, 9926]; runs without a latency 0; ledger conflicts 0
B20   trust2 e2e tps median 9267 [9016, 9551]; runs without a latency 0; ledger conflicts 0
Q0.5  trust2 e2e tps median 9991 [9988, 9994]; runs without a latency 0; ledger conflicts 0
Q1    trust2 e2e tps median 9990 [9983, 9996]; runs without a latency 0; ledger conflicts 0
Q2    trust2 e2e tps median 7150 [3556, 9994]; runs without a latency 0; ledger conflicts 0
Q3    none   e2e tps median 0 [0, 9807]; runs without a latency 6; ledger conflicts 0
Q3    aptos  e2e tps median 3596 [0, 9644]; runs without a latency 2; ledger conflicts 0
Q3    failed e2e tps median 0 [0, 8833]; runs without a latency 8; ledger conflicts 0
Q3    trust2 e2e tps median 117 [0, 9689]; runs without a latency 4; ledger conflicts 0

## ledger conflicts over all runs: 0.0 ; runs 930 ; blocks [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

## selection set: silent runs, M1 and rounds/s medians by threshold, blocks 1-5 and 6-10
ln 10^2  blocks 1-5: M1 45.5 rounds/s 6.4 M5 100 honest convictions 0
ln 10^2  blocks 6-10: M1 45.8 rounds/s 6.4 M5 138 honest convictions 0
ln 300   blocks 1-5: M1 55.5 rounds/s 6.0 M5 123 honest convictions 0
ln 300   blocks 6-10: M1 52.8 rounds/s 6.1 M5 149 honest convictions 0
ln 10^3  blocks 1-5: M1 71.0 rounds/s 5.5 M5 158 honest convictions 0
ln 10^3  blocks 6-10: M1 75.1 rounds/s 5.4 M5 217 honest convictions 0
ln 10^4  blocks 1-5: M1 87.1 rounds/s 5.1 M5 241 honest convictions 0
ln 10^4  blocks 6-10: M1 74.7 rounds/s 5.4 M5 241 honest convictions 0

## paired comparisons of the thresholds with silent leaders (against ln 300)

### silent leaders: thresholds against ln 300

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| ln 10^2 against ln 300 | M1 | 10 | -18.5% | [-22.6%, -11.6%] | 0 (10) | 0.002 | 0.018 | no |
| ln 10^2 against ln 300 | M2 | 10 | -10.2% | [-15.0%, -4.2%] | 0 (10) | 0.002 | 0.018 | no |
| ln 10^2 against ln 300 | rounds/s | 10 | +7.5% | [+3.3%, +9.8%] | 55 (10) | 0.002 | 0.018 | yes |
| ln 10^3 against ln 300 | M1 | 10 | +29.6% | [+21.6%, +35.8%] | 55 (10) | 0.002 | 0.018 | no |
| ln 10^3 against ln 300 | M2 | 10 | +11.7% | [+6.9%, +14.4%] | 55 (10) | 0.002 | 0.018 | yes |
| ln 10^3 against ln 300 | rounds/s | 10 | -9.0% | [-10.3%, -5.9%] | 0 (10) | 0.002 | 0.018 | yes |
| ln 10^4 against ln 300 | M1 | 10 | +47.2% | [+38.5%, +60.0%] | 55 (10) | 0.002 | 0.018 | no |
| ln 10^4 against ln 300 | M2 | 10 | +19.2% | [+15.5%, +25.3%] | 55 (10) | 0.002 | 0.018 | no |
| ln 10^4 against ln 300 | rounds/s | 10 | -13.2% | [-16.1%, -10.6%] | 0 (10) | 0.002 | 0.018 | no |

### silent leaders, votes to the next leader: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | -71.3% | [-71.8%, -69.2%] | 0 (10) | 0.002 | 0.018 | no |
| trust2 against none | M2 | 10 | -40.5% | [-43.0%, -35.7%] | 0 (10) | 0.002 | 0.018 | no |
| trust2 against none | rounds/s | 10 | +75.4% | [+70.6%, +80.6%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | M1 | 10 | +49.6% | [+42.3%, +60.1%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | M2 | 10 | +18.6% | [+10.1%, +23.6%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | rounds/s | 10 | -10.9% | [-11.8%, -9.0%] | 0 (10) | 0.002 | 0.018 | yes |
| trust2 against failed | M1 | 10 | -0.1% | [-1.6%, +0.1%] | 10 (8) | 0.312 | 0.500 | yes |
| trust2 against failed | M2 | 10 | -0.1% | [-0.9%, +0.0%] | 5 (8) | 0.078 | 0.234 | yes |
| trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +1.8%] | 9 (4) | 0.250 | 0.500 | yes |

### silent leaders, votes to all: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | -71.1% | [-72.9%, -70.7%] | 0 (10) | 0.002 | 0.018 | no |
| trust2 against none | M2 | 10 | -39.7% | [-42.2%, -37.6%] | 0 (10) | 0.002 | 0.018 | no |
| trust2 against none | rounds/s | 10 | +49.5% | [+44.0%, +50.0%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | M1 | 10 | +42.0% | [+26.8%, +55.0%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | M2 | 10 | +6.5% | [+3.3%, +14.7%] | 55 (10) | 0.002 | 0.018 | yes |
| trust2 against aptos | rounds/s | 10 | -5.3% | [-6.6%, -4.7%] | 0 (10) | 0.002 | 0.018 | yes |
| trust2 against failed | M1 | 10 | -0.0% | [-0.4%, +0.1%] | 12 (8) | 0.461 | 1.000 | yes |
| trust2 against failed | M2 | 10 | -0.1% | [-0.4%, +0.0%] | 11 (7) | 0.688 | 1.000 | yes |
| trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 5 (3) | 0.500 | 1.000 | yes |

### framers, votes to the next leader: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | +6.7% | [-1.7%, +9.4%] | 44 (10) | 0.105 | 0.738 | yes |
| trust2 against none | M2 | 10 | +22.0% | [+3.4%, +41.5%] | 48 (10) | 0.037 | 0.297 | no |
| trust2 against none | rounds/s | 10 | -5.9% | [-6.7%, +0.6%] | 18 (10) | 0.357 | 1.000 | yes |
| trust2 against aptos | M1 | 10 | +1.3% | [-3.3%, +7.9%] | 34 (10) | 0.557 | 1.000 | yes |
| trust2 against aptos | M2 | 10 | +13.8% | [-8.5%, +37.9%] | 42 (10) | 0.160 | 0.961 | no |
| trust2 against aptos | rounds/s | 10 | -2.9% | [-6.3%, +6.5%] | 23 (9) | 0.992 | 1.000 | yes |
| trust2 against failed | M1 | 10 | -0.8% | [-2.0%, +8.0%] | 28 (10) | 1.000 | 1.000 | yes |
| trust2 against failed | M2 | 10 | +40.7% | [+15.1%, +78.4%] | 52 (10) | 0.010 | 0.088 | no |
| trust2 against failed | rounds/s | 10 | +0.0% | [-6.3%, +3.3%] | 11 (7) | 0.656 | 1.000 | yes |

### framers, votes to all: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | +4.1% | [-4.1%, +7.9%] | 35 (10) | 0.492 | 1.000 | yes |
| trust2 against none | M2 | 10 | -9.6% | [-20.2%, +8.0%] | 20 (10) | 0.492 | 1.000 | no |
| trust2 against none | rounds/s | 10 | +0.0% | [-6.7%, +7.1%] | 26 (8) | 0.250 | 1.000 | yes |
| trust2 against aptos | M1 | 10 | +5.0% | [+1.8%, +8.9%] | 48 (10) | 0.037 | 0.334 | yes |
| trust2 against aptos | M2 | 10 | -6.6% | [-17.5%, +10.2%] | 22 (10) | 0.625 | 1.000 | no |
| trust2 against aptos | rounds/s | 10 | +0.0% | [-6.7%, +0.0%] | 5 (5) | 0.750 | 1.000 | yes |
| trust2 against failed | M1 | 10 | -3.6% | [-5.0%, +5.9%] | 29 (10) | 0.922 | 1.000 | yes |
| trust2 against failed | M2 | 10 | -2.8% | [-20.6%, +10.6%] | 23 (10) | 0.695 | 1.000 | no |
| trust2 against failed | rounds/s | 10 | +3.6% | [+0.0%, +7.1%] | 20 (6) | 0.062 | 0.500 | yes |

### late, votes to all: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | +7.0% | [-4.2%, +11.4%] | 34 (10) | 0.557 | 1.000 | yes |
| trust2 against none | M2 | 10 | +2.3% | [-5.1%, +8.3%] | 32 (10) | 0.695 | 1.000 | yes |
| trust2 against none | rounds/s | 10 | +0.0% | [-3.5%, +1.9%] | 17 (8) | 0.922 | 1.000 | yes |
| trust2 against aptos | M1 | 10 | +9.7% | [-11.2%, +16.1%] | 36 (10) | 0.432 | 1.000 | no |
| trust2 against aptos | M2 | 10 | +1.5% | [-3.5%, +7.1%] | 32 (10) | 0.695 | 1.000 | yes |
| trust2 against aptos | rounds/s | 10 | -1.7% | [-5.2%, +3.6%] | 24 (10) | 0.752 | 1.000 | yes |
| trust2 against failed | M1 | 10 | -5.6% | [-10.8%, +13.3%] | 26 (10) | 0.922 | 1.000 | yes |
| trust2 against failed | M2 | 10 | -3.9% | [-8.6%, +5.3%] | 21 (10) | 0.557 | 1.000 | yes |
| trust2 against failed | rounds/s | 10 | +1.9% | [-2.5%, +3.7%] | 26 (9) | 0.711 | 1.000 | yes |
