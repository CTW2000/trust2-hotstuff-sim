## honest convictions: runs with at least one, convicted members, per scenario and rule
P20           failed runs 10 convictions 95 in 10 runs; members 95; max per run 15; cut max 4.84%; leads 2503
S2            trust2 runs 10 convictions 1 in 1 runs; members 1; max per run 1; cut max 0.32%; leads 11722
S5            failed runs 10 convictions 2 in 2 runs; members 2; max per run 1; cut max 0.32%; leads 8422
S5            trust2 runs 10 convictions 6 in 5 runs; members 6; max per run 2; cut max 0.65%; leads 8469
S10           failed runs 10 convictions 5 in 5 runs; members 5; max per run 1; cut max 0.32%; leads 5951
S10           trust2 runs 10 convictions 3 in 3 runs; members 3; max per run 1; cut max 0.32%; leads 5977
S20           failed runs 10 convictions 33 in 10 runs; members 33; max per run 5; cut max 1.61%; leads 3806
S20           trust2 runs 10 convictions 27 in 10 runs; members 27; max per run 4; cut max 1.29%; leads 3784
B20           failed runs 10 convictions 7 in 6 runs; members 7; max per run 2; cut max 0.65%; leads 6498
Q2            failed runs 10 convictions 14 in 5 runs; members 14; max per run 5; cut max 1.61%; leads 9636
Q3            failed runs 10 convictions 17 in 3 runs; members 17; max per run 8; cut max 2.58%; leads 2284
late-all      trust2 runs 10 convictions 1 in 1 runs; members 1; max per run 1; cut max 0.32%; leads 10039
framers-next  failed runs 10 convictions 98 in 10 runs; members 98; max per run 13; cut max 4.19%; leads 2460
framers-all   failed runs 10 convictions 35 in 10 runs; members 35; max per run 6; cut max 1.94%; leads 1779
framers-all   trust2 runs 10 convictions 4 in 4 runs; members 4; max per run 1; cut max 0.32%; leads 1820

## byzantine members: restricted share (aptos: member-epochs at failed weight; others: exclusions)
silent-next   aptos  byzantine member-epochs at failed weight: median 80.1% [76.9, 84.0]
silent-next   failed exclusions of byzantine members per run: median 6.0 [5, 6], total 59
silent-next   trust2 exclusions of byzantine members per run: median 6.0 [6, 6], total 60
silent-all    aptos  byzantine member-epochs at failed weight: median 80.5% [77.0, 85.9]
silent-all    failed exclusions of byzantine members per run: median 6.0 [6, 7], total 61
silent-all    trust2 exclusions of byzantine members per run: median 6.0 [6, 7], total 63
framers-next  aptos  byzantine member-epochs at failed weight: median 68.6% [53.6, 78.3]
framers-next  failed exclusions of byzantine members per run: median 2.0 [0, 4], total 22
framers-next  trust2 exclusions of byzantine members per run: median 0.0 [0, 0], total 0
framers-all   aptos  byzantine member-epochs at failed weight: median 62.1% [45.5, 77.3]
framers-all   failed exclusions of byzantine members per run: median 0.5 [0, 2], total 7
framers-all   trust2 exclusions of byzantine members per run: median 0.0 [0, 1], total 1

## totals of the trust2 and failed arms by model (part A)
P failed runs 40 honest leads 46905 accusations 29 convictions 95
P trust2 runs 40 honest leads 47330 accusations 24 convictions 0
S failed runs 40 honest leads 30302 accusations 2011 convictions 40
S trust2 runs 40 honest leads 29952 accusations 2054 convictions 37
B failed runs 40 honest leads 47781 accusations 148 convictions 7
B trust2 runs 40 honest leads 47884 accusations 138 convictions 0
Q failed runs 40 honest leads 44711 accusations 1 convictions 31
Q trust2 runs 40 honest leads 41757 accusations 2 convictions 0

## throughput and timeouts per run (part A, trust2): committed tps median, runs without commits
P2    trust2 e2e tps median 9991 [9986, 9992]; runs without a latency 0; ledger conflicts 0
P5    trust2 e2e tps median 9990 [9987, 9996]; runs without a latency 0; ledger conflicts 0
P10   trust2 e2e tps median 9982 [9911, 10009]; runs without a latency 0; ledger conflicts 0
P20   trust2 e2e tps median 5744 [4417, 7811]; runs without a latency 0; ledger conflicts 0
S2    trust2 e2e tps median 9988 [9970, 10019]; runs without a latency 0; ledger conflicts 0
S5    trust2 e2e tps median 9968 [9773, 10068]; runs without a latency 0; ledger conflicts 0
S10   trust2 e2e tps median 9864 [9464, 10070]; runs without a latency 0; ledger conflicts 0
S20   trust2 e2e tps median 9376 [8910, 9620]; runs without a latency 0; ledger conflicts 0
B2    trust2 e2e tps median 9982 [9863, 9990]; runs without a latency 0; ledger conflicts 0
B5    trust2 e2e tps median 9904 [9495, 9970]; runs without a latency 0; ledger conflicts 0
B10   trust2 e2e tps median 9698 [9451, 9871]; runs without a latency 0; ledger conflicts 0
B20   trust2 e2e tps median 9358 [8895, 9813]; runs without a latency 0; ledger conflicts 0
Q0.5  trust2 e2e tps median 9992 [9989, 9995]; runs without a latency 0; ledger conflicts 0
Q1    trust2 e2e tps median 9990 [9967, 9997]; runs without a latency 0; ledger conflicts 0
Q2    trust2 e2e tps median 6668 [4258, 9065]; runs without a latency 0; ledger conflicts 0
Q3    none   e2e tps median 0 [0, 1202]; runs without a latency 8; ledger conflicts 0
Q3    aptos  e2e tps median 0 [0, 344]; runs without a latency 8; ledger conflicts 0
Q3    failed e2e tps median 0 [0, 9715]; runs without a latency 6; ledger conflicts 0
Q3    trust2 e2e tps median 304 [0, 9389]; runs without a latency 5; ledger conflicts 0

## ledger conflicts over all runs: 0.0 ; runs 930 ; blocks [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

## selection set: silent runs, M1 and rounds/s medians by threshold, blocks 1-5 and 6-10
ln 10^2  blocks 1-5: M1 45.6 rounds/s 6.4 M5 100 honest convictions 0
ln 10^2  blocks 6-10: M1 45.6 rounds/s 6.4 M5 138 honest convictions 0
ln 300   blocks 1-5: M1 55.9 rounds/s 5.9 M5 123 honest convictions 0
ln 300   blocks 6-10: M1 53.0 rounds/s 6.1 M5 149 honest convictions 0
ln 10^3  blocks 1-5: M1 70.8 rounds/s 5.5 M5 158 honest convictions 0
ln 10^3  blocks 6-10: M1 75.2 rounds/s 5.4 M5 217 honest convictions 0
ln 10^4  blocks 1-5: M1 87.1 rounds/s 5.1 M5 241 honest convictions 0
ln 10^4  blocks 6-10: M1 74.7 rounds/s 5.4 M5 241 honest convictions 0

## paired comparisons of the thresholds with silent leaders (against ln 300)

### silent leaders: thresholds against ln 300

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| ln 10^2 against ln 300 | M1 | 10 | -17.9% | [-21.3%, -11.7%] | 0 (10) | 0.002 | 0.018 | no |
| ln 10^2 against ln 300 | M2 | 10 | -10.3% | [-14.1%, -4.0%] | 0 (10) | 0.002 | 0.018 | yes |
| ln 10^2 against ln 300 | rounds/s | 10 | +6.8% | [+3.3%, +8.5%] | 55 (10) | 0.002 | 0.018 | yes |
| ln 10^3 against ln 300 | M1 | 10 | +29.1% | [+22.4%, +34.9%] | 55 (10) | 0.002 | 0.018 | no |
| ln 10^3 against ln 300 | M2 | 10 | +12.2% | [+6.7%, +14.1%] | 55 (10) | 0.002 | 0.018 | yes |
| ln 10^3 against ln 300 | rounds/s | 10 | -8.5% | [-10.3%, -7.4%] | 0 (10) | 0.002 | 0.018 | yes |
| ln 10^4 against ln 300 | M1 | 10 | +47.3% | [+38.7%, +59.2%] | 55 (10) | 0.002 | 0.018 | no |
| ln 10^4 against ln 300 | M2 | 10 | +19.2% | [+15.2%, +25.6%] | 55 (10) | 0.002 | 0.018 | no |
| ln 10^4 against ln 300 | rounds/s | 10 | -12.5% | [-16.1%, -10.6%] | 0 (10) | 0.002 | 0.018 | no |

### silent leaders, votes to the next leader: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | -71.2% | [-71.8%, -69.0%] | 0 (10) | 0.002 | 0.018 | no |
| trust2 against none | M2 | 10 | -40.3% | [-42.9%, -36.6%] | 0 (10) | 0.002 | 0.018 | no |
| trust2 against none | rounds/s | 10 | +75.4% | [+69.6%, +81.8%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | M1 | 10 | +50.1% | [+42.4%, +59.8%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | M2 | 10 | +18.7% | [+8.7%, +23.6%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | rounds/s | 10 | -10.9% | [-11.9%, -9.0%] | 0 (10) | 0.002 | 0.018 | yes |
| trust2 against failed | M1 | 10 | +0.0% | [-0.4%, +0.2%] | 16 (8) | 0.844 | 1.000 | yes |
| trust2 against failed | M2 | 10 | +0.2% | [-0.3%, +0.4%] | 29 (10) | 0.922 | 1.000 | yes |
| trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 5 (3) | 0.500 | 1.000 | yes |

### silent leaders, votes to all: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | -71.0% | [-73.0%, -70.6%] | 0 (10) | 0.002 | 0.018 | no |
| trust2 against none | M2 | 10 | -39.7% | [-42.1%, -37.6%] | 0 (10) | 0.002 | 0.018 | no |
| trust2 against none | rounds/s | 10 | +49.5% | [+44.0%, +51.1%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | M1 | 10 | +41.7% | [+28.4%, +54.7%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | M2 | 10 | +6.1% | [+2.6%, +15.0%] | 55 (10) | 0.002 | 0.018 | no |
| trust2 against aptos | rounds/s | 10 | -5.3% | [-6.5%, -4.1%] | 0 (10) | 0.002 | 0.018 | yes |
| trust2 against failed | M1 | 10 | -0.1% | [-0.5%, +0.0%] | 6 (7) | 0.219 | 0.656 | yes |
| trust2 against failed | M2 | 10 | +0.0% | [-0.6%, +0.4%] | 13 (7) | 0.938 | 0.938 | yes |
| trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +0.7%] | 6 (3) | 0.250 | 0.656 | yes |

### framers, votes to the next leader: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | -3.6% | [-5.8%, -2.1%] | 16 (10) | 0.275 | 1.000 | yes |
| trust2 against none | M2 | 10 | +3.9% | [-16.8%, +19.9%] | 31 (10) | 0.770 | 1.000 | no |
| trust2 against none | rounds/s | 10 | +0.0% | [+0.0%, +6.2%] | 7 (4) | 0.625 | 1.000 | yes |
| trust2 against aptos | M1 | 10 | -3.1% | [-6.6%, +0.2%] | 12 (10) | 0.131 | 1.000 | yes |
| trust2 against aptos | M2 | 10 | +2.7% | [-14.8%, +7.3%] | 22 (10) | 0.625 | 1.000 | yes |
| trust2 against aptos | rounds/s | 10 | +3.1% | [+0.0%, +6.7%] | 24 (7) | 0.094 | 0.844 | yes |
| trust2 against failed | M1 | 10 | -0.3% | [-4.5%, +3.1%] | 19 (9) | 0.734 | 1.000 | yes |
| trust2 against failed | M2 | 10 | +14.1% | [-16.8%, +25.2%] | 35 (10) | 0.492 | 1.000 | no |
| trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 7 (4) | 0.500 | 1.000 | yes |

### framers, votes to all: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | -0.1% | [-6.1%, +4.0%] | 25 (10) | 0.846 | 1.000 | yes |
| trust2 against none | M2 | 10 | -7.6% | [-17.4%, +22.4%] | 29 (10) | 0.922 | 1.000 | no |
| trust2 against none | rounds/s | 10 | +0.0% | [+0.0%, +7.1%] | 15 (6) | 0.438 | 1.000 | yes |
| trust2 against aptos | M1 | 10 | +0.1% | [-4.5%, +3.5%] | 30 (10) | 0.846 | 1.000 | yes |
| trust2 against aptos | M2 | 10 | +5.6% | [-16.5%, +25.6%] | 35 (10) | 0.492 | 1.000 | no |
| trust2 against aptos | rounds/s | 10 | +0.0% | [-3.6%, +7.1%] | 22 (7) | 0.172 | 1.000 | yes |
| trust2 against failed | M1 | 10 | +0.6% | [-4.4%, +6.1%] | 31 (10) | 0.770 | 1.000 | yes |
| trust2 against failed | M2 | 10 | -3.1% | [-21.4%, +25.8%] | 30 (10) | 0.846 | 1.000 | no |
| trust2 against failed | rounds/s | 10 | +3.6% | [-7.1%, +7.1%] | 30 (9) | 0.395 | 1.000 | yes |

### late, votes to all: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| trust2 against none | M1 | 10 | -7.3% | [-14.5%, +18.9%] | 26 (10) | 0.922 | 1.000 | no |
| trust2 against none | M2 | 10 | -6.0% | [-10.4%, +1.7%] | 18 (10) | 0.375 | 1.000 | yes |
| trust2 against none | rounds/s | 10 | +5.6% | [-1.8%, +7.4%] | 27 (9) | 0.652 | 1.000 | yes |
| trust2 against aptos | M1 | 10 | -3.3% | [-14.6%, +19.5%] | 29 (10) | 0.922 | 1.000 | no |
| trust2 against aptos | M2 | 10 | -3.4% | [-7.4%, +14.6%] | 32 (10) | 0.695 | 1.000 | yes |
| trust2 against aptos | rounds/s | 10 | +0.9% | [-4.6%, +5.6%] | 25 (9) | 0.820 | 1.000 | yes |
| trust2 against failed | M1 | 10 | -4.3% | [-18.0%, +12.5%] | 26 (10) | 0.922 | 1.000 | no |
| trust2 against failed | M2 | 10 | +3.1% | [-12.5%, +15.3%] | 31 (10) | 0.770 | 1.000 | no |
| trust2 against failed | rounds/s | 10 | +0.9% | [-6.7%, +9.3%] | 20 (8) | 0.844 | 1.000 | yes |
