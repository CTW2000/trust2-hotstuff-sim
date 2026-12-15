# The leader rules under lateness (DESIGN.md 15.53): 930 runs, blocks [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Median [min, max] over the runs of an arm unless stated. A run in which nothing commits after the warm-up has no latency and counts 0 rounds per second.

## A. Four rules, four models of lateness


### P2: model P, 2% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.7 [8.7, 8.7] | 0.0 [0.0, 0.0] | 344 [343, 345] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16520 | 0.0 | 0 |
| aptos | 10 | 8.7 [8.6, 8.7] | 0.0 [0.0, 1.2] | 344 [344, 353] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16482 | 0.0 | 0 |
| failed | 10 | 8.7 [8.6, 8.7] | 0.0 [0.0, 1.2] | 345 [344, 359] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16494 | 0.1 | 0 |
| trust2 | 10 | 8.7 [8.6, 8.7] | 0.0 [0.0, 2.5] | 345 [343, 363] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16490 | 0.1 | 0 |

### P5: model P, 5% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.5 [8.3, 8.5] | 1.9 [0.0, 5.7] | 355 [350, 374] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16086 | 0.1 | 0 |
| aptos | 10 | 8.5 [8.3, 8.6] | 1.9 [0.0, 7.6] | 356 [349, 379] | 0.00 [0.00, 1.31] | 0.00 [0.00, 0.00] | 16088 | 0.1 | 0 |
| failed | 10 | 8.4 [8.3, 8.5] | 2.5 [1.2, 8.8] | 357 [353, 393] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16031 | 0.1 | 0 |
| trust2 | 10 | 8.4 [8.3, 8.5] | 2.2 [0.6, 6.3] | 356 [350, 382] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16044 | 0.2 | 0 |

### P10: model P, 10% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 6.4 [6.0, 6.7] | 72.5 [58.4, 102.2] | 578 [542, 679] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 12188 | 0.7 | 0 |
| aptos | 10 | 6.2 [6.1, 6.6] | 82.0 [69.7, 88.2] | 614 [540, 623] | 12.90 [9.48, 17.36] | 0.00 [0.00, 0.00] | 11991 | 0.8 | 0 |
| failed | 10 | 6.2 [5.8, 6.6] | 86.0 [57.5, 113.6] | 596 [562, 710] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11877 | 1.0 | 0 |
| trust2 | 10 | 6.4 [5.9, 6.8] | 75.5 [53.2, 107.4] | 580 [505, 694] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 12215 | 0.7 | 0 |

### P20: model P, 20% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 1.3 [1.2, 1.4] | 946.3 [909.8, 1040.4] | 6528 [4418, 10775] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2569 | 4.7 | 0 |
| aptos | 10 | 1.3 [1.2, 1.4] | 949.5 [871.1, 1052.9] | 6361 [3942, 8824] | 75.22 [71.29, 80.32] | 0.00 [0.00, 0.00] | 2576 | 9.3 | 0 |
| failed | 10 | 1.3 [1.2, 1.3] | 954.0 [897.6, 1008.5] | 8340 [6116, 10089] | 11.72 [4.99, 18.93] | 2.74 [1.61, 4.84] | 2503 | 6.0 | 95 |
| trust2 | 10 | 1.3 [1.2, 1.4] | 932.3 [906.9, 979.9] | 7207 [4583, 10042] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2581 | 4.3 | 0 |

### S2: model S, 2% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 6.3 [5.2, 6.8] | 44.6 [35.5, 83.1] | 758 [608, 983] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11884 | 21.4 | 0 |
| aptos | 10 | 6.3 [5.8, 6.9] | 47.7 [30.3, 60.9] | 752 [608, 828] | 7.86 [6.58, 14.34] | 0.00 [0.00, 0.00] | 12056 | 19.2 | 0 |
| failed | 10 | 6.3 [6.0, 7.0] | 47.2 [33.3, 56.2] | 738 [586, 768] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 12123 | 18.8 | 0 |
| trust2 | 10 | 6.1 [5.7, 6.9] | 51.3 [31.8, 64.2] | 768 [609, 960] | 0.00 [0.00, 0.17] | 0.00 [0.00, 0.32] | 11722 | 22.6 | 1 |

### S5: model S, 5% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 4.2 [3.7, 4.7] | 126.0 [107.5, 160.1] | 1166 [1038, 1337] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 8066 | 56.9 | 0 |
| aptos | 10 | 4.2 [3.8, 4.9] | 132.9 [90.6, 154.9] | 1194 [1016, 1375] | 26.48 [21.27, 35.17] | 0.00 [0.00, 0.00] | 8159 | 57.0 | 0 |
| failed | 10 | 4.4 [3.9, 4.9] | 119.6 [93.1, 145.1] | 1107 [999, 1245] | 0.00 [0.00, 1.80] | 0.00 [0.00, 0.32] | 8422 | 52.4 | 2 |
| trust2 | 10 | 4.3 [3.7, 5.4] | 121.5 [74.4, 172.7] | 1094 [921, 1638] | 0.09 [0.00, 2.04] | 0.13 [0.00, 0.65] | 8469 | 51.5 | 6 |

### S10: model S, 10% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 3.1 [2.7, 3.4] | 214.0 [183.5, 266.1] | 1450 [1306, 1836] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 5956 | 100.2 | 0 |
| aptos | 10 | 3.0 [2.4, 3.5] | 223.1 [175.3, 308.2] | 1620 [1402, 2272] | 43.58 [26.52, 59.93] | 0.00 [0.00, 0.00] | 5817 | 103.1 | 0 |
| failed | 10 | 3.1 [2.8, 3.4] | 215.5 [183.2, 257.1] | 1470 [1204, 1718] | 0.04 [0.00, 2.25] | 0.16 [0.00, 0.32] | 5951 | 101.0 | 5 |
| trust2 | 10 | 3.2 [2.6, 3.4] | 206.5 [182.0, 287.2] | 1474 [1240, 1613] | 0.00 [0.00, 2.79] | 0.00 [0.00, 0.32] | 5977 | 100.9 | 3 |

### S20: model S, 20% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 2.0 [1.9, 2.3] | 373.3 [318.6, 412.6] | 2321 [1771, 3058] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 3961 | 189.6 | 0 |
| aptos | 10 | 2.0 [1.7, 2.5] | 368.9 [293.0, 458.5] | 2562 [1965, 3154] | 68.87 [61.04, 71.82] | 0.00 [0.00, 0.00] | 3918 | 193.2 | 0 |
| failed | 10 | 2.0 [1.8, 2.2] | 396.5 [346.2, 444.4] | 2096 [1786, 2236] | 4.47 [1.59, 9.49] | 1.13 [0.32, 1.61] | 3806 | 194.7 | 33 |
| trust2 | 10 | 2.0 [1.6, 2.2] | 389.0 [340.6, 490.4] | 2231 [1824, 3194] | 3.75 [1.19, 6.96] | 0.81 [0.32, 1.29] | 3784 | 198.2 | 27 |

### B2: model B, 2% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.2 [8.2, 8.4] | 7.7 [6.3, 7.7] | 432 [391, 510] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 15740 | 0.4 | 0 |
| aptos | 10 | 8.2 [8.2, 8.4] | 7.6 [6.3, 7.7] | 432 [356, 447] | 4.51 [3.99, 4.92] | 0.00 [0.00, 0.00] | 15745 | 0.4 | 0 |
| failed | 10 | 8.3 [8.1, 8.4] | 7.6 [6.3, 9.1] | 430 [380, 490] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 15730 | 0.5 | 0 |
| trust2 | 10 | 8.2 [8.2, 8.4] | 7.7 [6.3, 7.7] | 438 [424, 463] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 15732 | 0.8 | 0 |

### B5: model B, 5% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 7.4 [7.3, 7.5] | 21.6 [19.6, 23.7] | 764 [634, 795] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 14142 | 1.3 | 0 |
| aptos | 10 | 7.4 [7.3, 7.5] | 22.1 [19.6, 23.9] | 744 [608, 1102] | 8.52 [7.53, 12.67] | 0.00 [0.00, 0.00] | 14076 | 2.1 | 0 |
| failed | 10 | 7.5 [7.3, 7.7] | 20.1 [17.2, 23.8] | 713 [641, 825] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 14214 | 1.2 | 0 |
| trust2 | 10 | 7.5 [7.3, 7.6] | 20.8 [17.2, 23.8] | 716 [576, 741] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 14233 | 0.8 | 0 |

### B10: model B, 10% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 6.0 [5.7, 6.2] | 55.1 [47.5, 65.5] | 1174 [1094, 1295] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11382 | 3.6 | 0 |
| aptos | 10 | 5.8 [5.6, 6.1] | 60.1 [49.8, 68.3] | 1202 [1050, 1919] | 18.49 [16.92, 21.79] | 0.00 [0.00, 0.00] | 11168 | 4.7 | 0 |
| failed | 10 | 6.0 [5.8, 6.1] | 55.1 [52.4, 57.9] | 1200 [1145, 1254] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11339 | 4.3 | 0 |
| trust2 | 10 | 6.0 [5.8, 6.2] | 53.8 [49.0, 58.8] | 1229 [1147, 1305] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11455 | 4.0 | 0 |

### B20: model B, 20% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 3.4 [3.1, 3.6] | 187.4 [165.9, 211.1] | 2029 [1922, 2268] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 6501 | 11.8 | 0 |
| aptos | 10 | 2.9 [2.6, 3.1] | 236.9 [218.3, 274.4] | 2313 [1972, 2558] | 62.35 [54.84, 65.98] | 0.00 [0.00, 0.00] | 5543 | 33.4 | 0 |
| failed | 10 | 3.3 [3.1, 3.7] | 191.3 [160.7, 215.7] | 2134 [1950, 2439] | 0.35 [0.00, 2.97] | 0.32 [0.00, 0.65] | 6498 | 11.4 | 7 |
| trust2 | 10 | 3.4 [3.1, 3.6] | 188.8 [173.5, 218.3] | 2070 [1914, 2584] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 6464 | 10.7 | 0 |

### Q0.5: model Q, 0.5% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.7 [8.5, 8.7] | 0.0 [0.0, 0.0] | 345 [344, 351] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16493 | 0.0 | 0 |
| aptos | 10 | 8.7 [8.7, 8.7] | 0.0 [0.0, 0.6] | 345 [343, 347] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16514 | 0.0 | 0 |
| failed | 10 | 8.7 [8.6, 8.8] | 0.0 [0.0, 0.0] | 346 [342, 348] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16517 | 0.0 | 0 |
| trust2 | 10 | 8.7 [8.5, 8.7] | 0.0 [0.0, 1.2] | 345 [344, 352] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16495 | 0.0 | 0 |

### Q1: model Q, 1% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 8.6 [8.4, 8.6] | 0.0 [0.0, 1.2] | 349 [347, 354] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16300 | 0.0 | 0 |
| aptos | 10 | 8.6 [8.4, 8.6] | 0.0 [0.0, 3.1] | 349 [346, 361] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16283 | 0.0 | 0 |
| failed | 10 | 8.6 [8.4, 8.6] | 0.0 [0.0, 1.8] | 350 [348, 357] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16274 | 0.0 | 0 |
| trust2 | 10 | 8.6 [8.5, 8.6] | 0.0 [0.0, 1.2] | 348 [347, 354] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 16312 | 0.0 | 0 |

### Q2: model Q, 2% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 4.0 [2.2, 7.8] | 177.5 [13.5, 404.7] | 2064 [382, 6034] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 7921 | 0.6 | 0 |
| aptos | 10 | 4.8 [1.5, 7.9] | 131.4 [9.4, 588.0] | 2224 [404, 8965] | 9.78 [0.00, 57.85] | 0.00 [0.00, 0.00] | 8218 | 0.1 | 0 |
| failed | 10 | 5.0 [3.2, 7.6] | 108.3 [14.5, 267.3] | 2398 [467, 6359] | 1.28 [0.00, 7.97] | 0.30 [0.00, 1.61] | 9636 | 0.1 | 14 |
| trust2 | 10 | 3.4 [2.2, 5.5] | 227.6 [103.3, 381.6] | 4796 [1152, 10041] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 6733 | 0.1 | 0 |

### Q3: model Q, 3% late

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 0.3 [0.1, 0.4] | 3278.3 [2073.2, 7040.0] | 69050 [13062, 125039] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2182 | 0.0 | 0 |
| aptos | 10 | 0.2 [0.1, 0.8] | 4325.0 [1146.7, 7040.0] | 57574 [31821, 83328] | 0.00 [0.00, 25.81] | 0.00 [0.00, 0.00] | 2149 | 0.0 | 0 |
| failed | 10 | 0.3 [0.2, 0.8] | 2396.8 [1060.0, 4805.6] | 12581 [370, 59899] | 0.00 [0.00, 13.15] | 0.00 [0.00, 2.58] | 2284 | 0.0 | 17 |
| trust2 | 10 | 0.3 [0.2, 0.7] | 2462.2 [1253.6, 5303.0] | 8210 [1019, 50204] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2217 | 0.5 | 0 |

### Model P: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| P2: trust2 against none | M1 | 8 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| P2: trust2 against none | M2 | 10 | +0.0% | [+0.0%, +0.3%] | 10 (4) | 0.125 | 1.000 | yes |
| P2: trust2 against none | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 0 (2) | 0.500 | 1.000 | yes |
| P2: trust2 against aptos | M1 | 9 | +0.0% | [+0.0%, +0.0%] | 2 (2) | 1.000 | 1.000 | yes |
| P2: trust2 against aptos | M2 | 10 | +0.0% | [-0.3%, +0.3%] | 22 (8) | 0.641 | 1.000 | yes |
| P2: trust2 against aptos | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 5 (3) | 0.500 | 1.000 | yes |
| P2: trust2 against failed | M1 | 8 | +0.0% | [-50.0%, +0.0%] | 0 (2) | 0.500 | 1.000 | no |
| P2: trust2 against failed | M2 | 10 | +0.0% | [-0.3%, +0.3%] | 16.5 (7) | 0.719 | 1.000 | yes |
| P2: trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 3 (3) | 1.000 | 1.000 | yes |
| P5: trust2 against none | M1 | 7 | +0.4% | [-67.2%, +154.3%] | 17 (7) | 0.688 | 1.000 | no |
| P5: trust2 against none | M2 | 10 | +0.4% | [-3.0%, +1.4%] | 25 (9) | 0.820 | 1.000 | yes |
| P5: trust2 against none | rounds/s | 10 | +0.0% | [-1.2%, +0.0%] | 8 (5) | 1.000 | 1.000 | yes |
| P5: trust2 against aptos | M1 | 8 | -24.9% | [-42.1%, +85.9%] | 21 (8) | 0.742 | 1.000 | no |
| P5: trust2 against aptos | M2 | 10 | -0.0% | [-2.2%, +1.7%] | 24 (10) | 0.770 | 1.000 | yes |
| P5: trust2 against aptos | rounds/s | 10 | +0.0% | [-1.2%, +0.6%] | 15 (7) | 0.922 | 1.000 | yes |
| P5: trust2 against failed | M1 | 10 | -12.7% | [-48.5%, +43.3%] | 28 (10) | 1.000 | 1.000 | no |
| P5: trust2 against failed | M2 | 10 | -0.3% | [-0.6%, +1.1%] | 21.5 (9) | 0.938 | 1.000 | yes |
| P5: trust2 against failed | rounds/s | 10 | +0.0% | [-0.6%, +0.6%] | 14.5 (6) | 0.500 | 1.000 | yes |
| P10: trust2 against none | M1 | 10 | -2.4% | [-10.4%, +12.8%] | 30 (10) | 0.846 | 1.000 | yes |
| P10: trust2 against none | M2 | 10 | +1.6% | [-6.8%, +7.7%] | 29 (10) | 0.922 | 1.000 | yes |
| P10: trust2 against none | rounds/s | 10 | -0.8% | [-1.6%, +1.6%] | 20 (9) | 0.797 | 1.000 | yes |
| P10: trust2 against aptos | M1 | 10 | -14.1% | [-23.1%, -1.1%] | 14 (10) | 0.193 | 1.000 | no |
| P10: trust2 against aptos | M2 | 10 | -6.5% | [-8.9%, +4.7%] | 22 (10) | 0.625 | 1.000 | yes |
| P10: trust2 against aptos | rounds/s | 10 | +3.1% | [+1.6%, +4.8%] | 41 (10) | 0.180 | 1.000 | yes |
| P10: trust2 against failed | M1 | 10 | -12.3% | [-21.4%, -9.4%] | 10 (10) | 0.084 | 1.000 | no |
| P10: trust2 against failed | M2 | 10 | -3.0% | [-11.5%, +1.2%] | 14 (10) | 0.193 | 1.000 | yes |
| P10: trust2 against failed | rounds/s | 10 | +3.2% | [+1.6%, +4.7%] | 39 (9) | 0.055 | 1.000 | yes |
| P20: trust2 against none | M1 | 10 | -1.8% | [-6.6%, +1.9%] | 17 (10) | 0.322 | 1.000 | yes |
| P20: trust2 against none | M2 | 10 | +18.9% | [-4.7%, +36.1%] | 40 (10) | 0.232 | 1.000 | no |
| P20: trust2 against none | rounds/s | 10 | +3.8% | [+0.0%, +8.3%] | 20 (6) | 0.062 | 1.000 | yes |
| P20: trust2 against aptos | M1 | 10 | -2.0% | [-4.3%, +1.0%] | 17 (10) | 0.322 | 1.000 | yes |
| P20: trust2 against aptos | M2 | 10 | +24.5% | [+12.5%, +44.4%] | 46 (10) | 0.064 | 1.000 | no |
| P20: trust2 against aptos | rounds/s | 10 | +3.8% | [+0.0%, +8.3%] | 16 (6) | 0.281 | 1.000 | yes |
| P20: trust2 against failed | M1 | 10 | -1.5% | [-2.8%, +1.4%] | 18 (10) | 0.375 | 1.000 | yes |
| P20: trust2 against failed | M2 | 10 | -7.8% | [-13.9%, +3.7%] | 17 (10) | 0.322 | 1.000 | yes |
| P20: trust2 against failed | rounds/s | 10 | +3.8% | [+0.0%, +7.7%] | 15 (5) | 0.062 | 1.000 | yes |

### Model S: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| S2: trust2 against none | M1 | 10 | +5.1% | [-18.7%, +42.6%] | 35 (10) | 0.492 | 1.000 | no |
| S2: trust2 against none | M2 | 10 | +4.3% | [-7.0%, +16.6%] | 33 (10) | 0.625 | 1.000 | no |
| S2: trust2 against none | rounds/s | 10 | -2.3% | [-9.4%, +6.2%] | 19 (9) | 0.734 | 1.000 | yes |
| S2: trust2 against aptos | M1 | 10 | +6.8% | [-22.2%, +59.8%] | 36 (10) | 0.432 | 1.000 | no |
| S2: trust2 against aptos | M2 | 10 | +2.8% | [-11.5%, +32.4%] | 35 (10) | 0.492 | 1.000 | no |
| S2: trust2 against aptos | rounds/s | 10 | -3.1% | [-12.8%, +8.3%] | 18 (9) | 0.629 | 1.000 | yes |
| S2: trust2 against failed | M1 | 10 | +6.7% | [-4.7%, +42.3%] | 38 (10) | 0.322 | 1.000 | no |
| S2: trust2 against failed | M2 | 10 | +9.9% | [-2.5%, +22.9%] | 42 (10) | 0.160 | 1.000 | no |
| S2: trust2 against failed | rounds/s | 10 | -1.6% | [-9.5%, +1.6%] | 14 (9) | 0.344 | 1.000 | yes |
| S5: trust2 against none | M1 | 10 | -3.2% | [-13.0%, +0.6%] | 14 (10) | 0.193 | 1.000 | yes |
| S5: trust2 against none | M2 | 10 | -6.9% | [-9.6%, +3.2%] | 20 (10) | 0.492 | 1.000 | yes |
| S5: trust2 against none | rounds/s | 10 | +0.0% | [+0.0%, +6.7%] | 15 (6) | 0.438 | 1.000 | yes |
| S5: trust2 against aptos | M1 | 10 | -9.5% | [-18.2%, +24.4%] | 27 (10) | 1.000 | 1.000 | no |
| S5: trust2 against aptos | M2 | 10 | -8.5% | [-18.4%, +6.5%] | 20 (10) | 0.492 | 1.000 | no |
| S5: trust2 against aptos | rounds/s | 10 | +6.1% | [-11.1%, +9.8%] | 29 (10) | 0.922 | 1.000 | yes |
| S5: trust2 against failed | M1 | 10 | -4.8% | [-18.7%, +22.4%] | 30 (10) | 0.846 | 1.000 | no |
| S5: trust2 against failed | M2 | 10 | -2.7% | [-5.7%, +5.4%] | 26 (10) | 0.922 | 1.000 | yes |
| S5: trust2 against failed | rounds/s | 10 | +3.7% | [-8.0%, +9.6%] | 15 (8) | 0.742 | 1.000 | yes |
| S10: trust2 against none | M1 | 10 | +2.8% | [-8.9%, +11.7%] | 29 (10) | 0.922 | 1.000 | yes |
| S10: trust2 against none | M2 | 10 | +1.6% | [-10.9%, +8.0%] | 25 (10) | 0.846 | 1.000 | yes |
| S10: trust2 against none | rounds/s | 10 | -1.5% | [-6.4%, +6.7%] | 24 (9) | 0.883 | 1.000 | yes |
| S10: trust2 against aptos | M1 | 10 | -7.7% | [-14.4%, +5.4%] | 21 (10) | 0.557 | 1.000 | yes |
| S10: trust2 against aptos | M2 | 10 | -10.0% | [-16.8%, -4.1%] | 4 (10) | 0.014 | 0.479 | no |
| S10: trust2 against aptos | rounds/s | 10 | +4.9% | [-3.3%, +11.7%] | 35 (10) | 0.477 | 1.000 | yes |
| S10: trust2 against failed | M1 | 10 | -1.8% | [-12.9%, +4.8%] | 26 (10) | 0.922 | 1.000 | yes |
| S10: trust2 against failed | M2 | 10 | -3.1% | [-10.0%, +9.6%] | 26 (10) | 0.922 | 1.000 | yes |
| S10: trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +6.7%] | 12 (6) | 0.844 | 1.000 | yes |
| S20: trust2 against none | M1 | 10 | +5.3% | [-4.1%, +18.0%] | 39 (10) | 0.275 | 1.000 | no |
| S20: trust2 against none | M2 | 10 | -0.3% | [-7.1%, +20.9%] | 30 (10) | 0.846 | 1.000 | no |
| S20: trust2 against none | rounds/s | 10 | -4.8% | [-10.0%, +0.0%] | 11 (8) | 0.367 | 1.000 | yes |
| S20: trust2 against aptos | M1 | 10 | +7.2% | [-10.6%, +29.5%] | 39 (10) | 0.275 | 1.000 | no |
| S20: trust2 against aptos | M2 | 10 | -3.7% | [-22.7%, +7.3%] | 21 (10) | 0.557 | 1.000 | no |
| S20: trust2 against aptos | rounds/s | 10 | -2.4% | [-16.7%, +11.1%] | 23 (10) | 0.695 | 1.000 | no |
| S20: trust2 against failed | M1 | 10 | +1.1% | [-3.2%, +10.0%] | 34 (10) | 0.557 | 1.000 | yes |
| S20: trust2 against failed | M2 | 10 | +13.4% | [+3.9%, +36.9%] | 52 (10) | 0.010 | 0.352 | no |
| S20: trust2 against failed | rounds/s | 10 | -2.3% | [-5.6%, +0.0%] | 5 (6) | 0.312 | 1.000 | yes |

### Model B: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| B2: trust2 against none | M1 | 10 | +0.0% | [-0.4%, +0.4%] | 30 (10) | 0.846 | 1.000 | yes |
| B2: trust2 against none | M2 | 10 | +0.4% | [-1.6%, +5.4%] | 36 (10) | 0.432 | 1.000 | yes |
| B2: trust2 against none | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 5 (4) | 1.000 | 1.000 | yes |
| B2: trust2 against aptos | M1 | 10 | +0.1% | [-0.2%, +0.6%] | 34 (10) | 0.557 | 1.000 | yes |
| B2: trust2 against aptos | M2 | 10 | +2.5% | [-0.4%, +8.2%] | 44 (10) | 0.105 | 1.000 | yes |
| B2: trust2 against aptos | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 7 (4) | 0.500 | 1.000 | yes |
| B2: trust2 against failed | M1 | 10 | +0.2% | [+0.0%, +0.5%] | 28 (9) | 0.570 | 1.000 | yes |
| B2: trust2 against failed | M2 | 10 | +1.4% | [-4.8%, +7.7%] | 32 (10) | 0.695 | 1.000 | yes |
| B2: trust2 against failed | rounds/s | 10 | +0.0% | [-0.6%, +0.0%] | 4 (4) | 0.875 | 1.000 | yes |
| B5: trust2 against none | M1 | 10 | -6.1% | [-13.5%, +3.4%] | 16 (10) | 0.275 | 1.000 | yes |
| B5: trust2 against none | M2 | 10 | -5.6% | [-11.4%, -2.3%] | 14 (10) | 0.193 | 1.000 | yes |
| B5: trust2 against none | rounds/s | 10 | +1.4% | [+0.0%, +1.4%] | 30 (8) | 0.133 | 1.000 | yes |
| B5: trust2 against aptos | M1 | 10 | -5.9% | [-11.3%, -0.4%] | 7 (10) | 0.037 | 1.000 | yes |
| B5: trust2 against aptos | M2 | 10 | -3.8% | [-12.0%, -1.4%] | 14 (10) | 0.193 | 1.000 | yes |
| B5: trust2 against aptos | rounds/s | 10 | +1.4% | [+1.3%, +1.4%] | 36 (8) | 0.008 | 0.266 | yes |
| B5: trust2 against failed | M1 | 10 | +7.1% | [-10.1%, +13.0%] | 31 (10) | 0.770 | 1.000 | yes |
| B5: trust2 against failed | M2 | 10 | +2.2% | [-8.5%, +5.1%] | 24 (10) | 0.770 | 1.000 | yes |
| B5: trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +1.4%] | 11 (5) | 0.438 | 1.000 | yes |
| B10: trust2 against none | M1 | 10 | +2.5% | [-6.9%, +6.2%] | 26 (10) | 0.922 | 1.000 | yes |
| B10: trust2 against none | M2 | 10 | +3.1% | [+0.3%, +7.6%] | 44 (10) | 0.105 | 1.000 | yes |
| B10: trust2 against none | rounds/s | 10 | +0.0% | [-1.6%, +2.5%] | 18 (7) | 0.578 | 1.000 | yes |
| B10: trust2 against aptos | M1 | 10 | -12.6% | [-16.4%, -0.2%] | 11 (10) | 0.105 | 1.000 | no |
| B10: trust2 against aptos | M2 | 10 | +2.4% | [-5.9%, +7.5%] | 31 (10) | 0.770 | 1.000 | yes |
| B10: trust2 against aptos | rounds/s | 10 | +3.4% | [+0.0%, +5.1%] | 48 (10) | 0.033 | 1.000 | yes |
| B10: trust2 against failed | M1 | 10 | -4.3% | [-7.0%, +1.7%] | 21 (10) | 0.557 | 1.000 | yes |
| B10: trust2 against failed | M2 | 10 | +2.2% | [-2.6%, +6.8%] | 38 (10) | 0.322 | 1.000 | yes |
| B10: trust2 against failed | rounds/s | 10 | +0.0% | [-0.8%, +3.3%] | 22 (7) | 0.203 | 1.000 | yes |
| B20: trust2 against none | M1 | 10 | +2.0% | [-6.6%, +10.3%] | 33 (10) | 0.625 | 1.000 | yes |
| B20: trust2 against none | M2 | 10 | +3.7% | [-4.5%, +6.7%] | 37 (10) | 0.375 | 1.000 | yes |
| B20: trust2 against none | rounds/s | 10 | +0.0% | [-5.8%, +6.2%] | 14 (7) | 1.000 | 1.000 | yes |
| B20: trust2 against aptos | M1 | 10 | -21.5% | [-24.0%, -16.5%] | 0 (10) | 0.002 | 0.070 | no |
| B20: trust2 against aptos | M2 | 10 | -6.8% | [-15.8%, -3.5%] | 10 (10) | 0.084 | 1.000 | no |
| B20: trust2 against aptos | rounds/s | 10 | +17.2% | [+16.7%, +19.3%] | 55 (10) | 0.002 | 0.070 | no |
| B20: trust2 against failed | M1 | 10 | +3.2% | [-4.3%, +4.7%] | 33 (10) | 0.625 | 1.000 | yes |
| B20: trust2 against failed | M2 | 10 | +0.9% | [-4.5%, +4.7%] | 29 (10) | 0.922 | 1.000 | yes |
| B20: trust2 against failed | rounds/s | 10 | +0.0% | [-3.0%, +0.0%] | 10 (6) | 1.000 | 1.000 | yes |

### Model Q: trust2 against the other rules

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| Q0.5: trust2 against none | M1 | 9 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| Q0.5: trust2 against none | M2 | 10 | +0.0% | [+0.0%, +0.1%] | 7.5 (4) | 0.500 | 1.000 | yes |
| Q0.5: trust2 against none | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| Q0.5: trust2 against aptos | M1 | 9 | +0.0% | [+0.0%, +0.0%] | 0 (1) | 1.000 | 1.000 | yes |
| Q0.5: trust2 against aptos | M2 | 10 | +0.1% | [+0.0%, +0.3%] | 22 (7) | 0.219 | 1.000 | yes |
| Q0.5: trust2 against aptos | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 0 (2) | 0.500 | 1.000 | yes |
| Q0.5: trust2 against failed | M1 | 9 | +0.0% | [+0.0%, +0.0%] | 0 (0) | 1.000 | 1.000 | yes |
| Q0.5: trust2 against failed | M2 | 10 | +0.0% | [-0.1%, +0.6%] | 22 (7) | 0.203 | 1.000 | yes |
| Q0.5: trust2 against failed | rounds/s | 10 | +0.0% | [-0.6%, +0.0%] | 3.5 (4) | 0.750 | 1.000 | yes |
| Q1: trust2 against none | M1 | 7 | +0.0% | [-100.0%, +0.0%] | 0 (3) | 0.250 | 1.000 | no |
| Q1: trust2 against none | M2 | 10 | +0.0% | [-0.6%, +0.3%] | 14 (7) | 1.000 | 1.000 | yes |
| Q1: trust2 against none | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 7 (4) | 0.625 | 1.000 | yes |
| Q1: trust2 against aptos | M1 | 8 | +0.0% | [-67.0%, +0.0%] | 0 (3) | 0.250 | 1.000 | no |
| Q1: trust2 against aptos | M2 | 10 | -0.1% | [-1.1%, +0.3%] | 13 (8) | 0.547 | 1.000 | yes |
| Q1: trust2 against aptos | rounds/s | 10 | +0.0% | [+0.0%, +0.0%] | 7 (4) | 0.625 | 1.000 | yes |
| Q1: trust2 against failed | M1 | 8 | +0.0% | [-100.0%, +0.0%] | 1 (4) | 0.250 | 1.000 | no |
| Q1: trust2 against failed | M2 | 10 | -0.1% | [-0.9%, +0.3%] | 13.5 (8) | 0.570 | 1.000 | yes |
| Q1: trust2 against failed | rounds/s | 10 | +0.0% | [+0.0%, +1.2%] | 18 (6) | 0.125 | 1.000 | yes |
| Q2: trust2 against none | M1 | 10 | +13.6% | [-21.6%, +64.1%] | 36 (10) | 0.432 | 1.000 | no |
| Q2: trust2 against none | M2 | 10 | +89.1% | [+2.7%, +424.9%] | 50 (10) | 0.020 | 0.684 | no |
| Q2: trust2 against none | rounds/s | 10 | -4.2% | [-26.5%, +15.8%] | 22 (10) | 0.625 | 1.000 | no |
| Q2: trust2 against aptos | M1 | 10 | +76.0% | [-41.2%, +178.9%] | 44 (10) | 0.105 | 1.000 | no |
| Q2: trust2 against aptos | M2 | 10 | +55.7% | [-22.8%, +185.1%] | 40 (10) | 0.232 | 1.000 | no |
| Q2: trust2 against aptos | rounds/s | 10 | -26.7% | [-40.5%, +73.3%] | 27 (10) | 0.973 | 1.000 | no |
| Q2: trust2 against failed | M1 | 10 | +107.7% | [+7.1%, +400.7%] | 49 (10) | 0.027 | 0.902 | no |
| Q2: trust2 against failed | M2 | 10 | +40.0% | [-10.2%, +506.1%] | 42 (10) | 0.160 | 1.000 | no |
| Q2: trust2 against failed | rounds/s | 10 | -23.0% | [-57.9%, -5.3%] | 12 (10) | 0.131 | 1.000 | no |
| Q3: trust2 against none | M1 | 10 | -32.8% | [-46.9%, -18.2%] | 19 (10) | 0.432 | 1.000 | no |
| Q3: trust2 against none | M2 | 2 | +18.7% | [-59.8%, +97.2%] | 2 (2) | 1.000 | 1.000 | no |
| Q3: trust2 against none | rounds/s | 10 | +58.3% | [+33.3%, +87.5%] | 49 (10) | 0.025 | 0.863 | no |
| Q3: trust2 against aptos | M1 | 10 | -34.1% | [-49.9%, +70.6%] | 25 (10) | 0.846 | 1.000 | no |
| Q3: trust2 against aptos | rounds/s | 10 | +83.3% | [-33.3%, +100.0%] | 47 (10) | 0.047 | 1.000 | no |
| Q3: trust2 against failed | M1 | 10 | +5.3% | [-15.5%, +88.8%] | 35 (10) | 0.492 | 1.000 | no |
| Q3: trust2 against failed | M2 | 3 | +140.8% | [-16.2%, +2118.9%] | 5 (3) | 0.500 | 1.000 | no |
| Q3: trust2 against failed | rounds/s | 10 | +0.0% | [-50.0%, +16.7%] | 14 (7) | 1.000 | 1.000 | no |

## B. Vote routing and leader rule


### silent, votes to next

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 3.4 [3.0, 3.8] | 189.0 [154.1, 226.3] | 1368 [1217, 1453] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 5900 | 0.0 | 0 |
| aptos | 10 | 6.7 [6.1, 7.0] | 36.4 [31.6, 50.6] | 684 [635, 841] | 0.00 [0.00, 0.14] | 0.00 [0.00, 0.00] | 12493 | 0.0 | 0 |
| failed | 10 | 6.0 [5.7, 6.1] | 56.1 [51.5, 64.5] | 832 [735, 905] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 10948 | 0.0 | 0 |
| trust2 | 10 | 6.0 [5.8, 6.2] | 54.6 [51.5, 61.9] | 826 [714, 907] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11102 | 0.0 | 0 |

### silent, votes to all

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 4.8 [4.4, 5.1] | 98.7 [85.0, 118.0] | 852 [739, 905] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 8257 | 0.0 | 0 |
| aptos | 10 | 7.6 [7.2, 7.7] | 19.4 [15.7, 26.3] | 472 [411, 524] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 14037 | 0.0 | 0 |
| failed | 10 | 7.1 [7.0, 7.2] | 28.0 [26.2, 31.8] | 502 [466, 560] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 13120 | 0.0 | 0 |
| trust2 | 10 | 7.2 [7.0, 7.2] | 27.5 [25.6, 31.8] | 506 [461, 560] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 13196 | 0.0 | 0 |

### silent: votes to all against votes to the next leader

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| silent, none: votes to all against the next leader | M1 | 10 | -47.1% | [-49.1%, -46.0%] | 0 (10) | 0.002 | 0.023 | no |
| silent, none: votes to all against the next leader | M2 | 10 | -39.0% | [-39.7%, -36.9%] | 0 (10) | 0.002 | 0.023 | no |
| silent, none: votes to all against the next leader | rounds/s | 10 | +41.8% | [+38.2%, +43.5%] | 55 (10) | 0.002 | 0.023 | no |
| silent, aptos: votes to all against the next leader | M1 | 10 | -48.6% | [-50.8%, -41.0%] | 0 (10) | 0.002 | 0.023 | no |
| silent, aptos: votes to all against the next leader | M2 | 10 | -34.0% | [-37.3%, -29.2%] | 0 (10) | 0.002 | 0.023 | no |
| silent, aptos: votes to all against the next leader | rounds/s | 10 | +13.4% | [+10.2%, +14.4%] | 55 (10) | 0.002 | 0.023 | yes |
| silent, failed: votes to all against the next leader | M1 | 10 | -50.7% | [-51.9%, -49.0%] | 0 (10) | 0.002 | 0.023 | no |
| silent, failed: votes to all against the next leader | M2 | 10 | -38.7% | [-40.3%, -36.6%] | 0 (10) | 0.002 | 0.023 | no |
| silent, failed: votes to all against the next leader | rounds/s | 10 | +19.3% | [+18.3%, +20.7%] | 55 (10) | 0.002 | 0.023 | no |
| silent, trust2: votes to all against the next leader | M1 | 10 | -50.2% | [-50.9%, -48.2%] | 0 (10) | 0.002 | 0.023 | no |
| silent, trust2: votes to all against the next leader | M2 | 10 | -37.4% | [-39.2%, -35.6%] | 0 (10) | 0.002 | 0.023 | no |
| silent, trust2: votes to all against the next leader | rounds/s | 10 | +18.5% | [+18.0%, +20.2%] | 55 (10) | 0.002 | 0.023 | no |

### late, votes to next

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 6.4 [6.0, 6.7] | 72.5 [58.4, 102.2] | 578 [542, 679] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 12188 | 0.7 | 0 |
| aptos | 10 | 6.2 [6.1, 6.6] | 82.0 [69.7, 88.2] | 614 [540, 623] | 12.90 [9.48, 17.36] | 0.00 [0.00, 0.00] | 11991 | 0.8 | 0 |
| failed | 10 | 6.2 [5.8, 6.6] | 86.0 [57.5, 113.6] | 596 [562, 710] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11877 | 1.0 | 0 |
| trust2 | 10 | 6.4 [5.9, 6.8] | 75.5 [53.2, 107.4] | 580 [505, 694] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 12215 | 0.7 | 0 |

### late, votes to all

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 5.5 [5.2, 5.8] | 102.5 [80.3, 117.9] | 728 [667, 838] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 10046 | 46.2 | 0 |
| aptos | 10 | 5.7 [5.3, 5.9] | 102.5 [83.2, 118.1] | 698 [610, 781] | 21.77 [18.58, 25.51] | 0.00 [0.00, 0.00] | 10247 | 44.9 | 0 |
| failed | 10 | 5.6 [5.2, 6.0] | 104.8 [90.2, 126.9] | 726 [614, 807] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 10107 | 47.6 | 0 |
| trust2 | 10 | 5.7 [3.8, 6.2] | 99.9 [75.1, 182.7] | 711 [598, 2427] | 0.00 [0.00, 0.18] | 0.00 [0.00, 0.32] | 10039 | 45.6 | 1 |

### late: votes to all against votes to the next leader

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| late, none: votes to all against the next leader | M1 | 10 | +39.9% | [+25.5%, +54.7%] | 54 (10) | 0.004 | 0.023 | no |
| late, none: votes to all against the next leader | M2 | 10 | +25.7% | [+18.8%, +33.3%] | 55 (10) | 0.002 | 0.023 | no |
| late, none: votes to all against the next leader | rounds/s | 10 | -13.7% | [-15.6%, -12.9%] | 0 (10) | 0.002 | 0.023 | no |
| late, aptos: votes to all against the next leader | M1 | 10 | +25.8% | [+11.4%, +48.0%] | 54 (10) | 0.004 | 0.023 | no |
| late, aptos: votes to all against the next leader | M2 | 10 | +15.3% | [+6.6%, +23.1%] | 54 (10) | 0.004 | 0.023 | no |
| late, aptos: votes to all against the next leader | rounds/s | 10 | -11.0% | [-13.8%, -6.5%] | 0 (10) | 0.002 | 0.023 | yes |
| late, failed: votes to all against the next leader | M1 | 10 | +20.8% | [+13.7%, +46.5%] | 51 (10) | 0.014 | 0.029 | no |
| late, failed: votes to all against the next leader | M2 | 10 | +19.9% | [+3.0%, +30.7%] | 48 (10) | 0.037 | 0.037 | no |
| late, failed: votes to all against the next leader | rounds/s | 10 | -10.4% | [-14.5%, -7.2%] | 0 (10) | 0.002 | 0.023 | yes |
| late, trust2: votes to all against the next leader | M1 | 10 | +39.3% | [+15.1%, +70.3%] | 52 (10) | 0.010 | 0.029 | no |
| late, trust2: votes to all against the next leader | M2 | 10 | +15.9% | [+8.9%, +29.7%] | 55 (10) | 0.002 | 0.023 | no |
| late, trust2: votes to all against the next leader | rounds/s | 10 | -11.7% | [-14.7%, -6.3%] | 0 (10) | 0.002 | 0.023 | yes |

### framers, votes to next

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 1.6 [1.5, 1.6] | 799.7 [772.7, 821.8] | 3914 [3145, 5821] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2498 | 0.0 | 0 |
| aptos | 10 | 1.6 [1.3, 1.7] | 808.2 [739.4, 967.3] | 4214 [3042, 5122] | 80.37 [77.33, 84.33] | 0.00 [0.00, 0.00] | 2336 | 0.0 | 0 |
| failed | 10 | 1.6 [1.5, 1.8] | 776.0 [730.0, 862.8] | 3875 [3046, 6006] | 16.05 [9.29, 23.47] | 2.90 [2.58, 4.19] | 2460 | 0.0 | 98 |
| trust2 | 10 | 1.6 [1.5, 1.7] | 770.4 [735.2, 847.5] | 4126 [3105, 4907] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2542 | 0.4 | 0 |

### framers, votes to all

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| none | 10 | 1.4 [1.3, 1.5] | 796.2 [726.3, 848.0] | 3574 [2748, 4318] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1770 | 220.3 | 0 |
| aptos | 10 | 1.4 [1.3, 1.5] | 795.1 [735.4, 816.7] | 3272 [2559, 4501] | 72.95 [70.33, 76.00] | 0.00 [0.00, 0.00] | 1630 | 231.9 | 0 |
| failed | 10 | 1.4 [1.4, 1.5] | 788.8 [743.6, 825.6] | 3427 [2488, 4337] | 4.53 [1.56, 11.48] | 1.29 [0.65, 1.94] | 1779 | 231.0 | 35 |
| trust2 | 10 | 1.4 [1.3, 1.5] | 776.5 [736.1, 845.8] | 3276 [2927, 4920] | 0.00 [0.00, 2.24] | 0.00 [0.00, 0.32] | 1820 | 209.3 | 4 |

### framers: votes to all against votes to the next leader

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| framers, none: votes to all against the next leader | M1 | 10 | -1.2% | [-2.6%, +3.0%] | 22 (10) | 0.625 | 1.000 | yes |
| framers, none: votes to all against the next leader | M2 | 10 | -9.2% | [-16.1%, -6.6%] | 7 (10) | 0.037 | 0.260 | no |
| framers, none: votes to all against the next leader | rounds/s | 10 | -12.5% | [-13.3%, -12.5%] | 0 (10) | 0.002 | 0.023 | yes |
| framers, aptos: votes to all against the next leader | M1 | 10 | -2.1% | [-4.9%, +0.4%] | 11 (10) | 0.105 | 0.633 | yes |
| framers, aptos: votes to all against the next leader | M2 | 10 | -15.8% | [-29.1%, -8.2%] | 2 (10) | 0.006 | 0.047 | no |
| framers, aptos: votes to all against the next leader | rounds/s | 10 | -9.6% | [-12.5%, -6.7%] | 0 (9) | 0.004 | 0.039 | yes |
| framers, failed: votes to all against the next leader | M1 | 10 | -0.4% | [-3.0%, +4.6%] | 27 (10) | 1.000 | 1.000 | yes |
| framers, failed: votes to all against the next leader | M2 | 10 | -10.9% | [-25.2%, +7.1%] | 21 (10) | 0.557 | 1.000 | no |
| framers, failed: votes to all against the next leader | rounds/s | 10 | -12.5% | [-12.5%, -9.6%] | 0 (10) | 0.002 | 0.023 | yes |
| framers, trust2: votes to all against the next leader | M1 | 10 | +1.4% | [-3.1%, +7.9%] | 34 (10) | 0.557 | 1.000 | yes |
| framers, trust2: votes to all against the next leader | M2 | 10 | -6.3% | [-30.8%, +3.8%] | 20 (10) | 0.492 | 1.000 | no |
| framers, trust2: votes to all against the next leader | rounds/s | 10 | -12.1% | [-18.8%, -6.3%] | 0 (9) | 0.004 | 0.039 | no |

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
| 5% | 10 | 6.3 [6.0, 6.6] | 81.6 [61.8, 98.1] | 602 [537, 699] | 25.61 [13.92, 29.10] | 0.00 [0.00, 0.00] | 11948 | 0.8 | 0 |
| 10% (default) | 10 | 6.2 [6.1, 6.6] | 82.0 [69.7, 88.2] | 614 [540, 623] | 12.90 [9.48, 17.36] | 0.00 [0.00, 0.00] | 11991 | 0.8 | 0 |
| 20% | 10 | 6.4 [6.0, 6.8] | 81.2 [59.1, 103.0] | 591 [510, 704] | 4.01 [1.39, 6.59] | 0.00 [0.00, 0.00] | 12065 | 0.7 | 0 |
| 30% | 10 | 6.3 [6.1, 6.8] | 77.5 [59.1, 90.5] | 594 [498, 668] | 1.86 [1.01, 4.30] | 0.00 [0.00, 0.00] | 12117 | 0.9 | 0 |

### S10, by failure threshold

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| 5% | 10 | 3.1 [2.7, 3.4] | 210.3 [187.3, 264.2] | 1628 [1428, 1796] | 54.01 [47.23, 58.83] | 0.00 [0.00, 0.00] | 6006 | 96.2 | 0 |
| 10% (default) | 10 | 3.0 [2.4, 3.5] | 223.1 [175.3, 308.2] | 1620 [1402, 2272] | 43.58 [26.52, 59.93] | 0.00 [0.00, 0.00] | 5817 | 103.1 | 0 |
| 20% | 10 | 3.1 [2.6, 3.4] | 216.8 [184.2, 275.1] | 1540 [1376, 1683] | 26.20 [20.26, 39.52] | 0.00 [0.00, 0.00] | 5907 | 101.2 | 0 |
| 30% | 10 | 3.0 [2.5, 3.5] | 221.8 [170.6, 286.3] | 1526 [1386, 1901] | 16.70 [7.69, 22.74] | 0.00 [0.00, 0.00] | 5970 | 98.5 | 0 |

## D. The G2 threshold


### Three silent leaders, by threshold (votes to the next leader)

| arm | runs | rounds/s | M1 timed-out rounds per 1000 | M2 end-to-end ms | M3 honest restricted % | M4 honest cut % | honest leads | AT per 1000 honest leads | honest convictions |
|---|---|---|---|---|---|---|---|---|---|
| ln 10^2 | 10 | 6.4 [5.9, 6.7] | 45.6 [35.9, 57.7] | 725 [607, 874] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11893 | 0.0 | 0 |
| ln 300 | 10 | 6.0 [5.8, 6.2] | 54.6 [51.5, 61.9] | 826 [714, 907] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 11102 | 0.0 | 0 |
| ln 10^3 | 10 | 5.5 [5.2, 5.8] | 72.3 [61.4, 80.3] | 902 [806, 1016] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 10105 | 0.0 | 0 |
| ln 10^4 | 10 | 5.2 [4.8, 5.5] | 82.2 [70.4, 99.7] | 958 [861, 1116] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 9491 | 0.0 | 0 |

| threshold | runs | M5 round by which all three are excluded |
|---|---|---|
| ln 10^2 | 10 | 110 [58, 201] |
| ln 300 | 10 | 147 [105, 219] |
| ln 10^3 | 10 | 174 [130, 284] |
| ln 10^4 | 10 | 241 [155, 408] |

### Selection (blocks 1-5)

| threshold | replayed honest convictions, P at 5% and 10% | honest leads | M1 with silent leaders (median) |
|---|---|---|---|
| ln 10^2 | 0 | 14219 | 45.6 |
| ln 300 | 0 | 14219 | 55.9 |
| ln 10^3 | 0 | 14219 | 70.8 |
| ln 10^4 | 0 | 14219 | 87.1 |

The rule fixed before the runs (no replayed conviction under P, then the fewest timeouts with silent leaders) selects: **ln 10^2**. The protocol uses ln 300, set on 2026-11-22.

For reference, model S at 5% and 10% on the same blocks: ln 10^2 20, ln 300 7, ln 10^3 2, ln 10^4 0 in 6982 honest leads.

### Evaluation (blocks 6-10)

| scenario | honest leads (none arm) | replayed, ln 10^2 | replayed, ln 300 | replayed, ln 10^3 | replayed, ln 10^4 | trust2 arm: convictions / honest leads |
|---|---|---|---|---|---|---|
| P2 | 8262 | 0 | 0 | 0 | 0 | 0 / 8237 |
| P5 | 8015 | 0 | 0 | 0 | 0 | 0 / 8025 |
| P10 | 6043 | 0 | 0 | 0 | 0 | 0 / 6128 |
| P20 | 1311 | 0 | 0 | 0 | 0 | 0 / 1290 |
| S2 | 5687 | 2 | 0 | 0 | 0 | 0 / 5908 |
| S5 | 4075 | 7 | 4 | 0 | 0 | 3 / 4496 |
| S10 | 2966 | 14 | 5 | 2 | 0 | 2 / 2854 |
| S20 | 1978 | 25 | 14 | 6 | 0 | 12 / 1918 |
| B2 | 7847 | 0 | 0 | 0 | 0 | 0 / 7869 |
| B5 | 7035 | 0 | 0 | 0 | 0 | 0 / 7120 |
| B10 | 5728 | 0 | 0 | 0 | 0 | 0 / 5668 |
| B20 | 3155 | 0 | 0 | 0 | 0 | 0 / 3272 |
| Q0.5 | 8263 | 0 | 0 | 0 | 0 | 0 / 8273 |
| Q1 | 8164 | 0 | 0 | 0 | 0 | 0 / 8167 |
| Q2 | 4106 | 0 | 0 | 0 | 0 | 0 / 3203 |
| Q3 | 1094 | 0 | 0 | 0 | 0 | 0 / 1117 |

## The sequences of adverse facts (R8; `none` arm, all blocks)

| scenario | honest leads | adverse share | P(adverse after normal) | P(adverse after adverse) | lag-1 autocorrelation | runs of 1 / 2 / 3 / 4+ |
|---|---|---|---|---|---|---|
| P2 | 16520 | 0.0000 | 0.0000 | 0.0000 | +0.000 | 0 / 0 / 0 / 0 |
| P5 | 16087 | 0.0001 | 0.0001 | 0.0000 | -0.000 | 2 / 0 / 0 / 0 |
| P10 | 12190 | 0.0007 | 0.0007 | 0.0000 | -0.001 | 8 / 0 / 0 / 0 |
| P20 | 2573 | 0.0047 | 0.0053 | 0.0000 | -0.005 | 12 / 0 / 0 / 0 |
| S2 | 11885 | 0.0214 | 0.0172 | 0.2273 | +0.200 | 147 / 49 / 3 / 0 |
| S5 | 8067 | 0.0569 | 0.0461 | 0.2449 | +0.191 | 257 / 84 / 6 / 4 |
| S10 | 5956 | 0.1002 | 0.0861 | 0.2277 | +0.135 | 363 / 84 / 15 / 5 |
| S20 | 3963 | 0.1895 | 0.1762 | 0.2578 | +0.076 | 432 / 107 / 22 / 9 |
| B2 | 15740 | 0.0004 | 0.0005 | 0.0000 | -0.000 | 7 / 0 / 0 / 0 |
| B5 | 14142 | 0.0013 | 0.0013 | 0.0526 | +0.051 | 17 / 1 / 0 / 0 |
| B10 | 11382 | 0.0036 | 0.0037 | 0.0000 | -0.004 | 41 / 0 / 0 / 0 |
| B20 | 6501 | 0.0118 | 0.0126 | 0.0000 | -0.012 | 77 / 0 / 0 / 0 |
| Q0.5 | 16493 | 0.0000 | 0.0000 | 0.0000 | +0.000 | 0 / 0 / 0 / 0 |
| Q1 | 16300 | 0.0000 | 0.0000 | 0.0000 | +0.000 | 0 / 0 / 0 / 0 |
| Q2 | 7922 | 0.0006 | 0.0007 | 0.0000 | -0.001 | 5 / 0 / 0 / 0 |
| Q3 | 2182 | 0.0000 | 0.0000 | 0.0000 | +0.000 | 0 / 0 / 0 / 0 |

Convictions per threshold: expected if the facts were independent, expected under the fitted two-state chain (200 simulated sets of sequences each), and replayed.

| scenario | honest leads | ln 10^2: independent / chain / replayed | ln 300: independent / chain / replayed | ln 10^3: independent / chain / replayed | ln 10^4: independent / chain / replayed |
|---|---|---|---|---|---|
| P2 | 16520 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| P5 | 16087 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| P10 | 12190 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| P20 | 2573 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| S2 | 11885 | 0.12 / 10.65 / 3 | 0.01 / 2.88 / 0 | 0.00 / 0.74 / 0 | 0.00 / 0.14 / 0 |
| S5 | 8067 | 1.99 / 21.91 / 15 | 0.32 / 6.88 / 7 | 0.02 / 1.90 / 2 | 0.00 / 0.40 / 0 |
| S10 | 5956 | 8.66 / 27.58 / 26 | 2.23 / 9.79 / 9 | 0.56 / 3.15 / 2 | 0.03 / 0.56 / 0 |
| S20 | 3963 | 34.79 / 49.47 / 48 | 13.48 / 21.78 / 21 | 4.62 / 8.51 / 10 | 0.81 / 1.97 / 1 |
| B2 | 15740 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| B5 | 14142 | 0.00 / 0.07 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| B10 | 11382 | 0.01 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| B20 | 6501 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| Q0.5 | 16493 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| Q1 | 16300 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| Q2 | 7922 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
| Q3 | 2182 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 | 0.00 / 0.00 / 0 |
