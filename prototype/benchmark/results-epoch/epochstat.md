# The epoch length (DESIGN.md 15.56): 112 runs, blocks [1, 2, 3, 4, 5, 6, 7, 8]

Median [min, max] over the runs of an arm.

## 10% late messages


### The baseline, and Trust 2.0 by epoch length (e0: a single epoch)

| arm | runs | rounds/s | timed-out rounds per 1000 | end-to-end ms | stalls | stalls next to a handover | handovers | per handover |
|---|---|---|---|---|---|---|---|---|
| baseline | 8 | 6.5 [6.4, 6.9] | 69.8 [50.1, 78.3] | 556 [489, 581] | 36 [26, 38] | 8 [6, 13] | 0 [0, 0] | - |
| e25 | 8 | 6.3 [5.9, 6.6] | 76.3 [61.2, 101.0] | 612 [526, 671] | 38 [28, 47] | 10 [6, 18] | 48 [45, 51] | 0.22 [0.12, 0.37] |
| e50 | 8 | 6.5 [6.3, 6.8] | 74.7 [59.2, 81.6] | 566 [517, 631] | 35 [27, 38] | 4 [2, 7] | 25 [24, 26] | 0.18 [0.08, 0.29] |
| e100 | 8 | 6.5 [6.2, 6.7] | 70.7 [57.4, 80.4] | 568 [521, 610] | 36 [30, 41] | 2 [0, 5] | 13 [12, 13] | 0.15 [0.00, 0.38] |
| e400 | 8 | 6.5 [6.2, 6.8] | 67.8 [53.8, 84.2] | 548 [493, 612] | 32 [27, 42] | 0 [0, 2] | 4 [3, 4] | 0.12 [0.00, 0.50] |
| e0 | 8 | 6.6 [6.5, 6.7] | 62.1 [55.4, 73.5] | 548 [510, 574] | 32 [29, 36] | 7 [5, 11] | 0 [0, 0] | - |

### Trust 2.0 against the baseline

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| e25 against the baseline | end-to-end latency | 8 | +14.4% | [+2.4%, +20.9%] | 32 (8) | 0.055 | 0.766 | no |
| e25 against the baseline | rounds/s | 8 | -4.5% | [-9.0%, -0.0%] | 3 (8) | 0.039 | 0.586 | yes |
| e25 against the baseline | timed-out rounds per 1000 | 8 | +16.0% | [-4.3%, +49.5%] | 28 (8) | 0.195 | 1.000 | no |
| e50 against the baseline | end-to-end latency | 8 | +2.1% | [-0.8%, +7.4%] | 27 (8) | 0.250 | 1.000 | yes |
| e50 against the baseline | rounds/s | 8 | +0.0% | [-3.1%, +0.7%] | 3 (5) | 0.312 | 1.000 | yes |
| e50 against the baseline | timed-out rounds per 1000 | 8 | +5.3% | [-3.9%, +14.8%] | 26 (8) | 0.312 | 1.000 | yes |
| e100 against the baseline | end-to-end latency | 8 | +2.8% | [+0.3%, +7.6%] | 32 (8) | 0.055 | 0.766 | yes |
| e100 against the baseline | rounds/s | 8 | -2.2% | [-3.8%, +0.0%] | 2 (6) | 0.094 | 1.000 | yes |
| e100 against the baseline | timed-out rounds per 1000 | 8 | +0.6% | [-2.2%, +8.5%] | 25 (8) | 0.383 | 1.000 | yes |
| e400 against the baseline | end-to-end latency | 8 | -2.5% | [-5.8%, +4.8%] | 14 (7) | 1.000 | 1.000 | yes |
| e400 against the baseline | rounds/s | 8 | -0.7% | [-3.8%, +2.3%] | 10 (7) | 0.578 | 1.000 | yes |
| e400 against the baseline | timed-out rounds per 1000 | 8 | -3.3% | [-13.1%, +14.2%] | 18 (8) | 1.000 | 1.000 | yes |
| e0 against the baseline | end-to-end latency | 8 | +0.2% | [-5.5%, +1.7%] | 17 (8) | 0.945 | 1.000 | yes |
| e0 against the baseline | rounds/s | 8 | +0.0% | [-1.5%, +3.1%] | 10 (5) | 0.562 | 1.000 | yes |
| e0 against the baseline | timed-out rounds per 1000 | 8 | -8.0% | [-15.4%, -1.2%] | 9 (8) | 0.250 | 1.000 | no |

### Trust 2.0 with handovers against a single epoch

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| e25 against e0 | end-to-end latency | 8 | +11.7% | [+1.5%, +21.3%] | 33 (8) | 0.039 | 0.352 | no |
| e25 against e0 | rounds/s | 8 | -6.0% | [-6.9%, -1.5%] | 1 (7) | 0.031 | 0.312 | yes |
| e25 against e0 | timed-out rounds per 1000 | 8 | +28.1% | [+4.8%, +44.2%] | 33 (8) | 0.039 | 0.352 | no |
| e50 against e0 | end-to-end latency | 8 | +3.8% | [+1.7%, +5.0%] | 29 (8) | 0.148 | 0.891 | yes |
| e50 against e0 | rounds/s | 8 | -2.3% | [-4.5%, +0.0%] | 5 (6) | 0.281 | 1.000 | yes |
| e50 against e0 | timed-out rounds per 1000 | 8 | +15.2% | [+3.8%, +27.7%] | 35 (8) | 0.016 | 0.188 | no |
| e100 against e0 | end-to-end latency | 8 | +5.2% | [-0.3%, +8.8%] | 28 (8) | 0.195 | 0.977 | yes |
| e100 against e0 | rounds/s | 8 | -3.0% | [-4.5%, +0.0%] | 1 (6) | 0.062 | 0.438 | yes |
| e100 against e0 | timed-out rounds per 1000 | 8 | +9.7% | [+4.9%, +18.8%] | 34 (8) | 0.023 | 0.258 | no |
| e400 against e0 | end-to-end latency | 8 | -0.6% | [-2.6%, +4.2%] | 18 (8) | 1.000 | 1.000 | yes |
| e400 against e0 | rounds/s | 8 | +0.0% | [-4.5%, +1.5%] | 6 (6) | 0.438 | 1.000 | yes |
| e400 against e0 | timed-out rounds per 1000 | 8 | +1.0% | [-3.9%, +22.2%] | 24 (8) | 0.461 | 1.000 | no |

## Three silent leaders


### Trust 2.0 by epoch length, with H5 and without

| arm | runs | rounds/s | timed-out rounds per 1000 | end-to-end ms | stalls | stalls next to a handover | handovers | per handover | all three convicted by round | excluded by the table from round | top round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| e25-on | 8 | 5.8 [5.6, 6.4] | 60.1 [43.4, 68.7] | 870 [748, 946] | 66 [53, 72] | 18 [9, 20] | 44 [43, 49] | 0.40 [0.20, 0.47] | 138 [110, 301] | 190 [157, 356] (8 of 8 runs) | 1106 [1063, 1222] |
| e25-off | 8 | 5.8 [5.6, 6.4] | 60.1 [43.3, 68.5] | 872 [748, 944] | 66 [53, 72] | 18 [9, 20] | 44 [43, 49] | 0.40 [0.20, 0.47] | 138 [110, 301] | 190 [157, 356] (8 of 8 runs) | 1108 [1066, 1223] |
| e50-on | 8 | 5.2 [5.1, 5.5] | 79.7 [69.4, 84.8] | 910 [802, 1092] | 78 [73, 82] | 8 [3, 13] | 20 [20, 22] | 0.40 [0.15, 0.65] | 161 [64, 243] | 252 [153, 355] (8 of 8 runs) | 1002 [967, 1052] |
| e50-off | 8 | 5.2 [5.1, 5.5] | 79.7 [69.3, 85.2] | 910 [803, 1084] | 78 [73, 82] | 8 [3, 13] | 20 [20, 22] | 0.40 [0.15, 0.65] | 161 [64, 243] | 252 [153, 355] (8 of 8 runs) | 1002 [962, 1054] |
| e100-on | 8 | 4.8 [4.6, 5.4] | 95.5 [73.0, 105.9] | 1055 [870, 1100] | 88 [75, 93] | 4 [0, 6] | 10 [9, 11] | 0.37 [0.00, 0.60] | 146 [115, 226] | 302 [302, 402] (8 of 8 runs) | 922 [878, 1027] |
| e100-off | 8 | 4.8 [4.6, 5.4] | 95.5 [73.0, 105.8] | 1056 [870, 1103] | 88 [75, 93] | 4 [0, 6] | 10 [9, 11] | 0.37 [0.00, 0.60] | 146 [115, 226] | 302 [302, 402] (8 of 8 runs) | 922 [879, 1028] |
| e400-on | 8 | 3.4 [2.9, 3.7] | 185.2 [161.4, 241.4] | 1289 [1155, 1500] | 120 [113, 131] | 0 [0, 2] | 2 [2, 2] | 0.25 [0.00, 1.00] | 128 [107, 318] | - (0 of 8 runs) | 648 [551, 700] |
| e400-off | 8 | 3.4 [2.9, 3.7] | 185.9 [161.0, 239.6] | 1287 [1152, 1502] | 120 [113, 131] | 0 [0, 2] | 2 [2, 2] | 0.25 [0.00, 1.00] | 128 [107, 318] | - (0 of 8 runs) | 646 [551, 702] |

### H5 on against off, by epoch length

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| e25: on against off | end-to-end latency | 8 | +0.1% | [-0.1%, +0.3%] | 21 (7) | 0.297 | 1.000 | yes |
| e25: on against off | rounds/s | 8 | +0.0% | [+0.0%, +0.0%] | 1 (1) | 1.000 | 1.000 | yes |
| e25: on against off | timed-out rounds per 1000 | 8 | -0.0% | [-0.2%, +0.2%] | 12 (7) | 0.812 | 1.000 | yes |
| e50: on against off | end-to-end latency | 8 | -0.0% | [-0.1%, +0.1%] | 10 (6) | 1.000 | 1.000 | yes |
| e50: on against off | rounds/s | 8 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| e50: on against off | timed-out rounds per 1000 | 8 | +0.0% | [+0.0%, +0.0%] | 3 (3) | 1.000 | 1.000 | yes |
| e100: on against off | end-to-end latency | 8 | -0.1% | [-0.2%, -0.0%] | 4 (7) | 0.109 | 1.000 | yes |
| e100: on against off | rounds/s | 8 | +0.0% | [+0.0%, +0.0%] | 1 (1) | 1.000 | 1.000 | yes |
| e100: on against off | timed-out rounds per 1000 | 8 | +0.0% | [+0.0%, +0.0%] | 3 (3) | 1.000 | 1.000 | yes |
| e400: on against off | end-to-end latency | 8 | +0.2% | [-0.0%, +0.2%] | 26 (8) | 0.312 | 1.000 | yes |
| e400: on against off | rounds/s | 8 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| e400: on against off | timed-out rounds per 1000 | 8 | +0.0% | [-0.4%, +0.5%] | 6 (5) | 0.812 | 1.000 | yes |

### With H5: longer epochs against 25 rounds

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| e50 against e25 | end-to-end latency | 8 | +8.8% | [-1.6%, +19.9%] | 27 (8) | 0.250 | 0.250 | no |
| e50 against e25 | rounds/s | 8 | -10.1% | [-12.4%, -7.8%] | 0 (8) | 0.008 | 0.070 | yes |
| e50 against e25 | timed-out rounds per 1000 | 8 | +30.6% | [+25.7%, +44.2%] | 36 (8) | 0.008 | 0.070 | no |
| e100 against e25 | end-to-end latency | 8 | +23.8% | [+1.3%, +36.9%] | 32 (8) | 0.055 | 0.109 | no |
| e100 against e25 | rounds/s | 8 | -16.4% | [-20.8%, -13.9%] | 0 (8) | 0.008 | 0.070 | no |
| e100 against e25 | timed-out rounds per 1000 | 8 | +62.9% | [+46.2%, +76.0%] | 36 (8) | 0.008 | 0.070 | no |
| e400 against e25 | end-to-end latency | 8 | +48.9% | [+36.7%, +62.5%] | 36 (8) | 0.008 | 0.070 | no |
| e400 against e25 | rounds/s | 8 | -42.1% | [-43.6%, -41.7%] | 0 (8) | 0.008 | 0.070 | no |
| e400 against e25 | timed-out rounds per 1000 | 8 | +226.2% | [+197.4%, +252.0%] | 36 (8) | 0.008 | 0.070 | no |
