# The leader rules under lateness (DESIGN.md 15.53): 930 runs, blocks [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Median [min, max] over the runs of an arm unless stated. A run in which nothing commits after the warm-up has no latency and counts 0 rounds per second.

## A. Four rules, four models of lateness


### P2: model P, 2% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.7 [8.6, 8.7] | 0.0 [0.0, 1.2] | 345 [344, 354] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16474 | 0.0 | 0 |
| aptos | 10 | 8.6 [8.6, 8.7] | 0.0 [0.0, 1.8] | 346 [342, 364] | 0.00 [0.00, 0.49] | 0.00 [0.00, 0.00] | 16474 | 0.1 | 0 |
| failed | 10 | 8.7 [8.6, 8.7] | 0.0 [0.0, 0.0] | 344 [343, 348] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16491 | 0.0 | 0 |
| trust2 | 10 | 8.7 [8.5, 8.7] | 0.0 [0.0, 1.9] | 346 [343, 357] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16466 | 0.0 | 0 |

### P5: model P, 5% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.4 [8.3, 8.5] | 2.8 [0.0, 6.3] | 366 [350, 380] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 15993 | 0.3 | 0 |
| aptos | 10 | 8.4 [8.2, 8.5] | 1.9 [1.2, 8.9] | 358 [353, 384] | 0.00 [0.00, 1.54] | 0.00 [0.00, 0.00] | 15979 | 0.2 | 0 |
| failed | 10 | 8.4 [8.1, 8.5] | 3.8 [0.0, 7.0] | 370 [350, 393] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 15913 | 0.7 | 0 |
| trust2 | 10 | 8.5 [8.0, 8.6] | 2.5 [0.0, 14.2] | 356 [349, 400] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 15958 | 0.2 | 0 |

### P10: model P, 10% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 6.3 [6.1, 6.5] | 76.9 [68.7, 89.0] | 590 [557, 673] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 12085 | 0.2 | 0 |
| aptos | 10 | 6.2 [6.0, 6.6] | 84.4 [69.3, 99.4] | 613 [551, 651] | 13.61 [10.93, 18.44] | 0.00 [0.00, 0.00] | 11877 | 0.5 | 0 |
| failed | 10 | 6.4 [5.7, 6.6] | 74.7 [64.1, 105.1] | 610 [534, 698] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11989 | 1.3 | 0 |
| trust2 | 10 | 6.4 [5.8, 6.7] | 75.0 [60.4, 104.0] | 604 [539, 805] | 0.00 [0.00, 0.74] | 0.00 [0.00, 0.32] | 12102 | 1.4 | 1 |

### P20: model P, 20% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 1.3 [1.2, 1.4] | 958.2 [881.5, 1000.0] | 5558 [4659, 9652] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2592 | 4.2 | 0 |
| aptos | 10 | 1.3 [1.2, 1.4] | 939.1 [896.3, 964.1] | 7306 [3783, 11153] | 78.06 [73.87, 80.32] | 0.00 [0.00, 0.00] | 2600 | 10.4 | 0 |
| failed | 10 | 1.3 [1.2, 1.4] | 950.9 [915.4, 1040.7] | 7080 [3739, 12785] | 14.53 [4.82, 24.00] | 3.23 [1.29, 4.84] | 2569 | 4.3 | 105 |
| trust2 | 10 | 1.3 [1.1, 1.4] | 951.9 [908.4, 1119.0] | 5995 [4612, 8742] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2568 | 4.3 | 0 |

### S2: model S, 2% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 6.3 [4.9, 6.8] | 44.6 [35.9, 96.3] | 708 [638, 1075] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11835 | 21.2 | 0 |
| aptos | 10 | 6.3 [5.8, 6.9] | 46.9 [30.4, 56.8] | 732 [604, 835] | 9.21 [6.51, 11.50] | 0.00 [0.00, 0.00] | 12078 | 19.0 | 0 |
| failed | 10 | 6.0 [5.3, 7.0] | 56.5 [31.5, 77.2] | 794 [639, 926] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11651 | 22.3 | 0 |
| trust2 | 10 | 6.3 [5.9, 7.2] | 44.0 [24.7, 58.6] | 727 [609, 887] | 0.00 [0.00, 0.81] | 0.00 [0.00, 0.32] | 12228 | 19.1 | 1 |

### S5: model S, 5% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 4.2 [3.9, 4.7] | 129.5 [105.4, 148.8] | 1144 [1031, 1317] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 8148 | 55.8 | 0 |
| aptos | 10 | 4.3 [3.5, 5.1] | 122.3 [85.3, 174.4] | 1138 [953, 1490] | 23.06 [17.12, 38.83] | 0.00 [0.00, 0.00] | 8176 | 55.2 | 0 |
| failed | 10 | 4.2 [3.8, 5.0] | 126.0 [88.5, 148.6] | 1115 [960, 1233] | 0.00 [0.00, 2.02] | 0.00 [0.00, 0.32] | 8356 | 54.0 | 3 |
| trust2 | 10 | 4.3 [3.8, 5.0] | 126.9 [90.1, 158.2] | 1118 [957, 1615] | 0.00 [0.00, 2.03] | 0.00 [0.00, 0.31] | 8307 | 52.7 | 1 |

### S10: model S, 10% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 3.0 [2.8, 3.3] | 223.6 [191.2, 250.5] | 1514 [1407, 1763] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 5812 | 106.7 | 0 |
| aptos | 10 | 3.3 [2.8, 3.6] | 201.1 [171.3, 248.2] | 1456 [1377, 1836] | 39.85 [36.00, 48.39] | 0.00 [0.00, 0.00] | 6151 | 95.4 | 0 |
| failed | 10 | 3.1 [2.7, 3.4] | 220.6 [191.2, 261.0] | 1544 [1327, 1806] | 1.78 [0.00, 4.01] | 0.32 [0.00, 0.65] | 5847 | 104.5 | 11 |
| trust2 | 10 | 3.0 [2.5, 3.4] | 222.6 [185.6, 294.6] | 1550 [1194, 1798] | 0.00 [0.00, 4.51] | 0.00 [0.00, 0.65] | 5696 | 109.0 | 6 |

### S20: model S, 20% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 1.9 [1.8, 2.2] | 390.9 [319.8, 439.5] | 2252 [1852, 3437] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 3854 | 189.9 | 0 |
| aptos | 10 | 2.0 [1.8, 2.4] | 385.2 [272.7, 407.4] | 2524 [2160, 3132] | 69.30 [64.52, 72.12] | 0.00 [0.00, 0.00] | 3906 | 190.7 | 0 |
| failed | 10 | 2.0 [1.8, 2.1] | 388.5 [340.1, 452.7] | 2170 [1814, 2540] | 1.94 [0.73, 6.83] | 0.65 [0.32, 1.29] | 3821 | 195.5 | 21 |
| trust2 | 10 | 1.9 [1.8, 2.2] | 392.9 [328.6, 439.8] | 2452 [1958, 3059] | 2.03 [0.00, 4.54] | 0.81 [0.00, 0.97] | 3834 | 196.4 | 20 |

### B2: model B, 2% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.3 [8.2, 8.4] | 7.3 [6.3, 9.0] | 435 [388, 465] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 15778 | 0.3 | 0 |
| aptos | 10 | 8.3 [8.1, 8.4] | 7.6 [6.2, 7.8] | 434 [385, 447] | 4.79 [3.73, 5.53] | 0.00 [0.00, 0.00] | 15743 | 0.5 | 0 |
| failed | 10 | 8.3 [8.2, 8.3] | 7.6 [6.3, 9.6] | 433 [401, 455] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 15758 | 0.3 | 0 |
| trust2 | 10 | 8.3 [8.2, 8.3] | 7.6 [6.3, 7.7] | 440 [381, 457] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 15745 | 0.5 | 0 |

### B5: model B, 5% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 7.4 [7.2, 7.7] | 21.2 [17.1, 23.8] | 730 [630, 774] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 14101 | 1.3 | 0 |
| aptos | 10 | 7.5 [7.3, 7.6] | 22.3 [18.7, 24.6] | 712 [602, 958] | 8.77 [6.79, 9.91] | 0.00 [0.00, 0.00] | 14100 | 1.8 | 0 |
| failed | 10 | 7.4 [7.3, 7.5] | 22.4 [18.9, 24.1] | 727 [625, 971] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 14103 | 1.3 | 0 |
| trust2 | 10 | 7.4 [7.3, 7.5] | 21.8 [19.7, 23.8] | 702 [651, 817] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 14076 | 1.2 | 0 |

### B10: model B, 10% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 5.9 [5.8, 6.2] | 55.6 [48.2, 58.2] | 1208 [1100, 1240] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11379 | 4.3 | 0 |
| aptos | 10 | 5.9 [5.7, 6.2] | 57.0 [49.3, 63.7] | 1216 [1131, 1662] | 18.85 [16.56, 21.04] | 0.00 [0.00, 0.00] | 11291 | 4.3 | 0 |
| failed | 10 | 6.1 [5.8, 6.3] | 49.3 [46.5, 59.4] | 1162 [1076, 1313] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11566 | 3.0 | 0 |
| trust2 | 10 | 6.0 [5.7, 6.2] | 53.2 [47.5, 63.9] | 1203 [983, 1279] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11469 | 3.7 | 0 |

### B20: model B, 20% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 3.3 [3.2, 3.5] | 191.8 [175.1, 202.9] | 2148 [2020, 2469] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 6372 | 13.2 | 0 |
| aptos | 10 | 2.8 [2.6, 2.9] | 257.8 [228.6, 278.9] | 2355 [2138, 2704] | 67.58 [60.85, 70.23] | 0.00 [0.00, 0.00] | 5260 | 46.2 | 0 |
| failed | 10 | 3.5 [3.0, 3.6] | 185.3 [162.8, 227.7] | 2068 [1936, 2250] | 1.29 [0.00, 3.30] | 0.32 [0.00, 0.65] | 6423 | 11.8 | 10 |
| trust2 | 10 | 3.5 [3.1, 3.7] | 182.4 [162.2, 222.6] | 2057 [1976, 2249] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 6498 | 10.8 | 0 |

### Q0.5: model Q, 0.5% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.7 [8.5, 8.7] | 0.0 [0.0, 1.2] | 345 [343, 356] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16494 | 0.0 | 0 |
| aptos | 10 | 8.7 [8.6, 8.7] | 0.0 [0.0, 0.0] | 346 [344, 347] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16515 | 0.0 | 0 |
| failed | 10 | 8.7 [8.6, 8.7] | 0.0 [0.0, 0.0] | 345 [344, 348] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16509 | 0.0 | 0 |
| trust2 | 10 | 8.7 [8.5, 8.7] | 0.0 [0.0, 0.6] | 345 [344, 355] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16486 | 0.0 | 0 |

### Q1: model Q, 1% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.6 [8.5, 8.6] | 0.0 [0.0, 1.2] | 349 [347, 354] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16322 | 0.0 | 0 |
| aptos | 10 | 8.6 [8.5, 8.6] | 0.0 [0.0, 1.8] | 348 [347, 353] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16327 | 0.0 | 0 |
| failed | 10 | 8.6 [8.5, 8.6] | 0.0 [0.0, 1.2] | 349 [347, 352] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16330 | 0.0 | 0 |
| trust2 | 10 | 8.6 [8.4, 8.6] | 0.3 [0.0, 6.3] | 349 [347, 385] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16255 | 0.1 | 0 |

### Q2: model Q, 2% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 4.0 [2.1, 7.2] | 179.1 [32.2, 436.7] | 2270 [694, 11521] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 8169 | 0.1 | 0 |
| aptos | 10 | 3.5 [1.3, 6.2] | 200.2 [53.6, 786.3] | 3064 [488, 7860] | 8.75 [0.57, 32.62] | 0.00 [0.00, 0.00] | 7036 | 0.0 | 0 |
| failed | 10 | 4.6 [3.0, 7.8] | 138.4 [12.1, 274.0] | 2130 [409, 17928] | 0.00 [0.00, 17.17] | 0.00 [0.00, 2.58] | 9525 | 0.1 | 12 |
| trust2 | 10 | 4.5 [2.2, 8.0] | 150.0 [7.2, 437.9] | 2544 [388, 5012] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 8700 | 0.0 | 0 |

### Q3: model Q, 3% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 0.3 [0.1, 1.0] | 2875.4 [882.1, 7120.0] | 41476 [707, 84509] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2238 | 0.4 | 0 |
| aptos | 10 | 0.6 [0.2, 1.3] | 1445.6 [623.5, 5028.6] | 734 [371, 15103] | 0.00 [0.00, 15.32] | 0.00 [0.00, 0.00] | 2591 | 1.2 | 0 |
| failed | 10 | 0.2 [0.1, 0.6] | 3952.5 [1500.0, 7080.0] | 40964 [777, 81152] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2238 | 0.0 | 0 |
| trust2 | 10 | 0.4 [0.2, 1.3] | 2255.1 [687.7, 5057.1] | 21084 [376, 135934] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2365 | 1.3 | 0 |

### Model P: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| P2: trust2 against none | M1 | 8 | +0.0% | [-50.0%, +0.0%] | 0 (2) | 0.500 | 1.000 | no |
| P2: trust2 against none | M2 | 10 | +0.1% | [-0.3%, +0.6%] | 23 (8) | 0.523 | 1.000 | yes |
| P2: trust2 against none | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 2.5 (3) | 1.000 | 1.000 | yes |
| P2: trust2 against aptos | M1 | 10 | +0.0% | [+0.0%, +0.0%] | 2 (2) | 1.000 | 1.000 | yes |
| P2: trust2 against aptos | M2 | 10 | +0.0% | [-0.3%, +0.6%] | 22 (8) | 0.641 | 1.000 | yes |
| P2: trust2 against aptos | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 1.5 (2) | 1.000 | 1.000 | yes |
| P2: trust2 against failed | M1 | 8 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| P2: trust2 against failed | M2 | 10 | +0.3% | [+0.1%, +0.6%] | 34.5 (8) | 0.023 | 0.844 | yes |
| P2: trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 0 (2) | 0.500 | 1.000 | yes |
| P5: trust2 against none | M1 | 9 | +0.0% | [-50.3%, +34.2%] | 20 (8) | 0.844 | 1.000 | no |
| P5: trust2 against none | M2 | 10 | -1.5% | [-3.7%, +0.3%] | 20 (10) | 0.492 | 1.000 | yes |
| P5: trust2 against none | rounds/s | 10 | +0.6% | [-1.2%, +1.2%] | 17 (8) | 1.000 | 1.000 | yes |
| P5: trust2 against aptos | M1 | 10 | -32.0% | [-50.3%, +0.0%] | 17 (9) | 0.570 | 1.000 | no |
| P5: trust2 against aptos | M2 | 10 | +0.3% | [-4.7%, +2.2%] | 22 (9) | 1.000 | 1.000 | yes |
| P5: trust2 against aptos | rounds/s | 10 | +0.0% | [+0.0%, +1.2%] | 11 (6) | 1.000 | 1.000 | yes |
| P5: trust2 against failed | M1 | 9 | -17.2% | [-50.8%, +0.1%] | 15 (9) | 0.426 | 1.000 | no |
| P5: trust2 against failed | M2 | 10 | -3.1% | [-4.3%, +0.9%] | 14 (9) | 0.359 | 1.000 | yes |
| P5: trust2 against failed | rounds/s | 10 | +0.0% | [-1.2%, +1.2%] | 12.5 (6) | 0.719 | 1.000 | yes |
| P10: trust2 against none | M1 | 10 | -3.4% | [-14.0%, +6.9%] | 25 (10) | 0.846 | 1.000 | yes |
| P10: trust2 against none | M2 | 10 | +0.9% | [-5.8%, +14.4%] | 32 (10) | 0.695 | 1.000 | yes |
| P10: trust2 against none | rounds/s | 10 | +1.5% | [-3.2%, +4.0%] | 24.5 (9) | 0.848 | 1.000 | yes |
| P10: trust2 against aptos | M1 | 10 | -3.4% | [-13.2%, -1.1%] | 11 (10) | 0.105 | 1.000 | yes |
| P10: trust2 against aptos | M2 | 10 | -1.3% | [-3.0%, +4.2%] | 30 (10) | 0.846 | 1.000 | yes |
| P10: trust2 against aptos | rounds/s | 10 | +1.6% | [+0.0%, +3.2%] | 34 (9) | 0.195 | 1.000 | yes |
| P10: trust2 against failed | M1 | 10 | -4.6% | [-12.7%, +8.7%] | 24 (10) | 0.770 | 1.000 | yes |
| P10: trust2 against failed | M2 | 10 | -2.2% | [-3.5%, +15.0%] | 32 (10) | 0.695 | 1.000 | yes |
| P10: trust2 against failed | rounds/s | 10 | +0.8% | [-1.5%, +4.9%] | 22 (8) | 0.641 | 1.000 | yes |
| P20: trust2 against none | M1 | 10 | +0.3% | [-2.7%, +3.8%] | 32 (10) | 0.695 | 1.000 | yes |
| P20: trust2 against none | M2 | 10 | -1.4% | [-8.1%, +18.5%] | 30 (10) | 0.846 | 1.000 | no |
| P20: trust2 against none | rounds/s | 10 | +0.0% | [-7.1%, +0.0%] | 2 (4) | 0.375 | 1.000 | yes |
| P20: trust2 against aptos | M1 | 10 | +2.7% | [-1.9%, +5.2%] | 39 (10) | 0.275 | 1.000 | yes |
| P20: trust2 against aptos | M2 | 10 | -14.8% | [-37.8%, +13.6%] | 19 (10) | 0.432 | 1.000 | no |
| P20: trust2 against aptos | rounds/s | 10 | +0.0% | [-7.1%, +0.0%] | 3 (5) | 0.250 | 1.000 | yes |
| P20: trust2 against failed | M1 | 10 | +2.1% | [-6.5%, +5.4%] | 29 (10) | 0.922 | 1.000 | yes |
| P20: trust2 against failed | M2 | 10 | -12.8% | [-34.4%, +22.2%] | 22 (10) | 0.625 | 1.000 | no |
| P20: trust2 against failed | rounds/s | 10 | -7.1% | [-7.7%, +7.7%] | 26 (10) | 0.906 | 1.000 | yes |

### Model S: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| S2: trust2 against none | M1 | 10 | -5.0% | [-26.3%, +23.1%] | 25 (10) | 0.846 | 1.000 | no |
| S2: trust2 against none | M2 | 10 | -1.5% | [-11.5%, +16.1%] | 28 (10) | 1.000 | 1.000 | no |
| S2: trust2 against none | rounds/s | 10 | +2.3% | [-5.4%, +7.5%] | 28 (9) | 0.570 | 1.000 | yes |
| S2: trust2 against aptos | M1 | 10 | +10.3% | [-11.7%, +15.9%] | 29 (10) | 0.922 | 1.000 | no |
| S2: trust2 against aptos | M2 | 10 | +6.8% | [-5.4%, +11.6%] | 36 (10) | 0.432 | 1.000 | yes |
| S2: trust2 against aptos | rounds/s | 10 | -2.4% | [-4.7%, +6.6%] | 27 (10) | 1.000 | 1.000 | yes |
| S2: trust2 against failed | M1 | 10 | -8.6% | [-31.4%, -1.8%] | 12 (10) | 0.131 | 1.000 | no |
| S2: trust2 against failed | M2 | 10 | -5.9% | [-16.3%, +7.2%] | 18 (10) | 0.375 | 1.000 | no |
| S2: trust2 against failed | rounds/s | 10 | +1.7% | [+0.0%, +10.9%] | 27 (8) | 0.250 | 1.000 | yes |
| S5: trust2 against none | M1 | 10 | -3.6% | [-21.6%, +11.6%] | 22 (10) | 0.625 | 1.000 | no |
| S5: trust2 against none | M2 | 10 | -6.3% | [-11.1%, +4.3%] | 21 (10) | 0.557 | 1.000 | yes |
| S5: trust2 against none | rounds/s | 10 | +2.4% | [-4.7%, +12.8%] | 34 (10) | 0.557 | 1.000 | yes |
| S5: trust2 against aptos | M1 | 10 | +5.7% | [-24.3%, +24.3%] | 27 (10) | 1.000 | 1.000 | no |
| S5: trust2 against aptos | M2 | 10 | +1.9% | [-12.0%, +7.6%] | 28 (10) | 1.000 | 1.000 | yes |
| S5: trust2 against aptos | rounds/s | 10 | -3.5% | [-10.6%, +14.0%] | 31 (10) | 0.770 | 1.000 | yes |
| S5: trust2 against failed | M1 | 10 | -4.0% | [-10.4%, +10.9%] | 27 (10) | 1.000 | 1.000 | yes |
| S5: trust2 against failed | M2 | 10 | -0.3% | [-5.2%, +3.6%] | 27 (10) | 1.000 | 1.000 | yes |
| S5: trust2 against failed | rounds/s | 10 | +3.2% | [-5.0%, +5.0%] | 25.5 (9) | 0.754 | 1.000 | yes |
| S10: trust2 against none | M1 | 10 | -3.6% | [-10.0%, +24.2%] | 32 (10) | 0.695 | 1.000 | no |
| S10: trust2 against none | M2 | 10 | -1.3% | [-10.9%, +9.3%] | 28 (10) | 1.000 | 1.000 | yes |
| S10: trust2 against none | rounds/s | 10 | +1.7% | [-13.3%, +7.1%] | 20.5 (9) | 0.844 | 1.000 | yes |
| S10: trust2 against aptos | M1 | 10 | +11.9% | [+7.4%, +16.2%] | 50 (10) | 0.020 | 0.703 | no |
| S10: trust2 against aptos | M2 | 10 | +2.4% | [-6.6%, +9.1%] | 33 (10) | 0.625 | 1.000 | yes |
| S10: trust2 against aptos | rounds/s | 10 | -8.8% | [-9.9%, -4.3%] | 7 (10) | 0.033 | 1.000 | yes |
| S10: trust2 against failed | M1 | 10 | +7.6% | [-9.5%, +24.7%] | 36 (10) | 0.432 | 1.000 | no |
| S10: trust2 against failed | M2 | 10 | +2.5% | [-9.5%, +8.7%] | 30 (10) | 0.846 | 1.000 | yes |
| S10: trust2 against failed | rounds/s | 10 | -4.7% | [-16.1%, +10.3%] | 21 (9) | 0.910 | 1.000 | no |
| S20: trust2 against none | M1 | 10 | +0.4% | [-3.6%, +16.0%] | 31 (10) | 0.770 | 1.000 | no |
| S20: trust2 against none | M2 | 10 | +6.6% | [-13.0%, +17.6%] | 31 (10) | 0.770 | 1.000 | no |
| S20: trust2 against none | rounds/s | 10 | +0.0% | [-9.5%, +5.0%] | 14 (7) | 1.000 | 1.000 | yes |
| S20: trust2 against aptos | M1 | 10 | +6.8% | [-0.6%, +12.1%] | 42 (10) | 0.160 | 1.000 | yes |
| S20: trust2 against aptos | M2 | 10 | -1.9% | [-5.8%, +4.6%] | 24 (10) | 0.770 | 1.000 | yes |
| S20: trust2 against aptos | rounds/s | 10 | -2.5% | [-5.3%, +5.0%] | 14 (8) | 0.633 | 1.000 | yes |
| S20: trust2 against failed | M1 | 10 | -1.9% | [-5.7%, +14.0%] | 29 (10) | 0.922 | 1.000 | yes |
| S20: trust2 against failed | M2 | 10 | +13.1% | [-1.5%, +26.4%] | 43 (10) | 0.131 | 1.000 | no |
| S20: trust2 against failed | rounds/s | 10 | +0.0% | [-9.5%, +5.6%] | 18 (8) | 1.000 | 1.000 | yes |

### Model B: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| B2: trust2 against none | M1 | 10 | +5.3% | [-16.0%, +20.7%] | 33 (10) | 0.625 | 1.000 | no |
| B2: trust2 against none | M2 | 10 | -0.7% | [-3.0%, +2.1%] | 22 (10) | 0.625 | 1.000 | yes |
| B2: trust2 against none | rounds/s | 10 | +0.0% | [-0.6%, +0.0%] | 9 (5) | 0.875 | 1.000 | yes |
| B2: trust2 against aptos | M1 | 10 | -0.2% | [-13.3%, +0.9%] | 24 (10) | 0.770 | 1.000 | yes |
| B2: trust2 against aptos | M2 | 10 | +3.5% | [-3.3%, +7.1%] | 36 (10) | 0.432 | 1.000 | yes |
| B2: trust2 against aptos | rounds/s | 10 | +0.0% | [-0.6%, +0.0%] | 4 (4) | 0.750 | 1.000 | yes |
| B2: trust2 against failed | M1 | 10 | +0.5% | [-8.5%, +10.2%] | 33 (10) | 0.625 | 1.000 | yes |
| B2: trust2 against failed | M2 | 10 | +2.0% | [-2.7%, +3.2%] | 32 (10) | 0.695 | 1.000 | yes |
| B2: trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +1.2%] | 12 (5) | 0.250 | 1.000 | yes |
| B5: trust2 against none | M1 | 10 | -2.4% | [-5.7%, +8.4%] | 31 (10) | 0.770 | 1.000 | yes |
| B5: trust2 against none | M2 | 10 | -3.0% | [-8.6%, +8.8%] | 27 (10) | 1.000 | 1.000 | yes |
| B5: trust2 against none | rounds/s | 10 | +0.7% | [-0.7%, +1.4%] | 16 (8) | 0.828 | 1.000 | yes |
| B5: trust2 against aptos | M1 | 10 | -4.5% | [-11.6%, +3.7%] | 20 (10) | 0.492 | 1.000 | yes |
| B5: trust2 against aptos | M2 | 10 | -5.9% | [-10.4%, +1.7%] | 21 (10) | 0.557 | 1.000 | yes |
| B5: trust2 against aptos | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 4 (4) | 0.875 | 1.000 | yes |
| B5: trust2 against failed | M1 | 10 | -0.1% | [-8.8%, +0.9%] | 27 (10) | 1.000 | 1.000 | yes |
| B5: trust2 against failed | M2 | 10 | -1.2% | [-8.7%, +6.8%] | 25 (10) | 0.846 | 1.000 | yes |
| B5: trust2 against failed | rounds/s | 10 | +0.0% | [-1.3%, +1.4%] | 13 (7) | 0.906 | 1.000 | yes |
| B10: trust2 against none | M1 | 10 | -4.9% | [-10.7%, +7.4%] | 27 (10) | 1.000 | 1.000 | yes |
| B10: trust2 against none | M2 | 10 | -1.6% | [-4.8%, -0.1%] | 15 (10) | 0.232 | 1.000 | yes |
| B10: trust2 against none | rounds/s | 10 | +2.5% | [-1.6%, +3.4%] | 39 (10) | 0.262 | 1.000 | yes |
| B10: trust2 against aptos | M1 | 10 | -5.9% | [-10.6%, +3.4%] | 18 (10) | 0.375 | 1.000 | yes |
| B10: trust2 against aptos | M2 | 10 | -2.3% | [-8.6%, +1.6%] | 15 (10) | 0.232 | 1.000 | yes |
| B10: trust2 against aptos | rounds/s | 10 | +1.7% | [-0.8%, +3.4%] | 42 (10) | 0.152 | 1.000 | yes |
| B10: trust2 against failed | M1 | 10 | +5.1% | [-4.3%, +10.9%] | 41 (10) | 0.193 | 1.000 | yes |
| B10: trust2 against failed | M2 | 10 | +1.8% | [-4.0%, +4.2%] | 32 (10) | 0.695 | 1.000 | yes |
| B10: trust2 against failed | rounds/s | 10 | -0.8% | [-3.2%, +0.0%] | 9 (7) | 0.453 | 1.000 | yes |
| B20: trust2 against none | M1 | 10 | +0.3% | [-6.9%, +4.3%] | 27 (10) | 1.000 | 1.000 | yes |
| B20: trust2 against none | M2 | 10 | -4.0% | [-7.1%, +1.2%] | 16 (10) | 0.275 | 1.000 | yes |
| B20: trust2 against none | rounds/s | 10 | +1.5% | [+0.0%, +6.1%] | 20 (7) | 0.375 | 1.000 | yes |
| B20: trust2 against aptos | M1 | 10 | -25.1% | [-32.3%, -19.2%] | 0 (10) | 0.002 | 0.070 | no |
| B20: trust2 against aptos | M2 | 10 | -13.1% | [-18.1%, -7.2%] | 0 (10) | 0.002 | 0.070 | no |
| B20: trust2 against aptos | rounds/s | 10 | +24.6% | [+19.2%, +29.6%] | 55 (10) | 0.002 | 0.070 | no |
| B20: trust2 against failed | M1 | 10 | +4.5% | [-6.7%, +6.4%] | 30 (10) | 0.846 | 1.000 | yes |
| B20: trust2 against failed | M2 | 10 | -0.3% | [-7.2%, +6.0%] | 31 (10) | 0.770 | 1.000 | yes |
| B20: trust2 against failed | rounds/s | 10 | +0.0% | [-2.8%, +2.9%] | 20 (8) | 0.836 | 1.000 | yes |

### Model Q: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| Q0.5: trust2 against none | M1 | 10 | +0.0% | [+0.0%, +0.0%] | 0 (2) | 0.500 | 1.000 | yes |
| Q0.5: trust2 against none | M2 | 10 | +0.0% | [+0.0%, +0.0%] | 5 (3) | 0.500 | 1.000 | yes |
| Q0.5: trust2 against none | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| Q0.5: trust2 against aptos | M1 | 9 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| Q0.5: trust2 against aptos | M2 | 10 | +0.0% | [-0.3%, +0.1%] | 13.5 (7) | 1.000 | 1.000 | yes |
| Q0.5: trust2 against aptos | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 0 (2) | 0.500 | 1.000 | yes |
| Q0.5: trust2 against failed | M1 | 9 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| Q0.5: trust2 against failed | M2 | 10 | +0.0% | [-0.3%, +0.3%] | 17 (7) | 0.672 | 1.000 | yes |
| Q0.5: trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 0 (1) | 1.000 | 1.000 | yes |
| Q1: trust2 against none | M1 | 8 | +0.0% | [+0.0%, +0.4%] | 6 (4) | 0.875 | 1.000 | yes |
| Q1: trust2 against none | M2 | 10 | +0.0% | [+0.0%, +0.9%] | 13 (5) | 0.188 | 1.000 | yes |
| Q1: trust2 against none | rounds/s | 10 | +0.0% | [-1.2%, +0.0%] | 0 (3) | 0.250 | 1.000 | yes |
| Q1: trust2 against aptos | M1 | 6 | -25.1% | [-100.0%, +0.0%] | 0 (3) | 0.250 | 1.000 | no |
| Q1: trust2 against aptos | M2 | 10 | +0.0% | [-0.7%, +1.4%] | 22 (8) | 0.641 | 1.000 | yes |
| Q1: trust2 against aptos | rounds/s | 10 | +0.0% | [-1.2%, +0.0%] | 2 (4) | 0.375 | 1.000 | yes |
| Q1: trust2 against failed | M1 | 5 | +0.0% | [-100.0%, +0.0%] | 0 (1) | 1.000 | 1.000 | no |
| Q1: trust2 against failed | M2 | 10 | +0.0% | [-0.6%, +1.4%] | 21 (7) | 0.297 | 1.000 | yes |
| Q1: trust2 against failed | rounds/s | 10 | +0.0% | [-1.2%, +0.0%] | 2 (4) | 0.375 | 1.000 | yes |
| Q2: trust2 against none | M1 | 10 | -11.4% | [-46.5%, +11.2%] | 22 (10) | 0.625 | 1.000 | no |
| Q2: trust2 against none | M2 | 10 | -12.9% | [-68.6%, +46.1%] | 22 (10) | 0.625 | 1.000 | no |
| Q2: trust2 against none | rounds/s | 10 | +0.0% | [-2.6%, +20.3%] | 18 (7) | 0.578 | 1.000 | no |
| Q2: trust2 against aptos | M1 | 10 | -41.1% | [-75.1%, +49.9%] | 23 (10) | 0.695 | 1.000 | no |
| Q2: trust2 against aptos | M2 | 10 | -40.7% | [-56.0%, +133.1%] | 27 (10) | 1.000 | 1.000 | no |
| Q2: trust2 against aptos | rounds/s | 10 | +37.4% | [-25.0%, +60.5%] | 44 (10) | 0.105 | 1.000 | no |
| Q2: trust2 against failed | M1 | 10 | +89.0% | [-63.8%, +243.0%] | 42 (10) | 0.160 | 1.000 | no |
| Q2: trust2 against failed | M2 | 10 | +70.6% | [-20.8%, +154.8%] | 44 (10) | 0.105 | 1.000 | no |
| Q2: trust2 against failed | rounds/s | 10 | -19.9% | [-42.1%, +39.3%] | 28 (10) | 1.000 | 1.000 | no |
| Q3: trust2 against none | M1 | 10 | -35.3% | [-58.5%, +37.8%] | 21 (10) | 0.557 | 1.000 | no |
| Q3: trust2 against none | M2 | 2 | -59.3% | [-73.9%, -44.7%] | 0 (2) | 0.500 | 1.000 | no |
| Q3: trust2 against none | rounds/s | 10 | +75.0% | [-20.0%, +133.3%] | 38 (9) | 0.070 | 1.000 | no |
| Q3: trust2 against aptos | M1 | 10 | +67.0% | [-24.9%, +126.1%] | 43 (10) | 0.131 | 1.000 | no |
| Q3: trust2 against aptos | M2 | 4 | +150.8% | [+5.4%, +10252.9%] | 10 (4) | 0.125 | 1.000 | no |
| Q3: trust2 against aptos | rounds/s | 10 | -38.1% | [-55.0%, +30.0%] | 18 (9) | 0.629 | 1.000 | no |
| Q3: trust2 against failed | M1 | 10 | -47.5% | [-54.2%, -11.2%] | 13 (10) | 0.160 | 1.000 | no |
| Q3: trust2 against failed | M2 | 2 | +2360.0% | [-75.3%, +4795.2%] | 2 (2) | 1.000 | 1.000 | no |
| Q3: trust2 against failed | rounds/s | 10 | +87.5% | [+20.0%, +116.7%] | 49 (10) | 0.025 | 0.914 | no |

## B. Vote routing and leader rule


### silent, votes to next

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 3.4 [3.0, 3.8] | 189.0 [154.3, 224.0] | 1356 [1216, 1454] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 5893 | 0.0 | 0 |
| aptos | 10 | 6.7 [6.0, 7.0] | 36.4 [31.6, 52.0] | 685 [631, 855] | 0.00 [0.00, 0.14] | 0.00 [0.00, 0.00] | 12476 | 0.0 | 0 |
| failed | 10 | 5.9 [5.7, 6.1] | 56.9 [51.4, 64.8] | 832 [735, 906] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 10897 | 0.0 | 0 |
| trust2 | 10 | 6.0 [5.7, 6.2] | 54.5 [51.4, 61.8] | 830 [716, 905] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11073 | 0.0 | 0 |

### silent, votes to all

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 4.8 [4.4, 5.1] | 98.7 [85.0, 118.0] | 855 [736, 904] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 8249 | 0.0 | 0 |
| aptos | 10 | 7.6 [7.2, 7.8] | 19.4 [15.6, 26.4] | 473 [410, 515] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 14050 | 0.0 | 0 |
| failed | 10 | 7.1 [6.9, 7.2] | 27.9 [26.2, 31.1] | 504 [466, 558] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 13134 | 0.0 | 0 |
| trust2 | 10 | 7.2 [6.9, 7.2] | 27.5 [25.6, 31.2] | 508 [461, 558] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 13176 | 0.0 | 0 |

### silent: votes to all against votes to the next leader

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| silent, none: votes to all against the next leader | M1 | 10 | -47.3% | [-49.1%, -46.0%] | 0 (10) | 0.002 | 0.023 | no |
| silent, none: votes to all against the next leader | M2 | 10 | -38.7% | [-39.4%, -36.9%] | 0 (10) | 0.002 | 0.023 | no |
| silent, none: votes to all against the next leader | rounds/s | 10 | +41.8% | [+38.2%, +43.7%] | 55 (10) | 0.002 | 0.023 | no |
| silent, aptos: votes to all against the next leader | M1 | 10 | -49.2% | [-50.9%, -41.0%] | 0 (10) | 0.002 | 0.023 | no |
| silent, aptos: votes to all against the next leader | M2 | 10 | -33.9% | [-37.6%, -29.1%] | 0 (10) | 0.002 | 0.023 | no |
| silent, aptos: votes to all against the next leader | rounds/s | 10 | +12.6% | [+10.2%, +15.0%] | 55 (10) | 0.002 | 0.023 | no |
| silent, failed: votes to all against the next leader | M1 | 10 | -50.4% | [-51.7%, -49.0%] | 0 (10) | 0.002 | 0.023 | no |
| silent, failed: votes to all against the next leader | M2 | 10 | -39.1% | [-40.2%, -37.0%] | 0 (10) | 0.002 | 0.023 | no |
| silent, failed: votes to all against the next leader | rounds/s | 10 | +20.3% | [+18.3%, +22.4%] | 55 (10) | 0.002 | 0.023 | no |
| silent, trust2: votes to all against the next leader | M1 | 10 | -50.1% | [-51.6%, -48.3%] | 0 (10) | 0.002 | 0.023 | no |
| silent, trust2: votes to all against the next leader | M2 | 10 | -37.4% | [-39.3%, -35.6%] | 0 (10) | 0.002 | 0.023 | no |
| silent, trust2: votes to all against the next leader | rounds/s | 10 | +18.3% | [+18.0%, +20.0%] | 55 (10) | 0.002 | 0.023 | no |

### late, votes to next

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 6.3 [6.1, 6.5] | 76.9 [68.7, 89.0] | 590 [557, 673] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 12085 | 0.2 | 0 |
| aptos | 10 | 6.2 [6.0, 6.6] | 84.4 [69.3, 99.4] | 613 [551, 651] | 13.61 [10.93, 18.44] | 0.00 [0.00, 0.00] | 11877 | 0.5 | 0 |
| failed | 10 | 6.4 [5.7, 6.6] | 74.7 [64.1, 105.1] | 610 [534, 698] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11989 | 1.3 | 0 |
| trust2 | 10 | 6.4 [5.8, 6.7] | 75.0 [60.4, 104.0] | 604 [539, 805] | 0.00 [0.00, 0.74] | 0.00 [0.00, 0.32] | 12102 | 1.4 | 1 |

### late, votes to all

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 5.6 [5.2, 5.9] | 99.5 [84.7, 128.2] | 689 [622, 785] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 10145 | 46.9 | 0 |
| aptos | 10 | 5.8 [5.1, 5.8] | 96.1 [86.4, 126.0] | 688 [643, 844] | 20.23 [16.64, 27.14] | 0.00 [0.00, 0.00] | 10218 | 46.9 | 0 |
| failed | 10 | 5.4 [5.2, 6.0] | 108.6 [82.0, 122.3] | 752 [645, 793] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 10073 | 46.1 | 0 |
| trust2 | 10 | 5.5 [5.3, 5.8] | 103.6 [92.4, 112.7] | 712 [645, 759] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 10113 | 47.4 | 0 |

### late: votes to all against votes to the next leader

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| late, none: votes to all against the next leader | M1 | 10 | +34.3% | [+17.1%, +51.7%] | 54 (10) | 0.004 | 0.023 | no |
| late, none: votes to all against the next leader | M2 | 10 | +19.4% | [+9.5%, +28.7%] | 53 (10) | 0.006 | 0.023 | no |
| late, none: votes to all against the next leader | rounds/s | 10 | -11.7% | [-15.5%, -9.5%] | 0 (10) | 0.002 | 0.023 | no |
| late, aptos: votes to all against the next leader | M1 | 10 | +17.2% | [-1.9%, +49.5%] | 46 (10) | 0.064 | 0.064 | no |
| late, aptos: votes to all against the next leader | M2 | 10 | +14.4% | [+5.8%, +20.0%] | 55 (10) | 0.002 | 0.023 | no |
| late, aptos: votes to all against the next leader | rounds/s | 10 | -8.7% | [-14.9%, -4.9%] | 0 (10) | 0.002 | 0.023 | yes |
| late, failed: votes to all against the next leader | M1 | 10 | +32.6% | [+11.5%, +56.9%] | 52 (10) | 0.010 | 0.029 | no |
| late, failed: votes to all against the next leader | M2 | 10 | +23.3% | [+12.6%, +34.4%] | 55 (10) | 0.002 | 0.023 | no |
| late, failed: votes to all against the next leader | rounds/s | 10 | -12.6% | [-18.2%, -7.8%] | 0 (9) | 0.004 | 0.023 | no |
| late, trust2: votes to all against the next leader | M1 | 10 | +39.3% | [+15.2%, +48.6%] | 55 (10) | 0.002 | 0.023 | no |
| late, trust2: votes to all against the next leader | M2 | 10 | +16.7% | [+13.4%, +22.4%] | 52 (10) | 0.010 | 0.029 | no |
| late, trust2: votes to all against the next leader | rounds/s | 10 | -12.8% | [-13.7%, -10.9%] | 0 (10) | 0.002 | 0.023 | yes |

### framers, votes to next

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 1.6 [1.5, 1.8] | 781.2 [708.0, 876.8] | 4026 [2810, 5321] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2548 | 0.4 | 0 |
| aptos | 10 | 1.6 [1.5, 1.7] | 806.4 [741.3, 866.0] | 4148 [3454, 5611] | 79.17 [76.67, 83.00] | 0.00 [0.00, 0.00] | 2298 | 0.0 | 0 |
| failed | 10 | 1.6 [1.4, 1.7] | 774.7 [746.8, 897.1] | 3540 [2997, 3982] | 14.48 [9.38, 20.41] | 2.91 [1.94, 3.87] | 2535 | 0.0 | 90 |
| trust2 | 10 | 1.6 [1.4, 1.7] | 810.7 [758.6, 901.1] | 4712 [3058, 9018] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2454 | 0.0 | 0 |

### framers, votes to all

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 1.4 [1.3, 1.5] | 777.1 [716.3, 835.3] | 3312 [2494, 4133] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1828 | 206.8 | 0 |
| aptos | 10 | 1.5 [1.4, 1.5] | 756.4 [705.3, 783.4] | 3132 [2419, 4230] | 74.95 [65.45, 77.82] | 0.00 [0.00, 0.00] | 1841 | 223.8 | 0 |
| failed | 10 | 1.4 [1.3, 1.5] | 782.5 [736.3, 842.5] | 3332 [2705, 4435] | 6.08 [0.58, 10.69] | 1.45 [0.32, 1.94] | 1824 | 211.6 | 39 |
| trust2 | 10 | 1.4 [1.4, 1.5] | 793.6 [734.7, 845.6] | 3182 [2334, 4643] | 0.00 [0.00, 1.99] | 0.00 [0.00, 0.65] | 1798 | 226.4 | 4 |

### framers: votes to all against votes to the next leader

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| framers, none: votes to all against the next leader | M1 | 10 | -4.5% | [-5.7%, +0.4%] | 16 (10) | 0.275 | 0.826 | yes |
| framers, none: votes to all against the next leader | M2 | 10 | -13.0% | [-31.5%, -5.0%] | 6 (10) | 0.027 | 0.164 | no |
| framers, none: votes to all against the next leader | rounds/s | 10 | -11.8% | [-12.5%, -6.7%] | 0 (10) | 0.002 | 0.023 | yes |
| framers, aptos: votes to all against the next leader | M1 | 10 | -6.5% | [-7.8%, -4.6%] | 1 (10) | 0.004 | 0.039 | yes |
| framers, aptos: votes to all against the next leader | M2 | 10 | -24.7% | [-35.7%, -19.9%] | 0 (10) | 0.002 | 0.023 | no |
| framers, aptos: votes to all against the next leader | rounds/s | 10 | -6.5% | [-9.6%, -6.3%] | 0 (8) | 0.008 | 0.055 | yes |
| framers, failed: votes to all against the next leader | M1 | 10 | -0.3% | [-6.6%, +2.9%] | 25 (10) | 0.846 | 1.000 | yes |
| framers, failed: votes to all against the next leader | M2 | 10 | +0.0% | [-15.8%, +2.5%] | 23 (10) | 0.695 | 1.000 | no |
| framers, failed: votes to all against the next leader | rounds/s | 10 | -12.9% | [-17.6%, -9.4%] | 0 (9) | 0.004 | 0.039 | no |
| framers, trust2: votes to all against the next leader | M1 | 10 | -1.1% | [-7.1%, -0.9%] | 13 (10) | 0.160 | 0.641 | yes |
| framers, trust2: votes to all against the next leader | M2 | 10 | -36.3% | [-52.6%, -21.1%] | 2 (10) | 0.006 | 0.047 | no |
| framers, trust2: votes to all against the next leader | rounds/s | 10 | -9.2% | [-12.5%, -6.3%] | 4 (9) | 0.027 | 0.164 | yes |

### Silent leaders: the round by which all three are restricted (M5)

| votes | rule | runs | runs in which all are restricted | M5 |
|---|---|---|---|---|
| next | none | 10 | 0 | - |
| next | aptos | 10 | 10 | 78 [52, 177] |
| next | failed | 10 | 10 | 152 [105, 408] |
| next | trust2 | 10 | 10 | 147 [105, 219] |
| all | none | 10 | 0 | - |
| all | aptos | 10 | 10 | 78 [52, 177] |
| all | failed | 10 | 10 | 144 [105, 408] |
| all | trust2 | 10 | 10 | 144 [105, 219] |

## C. The failure threshold of the Aptos-style rule


### P10, by failure threshold

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| 5% | 10 | 6.5 [6.0, 6.6] | 69.5 [62.0, 91.3] | 574 [531, 683] | 21.96 [16.19, 28.02] | 0.00 [0.00, 0.00] | 12162 | 0.6 | 0 |
| 10% (default) | 10 | 6.2 [6.0, 6.6] | 84.4 [69.3, 99.4] | 613 [551, 651] | 13.61 [10.93, 18.44] | 0.00 [0.00, 0.00] | 11877 | 0.5 | 0 |
| 20% | 10 | 6.3 [5.6, 6.6] | 82.7 [59.5, 125.0] | 581 [536, 784] | 3.63 [0.00, 5.40] | 0.00 [0.00, 0.00] | 11921 | 0.7 | 0 |
| 30% | 10 | 6.2 [6.0, 6.6] | 88.1 [60.6, 102.7] | 614 [559, 731] | 1.08 [0.07, 2.73] | 0.00 [0.00, 0.00] | 11790 | 1.0 | 0 |

### S10, by failure threshold

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| 5% | 10 | 3.0 [2.8, 3.3] | 222.6 [192.2, 255.7] | 1670 [1445, 1951] | 56.18 [48.39, 60.12] | 0.00 [0.00, 0.00] | 5791 | 103.8 | 0 |
| 10% (default) | 10 | 3.3 [2.8, 3.6] | 201.1 [171.3, 248.2] | 1456 [1377, 1836] | 39.85 [36.00, 48.39] | 0.00 [0.00, 0.00] | 6151 | 95.4 | 0 |
| 20% | 10 | 3.2 [2.7, 3.6] | 212.6 [169.1, 264.8] | 1494 [1365, 1867] | 23.56 [18.84, 38.25] | 0.00 [0.00, 0.00] | 6011 | 97.3 | 0 |
| 30% | 10 | 3.0 [2.7, 3.6] | 223.0 [169.6, 257.1] | 1526 [1344, 1650] | 19.94 [11.52, 28.89] | 0.00 [0.00, 0.00] | 5845 | 104.7 | 0 |

## D. The G2 threshold


### Three silent leaders, by threshold (votes to the next leader)

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| ln 10^2 | 10 | 6.4 [5.9, 6.7] | 45.6 [35.9, 58.0] | 726 [606, 881] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11878 | 0.0 | 0 |
| ln 300 | 10 | 6.0 [5.7, 6.2] | 54.5 [51.4, 61.8] | 830 [716, 905] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11073 | 0.0 | 0 |
| ln 10^3 | 10 | 5.5 [5.2, 5.8] | 72.8 [61.4, 80.4] | 904 [806, 1014] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 10088 | 0.0 | 0 |
| ln 10^4 | 10 | 5.2 [4.8, 5.5] | 82.6 [70.6, 99.9] | 962 [861, 1118] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 9477 | 0.0 | 0 |

| threshold | runs | M5 round by which all three are excluded |
|---|---|---|
| ln 10^2 | 10 | 110 [58, 201] |
| ln 300 | 10 | 147 [105, 219] |
| ln 10^3 | 10 | 174 [130, 284] |
| ln 10^4 | 10 | 241 [155, 408] |

### Selection (blocks 1-5)

| threshold | replayed honest convictions, P at 5% and 10% | honest leads | M1 with silent leaders (median) |
|---|---|---|---|
| ln 10^2 | 0 | 14075 | 45.5 |
| ln 300 | 0 | 14075 | 55.5 |
| ln 10^3 | 0 | 14075 | 71.0 |
| ln 10^4 | 0 | 14075 | 87.1 |

The rule fixed before the runs (no replayed conviction under P, then the fewest timeouts with silent leaders) selects: **ln 10^2**. The protocol uses ln 300, set on 2026-11-22.

For reference, model S at 5% and 10% on the same blocks: ln 10^2 23, ln 300 7, ln 10^3 2, ln 10^4 0 in 6911 honest leads.

### Evaluation (blocks 6-10)

| scenario | honest leads (none arm) | replayed, ln 10^2 | replayed, ln 300 | replayed, ln 10^3 | replayed, ln 10^4 | trust2 arm: convictions / honest leads |
|---|---|---|---|---|---|---|
| P2 | 8256 | 0 | 0 | 0 | 0 | 0 / 8250 |
| P5 | 8013 | 0 | 0 | 0 | 0 | 0 / 7989 |
| P10 | 5996 | 0 | 0 | 0 | 0 | 1 / 6057 |
| P20 | 1311 | 0 | 0 | 0 | 0 | 0 / 1275 |
| S2 | 5789 | 2 | 1 | 0 | 0 | 0 / 6003 |
| S5 | 4195 | 4 | 1 | 0 | 0 | 1 / 4089 |
| S10 | 2856 | 16 | 6 | 2 | 1 | 5 / 2753 |
| S20 | 1794 | 36 | 14 | 7 | 3 | 12 / 1940 |
| B2 | 7929 | 0 | 0 | 0 | 0 | 0 / 7890 |
| B5 | 7113 | 0 | 0 | 0 | 0 | 0 / 7084 |
| B10 | 5668 | 0 | 0 | 0 | 0 | 0 / 5775 |
| B20 | 3166 | 0 | 0 | 0 | 0 | 0 / 3186 |
| Q0.5 | 8270 | 0 | 0 | 0 | 0 | 0 / 8258 |
| Q1 | 8168 | 0 | 0 | 0 | 0 | 0 / 8114 |
| Q2 | 3450 | 0 | 0 | 0 | 0 | 0 / 4488 |
| Q3 | 1113 | 0 | 0 | 0 | 0 | 0 / 1147 |

## The sequences of adverse facts (R8; `none` arm, all blocks)

| scenario | honest leads | adverse share | P(adverse after normal) | P(adverse after adverse) | lag-1 autocorrelation | runs of 1 / 2 / 3 / 4+ |
|---|---|---|---|---|---|---|
| P2 | 16474 | 0.0000 | 0.0000 | 0.0000 | +0.000 | 0 / 0 / 0 / 0 |
| P5 | 15997 | 0.0003 | 0.0003 | 0.0000 | -0.000 | 5 / 0 / 0 / 0 |
| P10 | 12087 | 0.0002 | 0.0003 | 0.0000 | -0.000 | 3 / 0 / 0 / 0 |
| P20 | 2593 | 0.0042 | 0.0048 | 0.0000 | -0.004 | 11 / 0 / 0 / 0 |
| S2 | 11835 | 0.0212 | 0.0172 | 0.1960 | +0.178 | 154 / 47 / 1 / 0 |
| S5 | 8149 | 0.0558 | 0.0467 | 0.2138 | +0.160 | 276 / 79 / 7 / 0 |
| S10 | 5813 | 0.1067 | 0.0897 | 0.2471 | +0.152 | 353 / 93 / 24 / 2 |
| S20 | 3854 | 0.1899 | 0.1751 | 0.2627 | +0.082 | 422 / 89 / 32 / 8 |
| B2 | 15778 | 0.0003 | 0.0003 | 0.0000 | -0.000 | 4 / 0 / 0 / 0 |
| B5 | 14101 | 0.0013 | 0.0013 | 0.0526 | +0.051 | 17 / 1 / 0 / 0 |
| B10 | 11379 | 0.0043 | 0.0044 | 0.0208 | +0.016 | 47 / 1 / 0 / 0 |
| B20 | 6372 | 0.0132 | 0.0135 | 0.0385 | +0.023 | 78 / 3 / 0 / 0 |
| Q0.5 | 16494 | 0.0000 | 0.0000 | 0.0000 | +0.000 | 0 / 0 / 0 / 0 |
| Q1 | 16322 | 0.0000 | 0.0000 | 0.0000 | +0.000 | 0 / 0 / 0 / 0 |
| Q2 | 8169 | 0.0001 | 0.0001 | 0.0000 | -0.000 | 1 / 0 / 0 / 0 |
| Q3 | 2238 | 0.0004 | 0.0005 | 0.0000 | -0.001 | 1 / 0 / 0 / 0 |

Convictions per threshold: expected if the facts were independent, expected under the fitted two-state chain (200 simulated sets of sequences each), and replayed.

| scenario | honest leads | ln 10^2: independent / chain / replayed | ln 300: independent / chain / replayed | ln 10^3: independent / chain / replayed | ln 10^4: independent / chain / replayed |
|---|---|---|---|---|---|
| P2 | 16474 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| P5 | 15997 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| P10 | 12087 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| P20 | 2593 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| S2 | 11835 | 0.12 / 7.73 / 3 | 0.01 / 1.91 / 1 | 0.00 / 0.38 / 0 | 0.00 / 0.07 / 0 |
| S5 | 8149 | 1.83 / 17.39 / 10 | 0.29 / 5.12 / 1 | 0.02 / 1.25 / 0 | 0.00 / 0.21 / 0 |
| S10 | 5813 | 10.17 / 32.80 / 33 | 2.70 / 12.39 / 13 | 0.71 / 4.32 / 4 | 0.03 / 1.03 / 1 |
| S20 | 3854 | 33.90 / 48.52 / 56 | 12.96 / 21.36 / 23 | 4.53 / 8.38 / 10 | 0.71 / 1.76 / 4 |
| B2 | 15778 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| B5 | 14101 | 0.00 / 0.07 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| B10 | 11379 | 0.01 / 0.02 / 0 | 0.00 / 0.01 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| B20 | 6372 | 0.01 / 0.09 / 0 | 0.00 / 0.01 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| Q0.5 | 16494 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| Q1 | 16322 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| Q2 | 8169 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| Q3 | 2238 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
