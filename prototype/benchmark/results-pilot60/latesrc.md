# The latency under late messages by source: the gaps batches wait in, and what delays a commit

## baseline: 1 runs, 190 s, 1243 rounds, 74839 batches

Per batch: wait before its block 261 ms, block to commit 288 ms, sum 549 ms. Rounds per second 6.55; stalled rounds per 1000: 29.0 (0.0 without a block); per run 36; rounds in which fewer than f + 1 nodes timed out, per 1000: 43.4.
Stalls alone 34, two in a row 1, three or more in a row 0 (per 1000 rounds 27.4, 0.8, 0.0).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 942.1 | 124 | 79.1 | 168 | 132.9 |
| one stall | 27.4 | 1232 | 20.4 | 615 | 125.2 |
| several stalls | 0.8 | 2320 | 0.6 | 605 | 3.4 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 97.0 | 256 | 248.6 |
| one stall in between | 2.8 | 1244 | 35.2 |
| several stalls in between | 0.2 | 2572 | 4.1 |
| no stall, block in the mid of the epoch | 97.0 | 256 | (clean rounds there: median 114 ms, mean 124 ms, 1153) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2; 40 | 0; 0 | 2; 40 | 0; 0 | 0; 0 | 0; 0 | 1; 20 | 1; 20 | 1; 20 | 1; 20 | 1; 20 | 3; 61 | 1; 20 | 3; 61 | 0; 0 | 20; 40 |

## baseline-both: 1 runs, 190 s, 1380 rounds, 74662 batches

Per batch: wait before its block 200 ms, block to commit 263 ms, sum 463 ms. Rounds per second 7.27; stalled rounds per 1000: 16.7 (0.0 without a block); per run 23; rounds in which fewer than f + 1 nodes timed out, per 1000: 23.2.
Stalls alone 21, two in a row 1, three or more in a row 0 (per 1000 rounds 15.2, 0.7, 0.0).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 965.9 | 121 | 86.7 | 137 | 118.5 |
| one stall | 15.2 | 1232 | 12.7 | 612 | 77.7 |
| several stalls | 0.7 | 2320 | 0.6 | 599 | 3.5 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 98.5 | 244 | 240.1 |
| one stall in between | 1.5 | 1446 | 21.5 |
| several stalls in between | 0.1 | 2557 | 1.5 |
| no stall, block in the mid of the epoch | 98.5 | 244 | (clean rounds there: median 114 ms, mean 121 ms, 1324) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1; 18 | 3; 54 | 0; 0 | 0; 0 | 3; 55 | 2; 36 | 1; 18 | 1; 18 | 0; 0 | 0; 0 | 0; 0 | 1; 18 | 2; 36 | 0; 0 | 1; 18 | 8; 15 |

## holder: 1 runs, 190 s, 1065 rounds, 74401 batches

Per batch: wait before its block 333 ms, block to commit 345 ms, sum 678 ms. Rounds per second 5.61; stalled rounds per 1000: 40.4 (1.9 without a block); per run 43; rounds in which fewer than f + 1 nodes timed out, per 1000: 56.3.
Stalls alone 33, two in a row 5, three or more in a row 0 (per 1000 rounds 31.0, 4.7, 0.0).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 884.5 | 133 | 69.1 | 203 | 140.2 |
| one stall | 29.1 | 1251 | 19.4 | 654 | 126.8 |
| several stalls | 3.8 | 2393 | 3.0 | 897 | 26.9 |
| across a handover, no stall | 38.5 | 267 | 6.5 | 392 | 25.5 |
| across a handover, one stall | 1.9 | 1482 | 1.4 | 734 | 10.5 |
| across a handover, several stalls | 0.9 | 2446 | 0.6 | 594 | 3.4 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 96.2 | 293 | 282.0 |
| one stall in between | 3.2 | 1434 | 46.3 |
| several stalls in between | 0.6 | 2872 | 16.4 |
| no stall, block in the mid of the epoch | 78.3 | 296 | (clean rounds there: median 128 ms, mean 132 ms, 811) |
| no stall, block in the first two of the epoch | 9.0 | 261 | (clean rounds there: median 128 ms, mean 129 ms, 72) |
| no stall, block in the last two of the epoch | 8.9 | 303 | (clean rounds there: median 128 ms, mean 133 ms, 42) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3; 68 | 1; 23 | 1; 23 | 2; 45 | 3; 68 | 2; 45 | 0; 0 | 1; 1000 | 3; 70 | 4; 93 | 2; 45 | 1; 23 | 1; 23 | 0; 0 | 1; 23 | 18; 40 |

Entering an epoch: 44 handovers. From the first node's entry to a node's own: median 62 ms; later than 0.2 s 7.6%, than 1 s 1.7%, than 3 s 0.22%. Share of the node-time spent behind: 2.02% (a mean of 0.62 nodes behind at a time).

| nodes behind when the round began | rounds | stalled | per 1000 |
|---|---|---|---|
| 0 | 898 | 33 | 36.7 |
| 1 | 76 | 4 | 52.6 |
| 2 | 12 | 1 | 83.3 |
| 3 or more | 79 | 5 | 63.3 |

## holder-cache: 1 runs, 190 s, 1127 rounds, 74346 batches

Per batch: wait before its block 284 ms, block to commit 320 ms, sum 605 ms. Rounds per second 5.93; stalled rounds per 1000: 34.6 (1.8 without a block); per run 39; rounds in which fewer than f + 1 nodes timed out, per 1000: 51.5.
Stalls alone 35, two in a row 2, three or more in a row 0 (per 1000 rounds 31.1, 1.8, 0.0).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 891.7 | 129 | 70.1 | 150 | 104.9 |
| one stall | 29.3 | 1252 | 20.6 | 642 | 132.3 |
| several stalls | 1.8 | 2134 | 1.7 | 925 | 15.6 |
| across a handover, no stall | 40.8 | 253 | 6.2 | 187 | 11.6 |
| across a handover, several stalls | 0.9 | 2708 | 1.4 | 1397 | 20.1 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 96.0 | 266 | 255.6 |
| one stall in between | 3.7 | 1527 | 56.0 |
| several stalls in between | 0.3 | 2545 | 8.5 |
| no stall, block in the mid of the epoch | 79.0 | 267 | (clean rounds there: median 127 ms, mean 128 ms, 863) |
| no stall, block in the first two of the epoch | 8.8 | 266 | (clean rounds there: median 127 ms, mean 126 ms, 82) |
| no stall, block in the last two of the epoch | 8.3 | 256 | (clean rounds there: median 124 ms, mean 136 ms, 44) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1; 21 | 1; 21 | 0; 0 | 5; 106 | 0; 0 | 3; 64 | 0; 0 | 1; 1000 | 1; 22 | 3; 65 | 3; 64 | 1; 21 | 1; 21 | 0; 0 | 1; 21 | 18; 38 |

Entering an epoch: 47 handovers. From the first node's entry to a node's own: median 61 ms; later than 0.2 s 9.1%, than 1 s 1.1%, than 3 s 0.14%. Share of the node-time spent behind: 2.29% (a mean of 0.71 nodes behind at a time).

| nodes behind when the round began | rounds | stalled | per 1000 |
|---|---|---|---|
| 0 | 902 | 30 | 33.3 |
| 1 | 110 | 3 | 27.3 |
| 2 | 21 | 1 | 47.6 |
| 3 or more | 94 | 5 | 53.2 |

## holder-retry: 1 runs, 190 s, 1237 rounds, 74891 batches

Per batch: wait before its block 221 ms, block to commit 292 ms, sum 513 ms. Rounds per second 6.51; stalled rounds per 1000: 17.8 (1.6 without a block); per run 22; rounds in which fewer than f + 1 nodes timed out, per 1000: 30.7.
Stalls alone 22, two in a row 0, three or more in a row 0 (per 1000 rounds 17.8, 0.0, 0.0).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 923.2 | 130 | 79.3 | 145 | 115.3 |
| one stall | 14.6 | 1273 | 11.1 | 642 | 71.4 |
| across a handover, no stall | 38.8 | 262 | 6.6 | 180 | 12.0 |
| across a handover, one stall | 3.2 | 1522 | 2.9 | 764 | 22.3 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 98.7 | 275 | 271.0 |
| one stall in between | 1.3 | 1647 | 21.5 |
| no stall, block in the mid of the epoch | 77.0 | 270 | (clean rounds there: median 127 ms, mean 129 ms, 986) |
| no stall, block in the first two of the epoch | 11.2 | 279 | (clean rounds there: median 128 ms, mean 132 ms, 93) |
| no stall, block in the last two of the epoch | 10.5 | 301 | (clean rounds there: median 128 ms, mean 134 ms, 50) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0; 0 | 1; 19 | 0; 0 | 1; 19 | 5; 96 | 1; 19 | 0; 0 | 2; 1000 | 2; 40 | 0; 0 | 1; 19 | 1; 19 | 2; 38 | 0; 0 | 1; 20 | 5; 10 |

Entering an epoch: 52 handovers. From the first node's entry to a node's own: median 62 ms; later than 0.2 s 8.4%, than 1 s 1.0%, than 3 s 0.00%. Share of the node-time spent behind: 2.19% (a mean of 0.68 nodes behind at a time).

| nodes behind when the round began | rounds | stalled | per 1000 |
|---|---|---|---|
| 0 | 1069 | 18 | 16.8 |
| 1 | 55 | 2 | 36.4 |
| 2 | 26 | 0 | 0.0 |
| 3 or more | 87 | 2 | 23.0 |

## holder-both: 1 runs, 190 s, 1212 rounds, 74262 batches

Per batch: wait before its block 244 ms, block to commit 296 ms, sum 540 ms. Rounds per second 6.38; stalled rounds per 1000: 22.3 (0.8 without a block); per run 27; rounds in which fewer than f + 1 nodes timed out, per 1000: 37.1.
Stalls alone 27, two in a row 0, three or more in a row 0 (per 1000 rounds 22.3, 0.0, 0.0).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 913.4 | 128 | 76.4 | 152 | 116.1 |
| one stall | 20.6 | 1278 | 15.9 | 673 | 106.9 |
| across a handover, no stall | 40.4 | 271 | 7.1 | 245 | 17.4 |
| across a handover, one stall | 0.8 | 1532 | 0.6 | 610 | 3.7 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 96.6 | 257 | 248.6 |
| one stall in between | 3.3 | 1338 | 43.7 |
| several stalls in between | 0.1 | 2810 | 3.7 |
| no stall, block in the mid of the epoch | 77.3 | 257 | (clean rounds there: median 126 ms, mean 127 ms, 951) |
| no stall, block in the first two of the epoch | 10.8 | 258 | (clean rounds there: median 127 ms, mean 128 ms, 95) |
| no stall, block in the last two of the epoch | 8.4 | 259 | (clean rounds there: median 128 ms, mean 128 ms, 47) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0; 0 | 1; 20 | 3; 59 | 0; 0 | 0; 0 | 3; 59 | 0; 0 | 1; 1000 | 1; 20 | 1; 20 | 0; 0 | 2; 39 | 0; 0 | 1; 20 | 1; 20 | 13; 26 |

Entering an epoch: 51 handovers. From the first node's entry to a node's own: median 61 ms; later than 0.2 s 6.5%, than 1 s 0.4%, than 3 s 0.00%. Share of the node-time spent behind: 1.96% (a mean of 0.61 nodes behind at a time).

| nodes behind when the round began | rounds | stalled | per 1000 |
|---|---|---|---|
| 0 | 1051 | 23 | 21.9 |
| 1 | 50 | 2 | 40.0 |
| 2 | 18 | 1 | 55.6 |
| 3 or more | 93 | 1 | 10.8 |

## Summary: contributions to the latency of a batch, ms

| arm | wait: no stall | one stall | several stalls | handover, no stall | handover, one stall | handover, several | commit: no stall | one stall | several | sum |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 132.9 | 125.2 | 3.4 | 0.0 | 0.0 | 0.0 | 248.6 | 35.2 | 4.1 | 549 |
| baseline-both | 118.5 | 77.7 | 3.5 | 0.0 | 0.0 | 0.0 | 240.1 | 21.5 | 1.5 | 463 |
| holder | 140.2 | 126.8 | 26.9 | 25.5 | 10.5 | 3.4 | 282.0 | 46.3 | 16.4 | 678 |
| holder-cache | 104.9 | 132.3 | 15.6 | 11.6 | 0.0 | 20.1 | 255.6 | 56.0 | 8.5 | 605 |
| holder-retry | 115.3 | 71.4 | 0.0 | 12.0 | 22.3 | 0.0 | 271.0 | 21.5 | 0.0 | 513 |
| holder-both | 116.1 | 106.9 | 0.0 | 17.4 | 3.7 | 0.0 | 248.6 | 43.7 | 3.7 | 540 |
