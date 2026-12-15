# DESIGN.md 15.81: ask-once against the request before it (10% late messages, epochs of 25 rounds; 30 runs)

| arm | runs | rounds/s | timed-out rounds per 1000 | end-to-end ms | stalls | stalls next to a handover | lag max ms |
|---|---|---|---|---|---|---|---|
| ask | 10 | 6.3 [5.8, 6.8] | 76.4 [57.7, 100.9] | 590 [505, 736] | 38 [30, 47] | 10 [5, 18] | 4790 [3082, 5536] |
| noask | 10 | 6.3 [6.0, 6.8] | 79.1 [61.3, 95.7] | 602 [514, 655] | 38 [29, 44] | 8 [4, 14] | 4822 [1479, 5041] |
| baseline | 10 | 6.5 [6.3, 7.1] | 64.9 [40.3, 81.4] | 548 [484, 642] | 34 [22, 42] | 6 [3, 12] | 0 [0, 0] |

| comparison | metric | blocks | median relative difference | 90% interval | signed rank W (n) | p | p (Holm) |
|---|---|---|---|---|---|---|---|
| ask against noask | end-to-end latency | 10 | -1.1% | [-3.5%, +7.0%] | 25 (10) | 0.846 | 1.000 |
| ask against noask | rounds/s | 10 | -2.3% | [-4.7%, +1.6%] | 18 (9) | 0.652 | 1.000 |
| ask against noask | timed-out rounds per 1000 | 10 | +5.5% | [-7.9%, +18.2%] | 34 (10) | 0.557 | 1.000 |
| ask against baseline | end-to-end latency | 10 | +10.2% | [-1.0%, +19.0%] | 46 (10) | 0.064 | 0.451 |
| ask against baseline | rounds/s | 10 | -3.8% | [-8.5%, -1.6%] | 8 (10) | 0.049 | 0.439 |
| ask against baseline | timed-out rounds per 1000 | 10 | +8.6% | [+2.9%, +55.4%] | 45 (10) | 0.084 | 0.504 |
| noask against baseline | end-to-end latency | 10 | +12.2% | [+4.7%, +19.7%] | 47 (10) | 0.049 | 0.439 |
| noask against baseline | rounds/s | 10 | -3.9% | [-6.2%, +0.0%] | 9 (9) | 0.129 | 0.516 |
| noask against baseline | timed-out rounds per 1000 | 10 | +15.0% | [+1.1%, +47.1%] | 45 (10) | 0.084 | 0.504 |
