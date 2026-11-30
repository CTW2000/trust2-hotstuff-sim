# The latency under late messages by source: the gaps batches wait in, and what delays a commit

## baseline: 12 runs, 1377 s, 8951 rounds, 540614 batches

Per batch: wait before its block 256 ms, block to commit 298 ms, sum 554 ms. Rounds per second 6.50; stalled rounds per 1000: 27.5 (0.0 without a block); per run 37, 22, 11, 17, 15, 17, 17, 17, 28, 19, 16, 30; rounds in which fewer than f + 1 nodes timed out, per 1000: 40.3.
Stalls alone 226, two in a row 10, three or more in a row 0 (per 1000 rounds 25.2, 1.1, 0.0).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 942.2 | 127 | 79.8 | 157 | 125.5 |
| one stall | 25.1 | 1250 | 19.0 | 628 | 119.1 |
| several stalls | 1.1 | 2329 | 1.2 | 976 | 11.8 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 97.1 | 259 | 251.5 |
| one stall in between | 2.7 | 1491 | 39.7 |
| several stalls in between | 0.2 | 2859 | 6.3 |
| no stall, block in the mid of the epoch | 97.1 | 259 | (clean rounds there: median 126 ms, mean 126 ms, 8337) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12; 33 | 8; 22 | 6; 17 | 2; 6 | 6; 17 | 11; 31 | 8; 22 | 9; 25 | 10; 28 | 5; 14 | 16; 45 | 13; 37 | 11; 31 | 13; 37 | 5; 14 | 111; 31 |

## e0: 12 runs, 1377 s, 8813 rounds, 539731 batches

Per batch: wait before its block 248 ms, block to commit 323 ms, sum 571 ms. Rounds per second 6.40; stalled rounds per 1000: 25.8 (0.0 without a block); per run 22, 13, 18, 17, 14, 18, 18, 19, 18, 22, 18, 30; rounds in which fewer than f + 1 nodes timed out, per 1000: 37.7.
Stalls alone 219, two in a row 4, three or more in a row 0 (per 1000 rounds 24.8, 0.5, 0.0).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 945.3 | 130 | 81.1 | 156 | 126.5 |
| one stall | 24.5 | 1270 | 18.5 | 640 | 118.1 |
| several stalls | 0.5 | 2355 | 0.4 | 849 | 3.4 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 97.1 | 282 | 274.0 |
| one stall in between | 2.8 | 1599 | 45.4 |
| several stalls in between | 0.1 | 3044 | 3.4 |
| no stall, block in the mid of the epoch | 97.1 | 282 | (clean rounds there: median 127 ms, mean 130 ms, 8248) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13; 37 | 10; 28 | 4; 11 | 10; 28 | 5; 14 | 10; 28 | 14; 40 | 5; 14 | 6; 17 | 12; 34 | 14; 40 | 5; 14 | 11; 31 | 6; 17 | 10; 28 | 92; 26 |

## e25: 9 runs, 1708 s, 9904 rounds, 671988 batches

Per batch: wait before its block 344 ms, block to commit 339 ms, sum 683 ms. Rounds per second 5.80; stalled rounds per 1000: 35.9 (3.8 without a block); per run 40, 40, 39, 36, 38, 46, 38, 42, 37; rounds in which fewer than f + 1 nodes timed out, per 1000: 52.0.
Stalls alone 295, two in a row 26, three or more in a row 3 (per 1000 rounds 29.8, 2.6, 0.3).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 893.2 | 130 | 70.3 | 192 | 135.0 |
| one stall | 27.2 | 1259 | 18.3 | 640 | 117.5 |
| several stalls | 1.8 | 2402 | 1.9 | 1115 | 21.2 |
| across a handover, no stall | 39.3 | 269 | 6.2 | 221 | 13.7 |
| across a handover, one stall | 0.9 | 1418 | 0.6 | 663 | 4.2 |
| across a handover, several stalls | 1.3 | 3966 | 2.6 | 2039 | 52.6 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 96.4 | 290 | 279.9 |
| one stall in between | 3.3 | 1486 | 49.4 |
| several stalls in between | 0.3 | 2995 | 9.7 |
| no stall, block in the mid of the epoch | 77.6 | 291 | (clean rounds there: median 127 ms, mean 130 ms, 7598) |
| no stall, block in the first two of the epoch | 10.0 | 274 | (clean rounds there: median 128 ms, mean 131 ms, 721) |
| no stall, block in the last two of the epoch | 8.8 | 307 | (clean rounds there: median 126 ms, mean 128 ms, 380) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12; 29 | 12; 29 | 13; 31 | 11; 27 | 17; 41 | 29; 70 | 0; 0 | 13; 1000 | 19; 47 | 20; 49 | 19; 47 | 20; 49 | 16; 39 | 11; 27 | 15; 37 | 129; 31 |

Entering an epoch: 413 handovers. From the first node's entry to a node's own: median 62 ms; later than 0.2 s 10.4%, than 1 s 3.6%, than 3 s 0.19%. Share of the node-time spent behind: 2.71% (a mean of 0.84 nodes behind at a time).

| nodes behind when the round began | rounds | stalled | per 1000 |
|---|---|---|---|
| 0 | 8222 | 272 | 33.1 |
| 1 | 778 | 41 | 52.7 |
| 2 | 172 | 3 | 17.4 |
| 3 or more | 732 | 40 | 54.6 |

## holder: 9 runs, 1706 s, 10132 rounds, 670093 batches

Per batch: wait before its block 283 ms, block to commit 334 ms, sum 617 ms. Rounds per second 5.94; stalled rounds per 1000: 31.8 (1.6 without a block); per run 41, 34, 36, 33, 33, 33, 37, 36, 39; rounds in which fewer than f + 1 nodes timed out, per 1000: 45.7.
Stalls alone 289, two in a row 15, three or more in a row 1 (per 1000 rounds 28.5, 1.5, 0.1).

| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |
|---|---|---|---|---|---|
| no stall | 898.1 | 131 | 72.1 | 171 | 123.3 |
| one stall | 26.5 | 1259 | 18.4 | 647 | 118.7 |
| several stalls | 1.4 | 2381 | 1.3 | 941 | 12.1 |
| across a handover, no stall | 39.5 | 265 | 6.4 | 211 | 13.5 |
| across a handover, one stall | 2.0 | 1542 | 1.7 | 787 | 13.3 |
| across a handover, several stalls | 0.1 | 2807 | 0.2 | 1446 | 2.4 |

| from the block to the commit | batches % | mean ms | contribution ms |
|---|---|---|---|
| no stall in between | 96.4 | 285 | 274.6 |
| one stall in between | 3.3 | 1487 | 49.5 |
| several stalls in between | 0.3 | 3008 | 9.6 |
| no stall, block in the mid of the epoch | 78.1 | 285 | (clean rounds there: median 127 ms, mean 130 ms, 7851) |
| no stall, block in the first two of the epoch | 9.8 | 274 | (clean rounds there: median 128 ms, mean 134 ms, 735) |
| no stall, block in the last two of the epoch | 8.5 | 301 | (clean rounds there: median 128 ms, mean 130 ms, 393) |

Stalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):

| -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | elsewhere |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7; 17 | 14; 33 | 13; 31 | 12; 29 | 13; 31 | 25; 59 | 0; 0 | 11; 1000 | 16; 39 | 16; 39 | 11; 26 | 15; 36 | 12; 29 | 15; 36 | 18; 43 | 124; 29 |

Entering an epoch: 421 handovers. From the first node's entry to a node's own: median 62 ms; later than 0.2 s 8.0%, than 1 s 1.0%, than 3 s 0.09%. Share of the node-time spent behind: 2.06% (a mean of 0.64 nodes behind at a time).

| nodes behind when the round began | rounds | stalled | per 1000 |
|---|---|---|---|
| 0 | 8621 | 251 | 29.1 |
| 1 | 601 | 34 | 56.6 |
| 2 | 147 | 8 | 54.4 |
| 3 or more | 763 | 29 | 38.0 |

## Summary: contributions to the latency of a batch, ms

| arm | wait: no stall | one stall | several stalls | handover, no stall | handover, one stall | handover, several | commit: no stall | one stall | several | sum |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 125.5 | 119.1 | 11.8 | 0.0 | 0.0 | 0.0 | 251.5 | 39.7 | 6.3 | 554 |
| e0 | 126.5 | 118.1 | 3.4 | 0.0 | 0.0 | 0.0 | 274.0 | 45.4 | 3.4 | 571 |
| e25 | 135.0 | 117.5 | 21.2 | 13.7 | 4.2 | 52.6 | 279.9 | 49.4 | 9.7 | 683 |
| holder | 123.3 | 118.7 | 12.1 | 13.5 | 13.3 | 2.4 | 274.6 | 49.5 | 9.6 | 617 |
