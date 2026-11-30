# Two implementation changes, repeated (DESIGN.md 15.60): 36 runs of the four arms, blocks [1, 2, 3, 4, 5, 6, 7, 8, 9]

Median [min, max] over the runs of an arm; differences are paired by block.

## The blocks after the pilot

Blocks with all four arms: [2, 3, 4, 5, 6, 7, 8, 9].

### The arms

| arm | runs | rounds/s | timed-out rounds per 1000 | end-to-end ms | stalls | stalls next to a handover | handovers | per handover |
|---|---|---|---|---|---|---|---|---|
| baseline | 8 | 6.4 [6.2, 6.6] | 75.3 [63.1, 89.2] | 572 [549, 636] | 37 [32, 43] | 8 [6, 9] | 0 [0, 0] | - |
| baseline, both changes | 8 | 7.0 [6.8, 7.5] | 48.1 [26.0, 64.8] | 494 [436, 542] | 26 [14, 32] | 6 [3, 8] | 0 [0, 0] | - |
| Trust 2.0 | 8 | 6.2 [5.8, 6.8] | 78.2 [52.1, 103.5] | 624 [543, 719] | 36 [25, 43] | 10 [6, 14] | 47 [44, 52] | 0.23 [0.12, 0.31] |
| Trust 2.0, both changes | 8 | 6.8 [6.6, 7.1] | 54.4 [43.9, 63.9] | 535 [495, 549] | 27 [22, 31] | 8 [5, 11] | 52 [51, 54] | 0.15 [0.10, 0.20] |

### Trust 2.0 against the baseline

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| without the changes | end-to-end latency | 8 | +5.6% | [-1.7%, +15.5%] | 30 (8) | 0.109 | 0.547 | no |
| without the changes | rounds/s | 8 | -0.8% | [-7.0%, +0.8%] | 5 (6) | 0.281 | 0.875 | yes |
| without the changes | timed-out rounds per 1000 | 8 | +6.4% | [-12.0%, +20.5%] | 22 (8) | 0.641 | 0.875 | no |
| with both changes | end-to-end latency | 8 | +4.5% | [-0.2%, +13.9%] | 31 (8) | 0.078 | 0.469 | yes |
| with both changes | rounds/s | 8 | -2.2% | [-5.6%, +0.0%] | 4 (6) | 0.219 | 0.875 | yes |
| with both changes | timed-out rounds per 1000 | 8 | +13.0% | [-5.9%, +31.1%] | 27 (8) | 0.250 | 0.875 | no |

### With both changes against without

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| the baseline | end-to-end latency | 8 | -16.0% | [-20.0%, -9.1%] | 0 (8) | 0.008 | 0.047 | no |
| the baseline | rounds/s | 8 | +9.5% | [+7.0%, +12.7%] | 36 (8) | 0.008 | 0.047 | yes |
| the baseline | timed-out rounds per 1000 | 8 | -36.7% | [-44.4%, -20.8%] | 0 (8) | 0.008 | 0.047 | no |
| Trust 2.0 | end-to-end latency | 8 | -17.3% | [-20.1%, -7.4%] | 0 (7) | 0.016 | 0.047 | no |
| Trust 2.0 | rounds/s | 8 | +9.8% | [+6.8%, +13.3%] | 35 (8) | 0.016 | 0.047 | yes |
| Trust 2.0 | timed-out rounds per 1000 | 8 | -32.5% | [-37.0%, -26.6%] | 1 (8) | 0.016 | 0.047 | no |

### By block: end-to-end latency (ms), stalls, and the cost of Trust 2.0 over the baseline

| block | baseline | baseline, both | Trust 2.0 | Trust 2.0, both | cost without | cost with both | stalls: baseline | baseline, both | Trust 2.0 | Trust 2.0, both |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 636 | 498 | 624 | 495 | -1.9% | -0.6% | 43 | 28 | 36 | 24 |
| 3 | 565 | 522 | 557 | 503 | -1.4% | -3.6% | 33 | 31 | 30 | 22 |
| 4 | 566 | 467 | 652 | 544 | +15.2% | +16.5% | 37 | 22 | 41 | 31 |
| 5 | 559 | 542 | 543 | 543 | -2.9% | +0.2% | 37 | 32 | 25 | 31 |
| 6 | 549 | 491 | 577 | 547 | +5.1% | +11.4% | 32 | 23 | 30 | 25 |
| 7 | 588 | 480 | 624 | 502 | +6.1% | +4.6% | 39 | 23 | 36 | 24 |
| 8 | 591 | 505 | 719 | 527 | +21.7% | +4.4% | 39 | 28 | 43 | 29 |
| 9 | 579 | 436 | 670 | 549 | +15.7% | +25.9% | 35 | 14 | 43 | 30 |

### The cost of Trust 2.0 over the baseline, with both changes minus without

| difference | blocks | median (percentage points) | 90% interval | signed rank W (n) | p | p (Holm) |
|---|---|---|---|---|---|---|
| end-to-end latency | 8 | +1.3 | [-1.9, +4.7] | 21 (8) | 0.742 | 0.742 |

### The gap of Trust 2.0 over the baseline in milliseconds

| difference | blocks | median (ms) | 90% interval | signed rank W (n) | p | p (Holm) |
|---|---|---|---|---|---|---|
| without the changes | 8 | +32.0 | [-10.0, +88.5] | 30 (8) | 0.109 | 0.219 |
| with both changes | 8 | +22.0 | [-1.0, +66.5] | 31 (8) | 0.070 | 0.211 |
| with both minus without | 8 | +0.0 | [-12.5, +19.5] | 19.5 (8) | 0.875 | 0.875 |

### Stalls per run, Trust 2.0 minus the baseline

| difference | blocks | median (stalls) | 90% interval | signed rank W (n) | p | p (Holm) |
|---|---|---|---|---|---|---|
| without the changes | 8 | -2.5 | [-5.0, +4.0] | 16 (8) | 0.820 | 1.000 |
| with both changes | 8 | +1.0 | [-2.5, +5.5] | 22.5 (8) | 0.570 | 1.000 |

### Counts over the runs of an arm

| arm | runs | honest leaders accused | runs with an accusation | honest members convicted | ledger conflicts | runs with 31 ledgers | client misses |
|---|---|---|---|---|---|---|---|
| baseline | 8 | - | - | - | - | - | 8 |
| baseline, both changes | 8 | - | - | - | - | - | 18 |
| Trust 2.0 | 8 | 1 | 1 | 0 | 0 | 8 | 15 |
| Trust 2.0, both changes | 8 | 1 | 1 | 0 | 0 | 8 | 20 |

## All blocks, the pilot block included

Blocks with all four arms: [1, 2, 3, 4, 5, 6, 7, 8, 9].

### The arms

| arm | runs | rounds/s | timed-out rounds per 1000 | end-to-end ms | stalls | stalls next to a handover | handovers | per handover |
|---|---|---|---|---|---|---|---|---|
| baseline | 9 | 6.4 [6.2, 6.6] | 73.7 [63.1, 89.2] | 566 [549, 636] | 37 [32, 43] | 7 [5, 9] | 0 [0, 0] | - |
| baseline, both changes | 9 | 7.0 [6.8, 7.5] | 44.4 [26.0, 64.8] | 491 [436, 542] | 23 [14, 32] | 6 [3, 8] | 0 [0, 0] | - |
| Trust 2.0 | 9 | 6.2 [5.8, 6.8] | 79.9 [52.1, 103.5] | 624 [543, 719] | 36 [25, 43] | 11 [6, 14] | 47 [44, 52] | 0.23 [0.12, 0.31] |
| Trust 2.0, both changes | 9 | 6.7 [6.6, 7.1] | 56.4 [43.9, 63.9] | 538 [495, 549] | 27 [22, 31] | 6 [5, 11] | 51 [51, 54] | 0.12 [0.10, 0.20] |

### Trust 2.0 against the baseline

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| without the changes | end-to-end latency | 9 | +6.1% | [-1.4%, +15.7%] | 39 (9) | 0.055 | 0.273 | no |
| without the changes | rounds/s | 9 | -1.6% | [-9.4%, +0.0%] | 5 (7) | 0.141 | 0.438 | yes |
| without the changes | timed-out rounds per 1000 | 9 | +9.3% | [-9.9%, +25.9%] | 30 (9) | 0.426 | 0.438 | no |
| with both changes | end-to-end latency | 9 | +4.6% | [+0.2%, +15.0%] | 40 (9) | 0.039 | 0.234 | yes |
| with both changes | rounds/s | 9 | -2.9% | [-6.9%, +0.0%] | 4 (7) | 0.109 | 0.438 | yes |
| with both changes | timed-out rounds per 1000 | 9 | +14.2% | [-1.4%, +40.4%] | 36 (9) | 0.129 | 0.438 | no |

### With both changes against without

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% |
|---|---|---|---|---|---|---|---|---|
| the baseline | end-to-end latency | 9 | -15.8% | [-18.4%, -10.6%] | 0 (9) | 0.004 | 0.023 | no |
| the baseline | rounds/s | 9 | +10.6% | [+7.7%, +12.5%] | 45 (9) | 0.004 | 0.023 | yes |
| the baseline | timed-out rounds per 1000 | 9 | -38.6% | [-45.8%, -29.6%] | 0 (9) | 0.004 | 0.023 | no |
| Trust 2.0 | end-to-end latency | 9 | -18.1% | [-20.4%, -9.7%] | 0 (8) | 0.008 | 0.023 | no |
| Trust 2.0 | rounds/s | 9 | +9.8% | [+7.6%, +13.6%] | 44 (9) | 0.008 | 0.023 | yes |
| Trust 2.0 | timed-out rounds per 1000 | 9 | -34.3% | [-38.1%, -27.3%] | 1 (9) | 0.008 | 0.023 | no |

### By block: end-to-end latency (ms), stalls, and the cost of Trust 2.0 over the baseline

| block | baseline | baseline, both | Trust 2.0 | Trust 2.0, both | cost without | cost with both | stalls: baseline | baseline, both | Trust 2.0 | Trust 2.0, both |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 556 | 468 | 676 | 538 | +21.6% | +15.0% | 37 | 23 | 43 | 27 |
| 2 | 636 | 498 | 624 | 495 | -1.9% | -0.6% | 43 | 28 | 36 | 24 |
| 3 | 565 | 522 | 557 | 503 | -1.4% | -3.6% | 33 | 31 | 30 | 22 |
| 4 | 566 | 467 | 652 | 544 | +15.2% | +16.5% | 37 | 22 | 41 | 31 |
| 5 | 559 | 542 | 543 | 543 | -2.9% | +0.2% | 37 | 32 | 25 | 31 |
| 6 | 549 | 491 | 577 | 547 | +5.1% | +11.4% | 32 | 23 | 30 | 25 |
| 7 | 588 | 480 | 624 | 502 | +6.1% | +4.6% | 39 | 23 | 36 | 24 |
| 8 | 591 | 505 | 719 | 527 | +21.7% | +4.4% | 39 | 28 | 43 | 29 |
| 9 | 579 | 436 | 670 | 549 | +15.7% | +25.9% | 35 | 14 | 43 | 30 |

### The cost of Trust 2.0 over the baseline, with both changes minus without

| difference | blocks | median (percentage points) | 90% interval | signed rank W (n) | p | p (Holm) |
|---|---|---|---|---|---|---|
| end-to-end latency | 9 | +1.3 | [-2.2, +3.0] | 22 (9) | 1.000 | 1.000 |

### The gap of Trust 2.0 over the baseline in milliseconds

| difference | blocks | median (ms) | 90% interval | signed rank W (n) | p | p (Holm) |
|---|---|---|---|---|---|---|
| without the changes | 9 | +36.0 | [-8.0, +91.0] | 39 (9) | 0.055 | 0.109 |
| with both changes | 9 | +22.0 | [+1.0, +70.0] | 40 (9) | 0.035 | 0.105 |
| with both minus without | 9 | -9.0 | [-14.0, +17.0] | 19.5 (9) | 0.758 | 0.758 |

### Stalls per run, Trust 2.0 minus the baseline

| difference | blocks | median (stalls) | 90% interval | signed rank W (n) | p | p (Holm) |
|---|---|---|---|---|---|---|
| without the changes | 9 | -2.0 | [-3.0, +4.0] | 23 (9) | 0.992 | 0.992 |
| with both changes | 9 | +1.0 | [-1.0, +4.0] | 30 (9) | 0.426 | 0.852 |

### Counts over the runs of an arm

| arm | runs | honest leaders accused | runs with an accusation | honest members convicted | ledger conflicts | runs with 31 ledgers | client misses |
|---|---|---|---|---|---|---|---|
| baseline | 9 | - | - | - | - | - | 8 |
| baseline, both changes | 9 | - | - | - | - | - | 18 |
| Trust 2.0 | 9 | 2 | 2 | 0 | 0 | 9 | 15 |
| Trust 2.0, both changes | 9 | 1 | 1 | 0 | 0 | 9 | 20 |
