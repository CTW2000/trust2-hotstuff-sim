# The latency under late messages by source: the gaps batches wait in, and what delays a commit

## baseline: 8 runs, 1515 s, 9621 rounds, 596964 batches

Per batch: wait before its block 270 ms, block to commit 303 ms, sum 573 ms. Rounds per second 6.35; stalled rounds per 1000: 30.4 (0.0 without a block); per run 42, 32, 37, 37, 31, 39, 39, 35; rounds in which fewer than f + 1 nodes timed out, per 1000: 44.1.
Stalls alone 271, two in a row 9, three or more in a row 1 (per 1000 rounds 28.2, 0.9, 0.1).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 938.3 | 127 | 78.2 | 164 | 128.5 |
| one stall | 28.1 | 1259 | 20.7 | 635 | 131.6 |
| several stalls | 1.0 | 2414 | 1.0 | 948 | 9.9 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 96.8 | 261 | 253.2 |
| one stall in between | 3.0 | 1511 | 44.7 |
| several stalls in between | 0.2 | 2752 | 5.2 |
| no stall, block in the mid of the epoch | 96.8 | 261 | (clean rounds there: median 126 ms, mean 127 ms, 8903) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8; 21 | 11; 28 | 11; 28 | 9; 23 | 14; 36 | 13; 34 | 12; 31 | 8; 21 | 7; 18 | 9; 23 | 10; 26 | 12; 31 | 11; 29 | 15; 39 | 12; 31 | 130; 34 |

## baseline-both: 8 runs, 1518 s, 10590 rounds, 597395 batches

Per batch: wait before its block 209 ms, block to commit 277 ms, sum 486 ms. Rounds per second 6.98; stalled rounds per 1000: 18.9 (0.0 without a block); per run 28, 31, 21, 32, 23, 23, 28, 14; rounds in which fewer than f + 1 nodes timed out, per 1000: 29.7.
Stalls alone 196, two in a row 2, three or more in a row 0 (per 1000 rounds 18.5, 0.2, 0.0).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 960.6 | 125 | 85.0 | 135 | 114.8 |
| one stall | 18.4 | 1243 | 14.8 | 625 | 92.5 |
| several stalls | 0.2 | 2245 | 0.2 | 955 | 2.0 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 97.9 | 251 | 245.9 |
| one stall in between | 2.0 | 1402 | 27.9 |
| several stalls in between | 0.1 | 2757 | 3.3 |
| no stall, block in the mid of the epoch | 97.9 | 251 | (clean rounds there: median 126 ms, mean 124 ms, 10070) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5; 12 | 13; 31 | 7; 16 | 5; 12 | 9; 21 | 6; 14 | 9; 21 | 6; 14 | 8; 19 | 8; 19 | 8; 19 | 6; 14 | 5; 12 | 14; 33 | 4; 9 | 87; 21 |

## holder: 8 runs, 1518 s, 9026 rounds, 597602 batches

Per batch: wait before its block 286 ms, block to commit 329 ms, sum 615 ms. Rounds per second 5.95; stalled rounds per 1000: 31.1 (0.9 without a block); per run 35, 30, 40, 25, 30, 35, 43, 43; rounds in which fewer than f + 1 nodes timed out, per 1000: 49.3.
Stalls alone 266, two in a row 6, three or more in a row 1 (per 1000 rounds 29.5, 0.7, 0.1).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 898.5 | 131 | 72.2 | 177 | 128.0 |
| one stall | 27.1 | 1267 | 18.9 | 647 | 122.4 |
| several stalls | 0.6 | 2586 | 0.6 | 1023 | 5.9 |
| across a handover, no stall | 39.0 | 268 | 6.3 | 208 | 13.1 |
| across a handover, one stall | 2.2 | 1493 | 1.8 | 776 | 14.1 |
| across a handover, several stalls | 0.2 | 2604 | 0.2 | 965 | 2.1 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 96.8 | 285 | 275.3 |
| one stall in between | 3.0 | 1576 | 47.8 |
| several stalls in between | 0.2 | 3115 | 5.9 |
| no stall, block in the mid of the epoch | 77.9 | 284 | (clean rounds there: median 127 ms, mean 130 ms, 6984) |
| no stall, block in the first two of the epoch | 10.0 | 268 | (clean rounds there: median 127 ms, mean 130 ms, 651) |
| no stall, block in the last two of the epoch | 8.8 | 304 | (clean rounds there: median 127 ms, mean 131 ms, 340) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9; 24 | 8; 21 | 10; 27 | 15; 40 | 11; 29 | 26; 69 | 0; 0 | 8; 1000 | 16; 44 | 15; 41 | 16; 43 | 8; 21 | 11; 29 | 15; 40 | 9; 24 | 104; 27 |

Entering an epoch: 375 handovers. From the first node's entry to a node's own: median 62 ms; later than 0.2 s 8.2%, than 1 s 1.2%, than 3 s 0.12%. Share of the node-time spent behind: 2.10% (a mean of 0.65 nodes behind at a time).

| nodes behind when the round began | rounds | stalled | per 1000 |
|---|---|---|---|
| 0 | 7646 | 215 | 28.1 |
| 1 | 523 | 22 | 42.1 |
| 2 | 181 | 10 | 55.2 |
| 3 or more | 676 | 34 | 50.3 |

## holder-both: 8 runs, 1515 s, 9845 rounds, 596595 batches

Per batch: wait before its block 234 ms, block to commit 285 ms, sum 518 ms. Rounds per second 6.50; stalled rounds per 1000: 21.5 (0.9 without a block); per run 24, 22, 31, 31, 25, 22, 27, 30; rounds in which fewer than f + 1 nodes timed out, per 1000: 35.9.
Stalls alone 201, two in a row 4, three or more in a row 1 (per 1000 rounds 20.4, 0.4, 0.1).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 917.8 | 127 | 77.2 | 147 | 113.4 |
| one stall | 18.6 | 1232 | 13.9 | 628 | 87.5 |
| several stalls | 0.5 | 2508 | 0.5 | 1088 | 5.6 |
| across a handover, no stall | 40.0 | 261 | 6.9 | 215 | 14.9 |
| across a handover, one stall | 1.2 | 1447 | 1.0 | 716 | 7.5 |
| across a handover, several stalls | 0.2 | 2646 | 0.4 | 1373 | 4.8 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 97.3 | 257 | 249.9 |
| one stall in between | 2.6 | 1213 | 31.7 |
| several stalls in between | 0.1 | 2147 | 3.0 |
| no stall, block in the mid of the epoch | 78.6 | 257 | (clean rounds there: median 126 ms, mean 126 ms, 7790) |
| no stall, block in the first two of the epoch | 10.5 | 256 | (clean rounds there: median 127 ms, mean 128 ms, 731) |
| no stall, block in the last two of the epoch | 8.1 | 258 | (clean rounds there: median 127 ms, mean 125 ms, 394) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7; 17 | 8; 20 | 4; 10 | 7; 17 | 9; 22 | 13; 32 | 0; 0 | 7; 1000 | 16; 40 | 10; 25 | 15; 37 | 10; 25 | 4; 10 | 5; 12 | 11; 27 | 86; 21 |

Entering an epoch: 409 handovers. From the first node's entry to a node's own: median 62 ms; later than 0.2 s 7.6%, than 1 s 0.9%, than 3 s 0.07%. Share of the node-time spent behind: 2.17% (a mean of 0.67 nodes behind at a time).

| nodes behind when the round began | rounds | stalled | per 1000 |
|---|---|---|---|
| 0 | 8443 | 165 | 19.5 |
| 1 | 498 | 16 | 32.1 |
| 2 | 154 | 4 | 26.0 |
| 3 or more | 750 | 27 | 36.0 |

## Summary: contributions to the latency of a batch, ms

| arm | wait: no stall | one stall | several stalls | handover, no stall | handover, one stall | handover, several | commit: no stall | one stall | several | sum |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 128.5 | 131.6 | 9.9 | 0.0 | 0.0 | 0.0 | 253.2 | 44.7 | 5.2 | 573 |
| baseline-both | 114.8 | 92.5 | 2.0 | 0.0 | 0.0 | 0.0 | 245.9 | 27.9 | 3.3 | 486 |
| holder | 128.0 | 122.4 | 5.9 | 13.1 | 14.1 | 2.1 | 275.3 | 47.8 | 5.9 | 615 |
| holder-both | 113.4 | 87.5 | 5.6 | 14.9 | 7.5 | 4.8 | 249.9 | 31.7 | 3.0 | 518 |
