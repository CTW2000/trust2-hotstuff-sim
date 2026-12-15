# The epoch length (DESIGN.md 15.56): 112 runs, blocks [1, 2, 3, 4, 5, 6, 7, 8]

Median [min, max] over the runs of an arm.

## 10% late messages


### The baseline, and Trust 2.0 by epoch length (e0: a single epoch)

| arm | runs | rounds/s | timed-out rounds per 1000 | end-to-end ms | stalls | stalls next to a handover | handovers | per handover |
|---|---|---|---|---|---|---|---|---|
| baseline | 8 | 6.6 [6.5, 6.7] | 67.1 [57.9, 77.5] | 553 [524, 567] | 34 [32, 39] | 8 [5, 12] | 0 [0, 0] | - |
| e25 | 8 | 6.5 [6.3, 6.6] | 72.4 [68.9, 91.5] | 574 [563, 604] | 36 [32, 39] | 10 [4, 14] | 49 [48, 50] | 0.19 [0.08, 0.29] |
| e50 | 8 | 6.2 [5.9, 6.8] | 84.1 [53.3, 110.6] | 604 [522, 681] | 39 [26, 48] | 4 [3, 7] | 24 [23, 26] | 0.17 [0.12, 0.29] |
| e100 | 8 | 6.4 [6.2, 6.7] | 71.6 [58.2, 87.1] | 576 [516, 646] | 36 [29, 41] | 3 [0, 5] | 13 [12, 13] | 0.25 [0.00, 0.38] |
| e400 | 8 | 6.5 [6.2, 6.8] | 63.4 [50.5, 86.6] | 554 [511, 636] | 33 [28, 42] | 0 [0, 1] | 4 [3, 4] | 0.00 [0.00, 0.33] |
| e0 | 8 | 6.5 [6.3, 6.8] | 69.1 [52.1, 79.9] | 550 [516, 589] | 34 [28, 39] | 8 [6, 12] | 0 [0, 0] | - |

### Trust 2.0 against the baseline

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| e25 against the baseline | end-to-end latency | 8 | +5.4% | [+1.7%, +8.9%] | 35 (8) | 0.016 | 0.234 | yes |
| e25 against the baseline | rounds/s | 8 | -2.3% | [-4.5%, -0.7%] | 0 (6) | 0.031 | 0.438 | yes |
| e25 against the baseline | timed-out rounds per 1000 | 8 | +13.4% | [+0.8%, +26.7%] | 32 (8) | 0.055 | 0.492 | no |
| e50 against the baseline | end-to-end latency | 8 | +7.6% | [+1.0%, +15.3%] | 33 (8) | 0.039 | 0.469 | no |
| e50 against the baseline | rounds/s | 8 | -6.1% | [-8.2%, -1.5%] | 1 (7) | 0.031 | 0.438 | yes |
| e50 against the baseline | timed-out rounds per 1000 | 8 | +19.6% | [+6.7%, +35.1%] | 33 (8) | 0.039 | 0.469 | no |
| e100 against the baseline | end-to-end latency | 8 | +3.1% | [+0.8%, +7.8%] | 33 (8) | 0.039 | 0.469 | yes |
| e100 against the baseline | rounds/s | 8 | -3.8% | [-4.6%, -0.8%] | 3 (7) | 0.078 | 0.547 | yes |
| e100 against the baseline | timed-out rounds per 1000 | 8 | +4.4% | [-4.8%, +11.1%] | 24 (8) | 0.461 | 1.000 | yes |
| e400 against the baseline | end-to-end latency | 8 | +0.0% | [-3.6%, +11.2%] | 23 (8) | 0.547 | 1.000 | yes |
| e400 against the baseline | rounds/s | 8 | -0.8% | [-3.8%, +1.5%] | 8.5 (7) | 0.391 | 1.000 | yes |
| e400 against the baseline | timed-out rounds per 1000 | 8 | -0.9% | [-22.3%, +12.4%] | 16 (8) | 0.844 | 1.000 | no |
| e0 against the baseline | end-to-end latency | 8 | +0.9% | [-1.6%, +2.4%] | 23 (8) | 0.547 | 1.000 | yes |
| e0 against the baseline | rounds/s | 8 | -2.3% | [-3.1%, +0.0%] | 1 (6) | 0.062 | 0.500 | yes |
| e0 against the baseline | timed-out rounds per 1000 | 8 | +1.3% | [-14.4%, +12.7%] | 20 (8) | 0.844 | 1.000 | yes |

### Trust 2.0 with handovers against a single epoch

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| e25 against e0 | end-to-end latency | 8 | +4.0% | [-0.3%, +10.9%] | 30 (8) | 0.109 | 1.000 | yes |
| e25 against e0 | rounds/s | 8 | +0.8% | [-3.8%, +1.6%] | 11 (7) | 0.688 | 1.000 | yes |
| e25 against e0 | timed-out rounds per 1000 | 8 | +9.8% | [-3.8%, +36.3%] | 29 (8) | 0.148 | 1.000 | no |
| e50 against e0 | end-to-end latency | 8 | +6.8% | [+0.1%, +14.6%] | 31 (8) | 0.078 | 0.938 | yes |
| e50 against e0 | rounds/s | 8 | -4.6% | [-8.3%, +2.4%] | 7.5 (8) | 0.164 | 1.000 | yes |
| e50 against e0 | timed-out rounds per 1000 | 8 | +33.5% | [-6.9%, +56.8%] | 29 (8) | 0.148 | 1.000 | no |
| e100 against e0 | end-to-end latency | 8 | +3.0% | [-0.6%, +6.5%] | 25 (7) | 0.078 | 0.938 | yes |
| e100 against e0 | rounds/s | 8 | -0.8% | [-3.8%, +1.6%] | 11 (7) | 0.672 | 1.000 | yes |
| e100 against e0 | timed-out rounds per 1000 | 8 | +7.3% | [-9.4%, +22.0%] | 25 (8) | 0.383 | 1.000 | no |
| e400 against e0 | end-to-end latency | 8 | +0.2% | [-3.2%, +8.7%] | 22 (8) | 0.641 | 1.000 | yes |
| e400 against e0 | rounds/s | 8 | +0.0% | [-3.1%, +4.0%] | 21 (8) | 0.742 | 1.000 | yes |
| e400 against e0 | timed-out rounds per 1000 | 8 | -1.2% | [-19.3%, +20.4%] | 18 (8) | 1.000 | 1.000 | no |

## Three silent leaders


### Trust 2.0 by epoch length, with H5 and without

| arm | runs | rounds/s | timed-out rounds per 1000 | end-to-end ms | stalls | stalls next to a handover | handovers | per handover | all three convicted by round | excluded by the table from round | top round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| e25-on | 8 | 5.8 [5.6, 6.5] | 60.1 [43.2, 68.5] | 870 [746, 945] | 66 [53, 72] | 18 [9, 20] | 44 [43, 50] | 0.40 [0.20, 0.47] | 138 [110, 301] | 190 [157, 356] (8 of 8 runs) | 1106 [1065, 1227] |
| e25-off | 8 | 5.8 [5.6, 6.4] | 60.4 [43.4, 68.6] | 870 [749, 947] | 66 [53, 72] | 18 [9, 20] | 44 [43, 49] | 0.40 [0.20, 0.47] | 138 [110, 301] | 190 [157, 356] (8 of 8 runs) | 1107 [1064, 1222] |
| e50-on | 8 | 5.2 [5.1, 5.6] | 79.8 [69.1, 86.9] | 908 [804, 1088] | 78 [73, 83] | 8 [3, 13] | 20 [20, 22] | 0.40 [0.15, 0.65] | 161 [64, 243] | 252 [153, 355] (8 of 8 runs) | 1002 [967, 1056] |
| e50-off | 8 | 5.2 [5.1, 5.6] | 79.9 [69.1, 86.9] | 908 [805, 1085] | 78 [73, 83] | 8 [3, 13] | 20 [20, 22] | 0.40 [0.15, 0.65] | 161 [64, 243] | 252 [153, 355] (8 of 8 runs) | 1002 [967, 1056] |
| e100-on | 8 | 4.9 [4.6, 5.4] | 95.7 [72.6, 105.8] | 1057 [868, 1102] | 88 [75, 93] | 3 [0, 6] | 10 [9, 11] | 0.33 [0.00, 0.60] | 146 [115, 226] | 302 [302, 402] (8 of 8 runs) | 925 [879, 1033] |
| e100-off | 8 | 4.9 [4.6, 5.4] | 95.1 [72.7, 105.8] | 1054 [867, 1102] | 88 [75, 93] | 3 [0, 6] | 10 [9, 11] | 0.33 [0.00, 0.60] | 146 [115, 226] | 302 [302, 402] (8 of 8 runs) | 925 [879, 1031] |
| e400-on | 8 | 3.4 [2.9, 3.7] | 185.2 [160.7, 241.4] | 1288 [1153, 1497] | 120 [113, 132] | 0 [0, 2] | 2 [2, 2] | 0.25 [0.00, 1.00] | 128 [107, 318] | - (0 of 8 runs) | 648 [551, 703] |
| e400-off | 8 | 3.4 [2.9, 3.7] | 185.2 [160.7, 239.6] | 1288 [1157, 1500] | 120 [113, 131] | 0 [0, 2] | 2 [2, 2] | 0.25 [0.00, 1.00] | 128 [107, 318] | - (0 of 8 runs) | 648 [551, 703] |

### H5 on against off, by epoch length

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| e25: on against off | end-to-end latency | 8 | -0.1% | [-0.2%, +0.2%] | 12 (7) | 0.812 | 1.000 | yes |
| e25: on against off | rounds/s | 8 | +0.0% | [+0.0%, +0.8%] | 3 (3) | 1.000 | 1.000 | yes |
| e25: on against off | timed-out rounds per 1000 | 8 | -0.1% | [-0.5%, +0.2%] | 12 (8) | 0.461 | 1.000 | yes |
| e50: on against off | end-to-end latency | 8 | +0.0% | [-0.1%, +0.2%] | 12 (6) | 0.844 | 1.000 | yes |
| e50: on against off | rounds/s | 8 | +0.0% | [+0.0%, +0.0%] | 1 (1) | 1.000 | 1.000 | yes |
| e50: on against off | timed-out rounds per 1000 | 8 | +0.0% | [-0.1%, +0.0%] | 1 (3) | 0.500 | 1.000 | yes |
| e100: on against off | end-to-end latency | 8 | +0.0% | [-0.0%, +0.2%] | 10 (5) | 0.625 | 1.000 | yes |
| e100: on against off | rounds/s | 8 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| e100: on against off | timed-out rounds per 1000 | 8 | +0.0% | [+0.0%, +0.1%] | 4 (3) | 0.750 | 1.000 | yes |
| e400: on against off | end-to-end latency | 8 | +0.0% | [-0.1%, +0.2%] | 15 (7) | 0.938 | 1.000 | yes |
| e400: on against off | rounds/s | 8 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| e400: on against off | timed-out rounds per 1000 | 8 | +0.0% | [+0.0%, +0.0%] | 1 (2) | 1.000 | 1.000 | yes |

### With H5: longer epochs against 25 rounds

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| e50 against e25 | end-to-end latency | 8 | +9.4% | [-1.8%, +19.9%] | 27 (8) | 0.250 | 0.250 | no |
| e50 against e25 | rounds/s | 8 | -9.3% | [-13.1%, -7.0%] | 0 (7) | 0.016 | 0.070 | yes |
| e50 against e25 | timed-out rounds per 1000 | 8 | +29.3% | [+25.5%, +44.2%] | 36 (8) | 0.008 | 0.070 | no |
| e100 against e25 | end-to-end latency | 8 | +21.8% | [+0.9%, +37.4%] | 32 (8) | 0.055 | 0.109 | no |
| e100 against e25 | rounds/s | 8 | -16.5% | [-19.9%, -13.9%] | 0 (8) | 0.008 | 0.070 | no |
| e100 against e25 | timed-out rounds per 1000 | 8 | +61.8% | [+46.7%, +75.3%] | 36 (8) | 0.008 | 0.070 | no |
| e400 against e25 | end-to-end latency | 8 | +48.3% | [+36.7%, +62.8%] | 36 (8) | 0.008 | 0.070 | no |
| e400 against e25 | rounds/s | 8 | -42.6% | [-43.0%, -41.7%] | 0 (8) | 0.008 | 0.070 | no |
| e400 against e25 | timed-out rounds per 1000 | 8 | +222.8% | [+197.4%, +252.4%] | 36 (8) | 0.008 | 0.070 | no |
