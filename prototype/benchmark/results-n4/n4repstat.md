# The control with drawn leaders at n = 10 and 31 (DESIGN.md 15.66 and 15.69): 144 runs

n = 10, base: 12 key sets [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]; end-to-end latency, median [min, max] ms: baseline 321 [303, 337]; baseline-drawn 330 [322, 332]; trust2 332 [327, 337]; timeouts in all runs: baseline 0, baseline-drawn 0, trust2 0

n = 10, wide: 12 key sets [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]; end-to-end latency, median [min, max] ms: baseline 590 [573, 613]; baseline-drawn 596 [590, 612]; trust2 608 [595, 617]; timeouts in all runs: baseline 0, baseline-drawn 0, trust2 0

n = 31, base: 12 key sets [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]; end-to-end latency, median [min, max] ms: baseline 332 [323, 344]; baseline-drawn 331 [326, 333]; trust2 340 [335, 342]; timeouts in all runs: baseline 0, baseline-drawn 0, trust2 0

n = 31, wide: 12 key sets [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]; end-to-end latency, median [min, max] ms: baseline 590 [584, 599]; baseline-drawn 590 [582, 604]; trust2 599 [591, 612]; timeouts in all runs: baseline 0, baseline-drawn 0, trust2 0

| n | network | comparison | key sets | median relative difference | range | 90% interval | signed rank W (n) | p | p (Holm) | within +-15% | positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | base | Trust 2.0 against the baseline, drawn | 12 | +0.8% | -1.5% to +3.1% | [+0.3%, +1.2%] | 66 (12) | 0.032 | 0.161 | yes | 10 of 12 |
| 10 | base | Trust 2.0 against the rotating baseline | 12 | +3.4% | -2.7% to +10.2% | [+0.9%, +5.3%] | 69 (12) | 0.016 | 0.113 | yes | 9 of 12 |
| 10 | base | rotating baseline against the baseline, drawn | 12 | -2.3% | -8.2% to +1.8% | [-3.6%, -0.3%] | 12 (12) | 0.034 | 0.161 | yes | 3 of 12 |
| 10 | wide | Trust 2.0 against the baseline, drawn | 12 | +1.9% | -2.8% to +4.1% | [+1.0%, +2.5%] | 67 (12) | 0.027 | 0.161 | yes | 10 of 12 |
| 10 | wide | Trust 2.0 against the rotating baseline | 12 | +3.1% | -2.9% to +6.6% | [+1.9%, +4.1%] | 61 (11) | 0.010 | 0.083 | yes | 10 of 12 |
| 10 | wide | rotating baseline against the baseline, drawn | 12 | -1.3% | -3.5% to +2.5% | [-2.4%, +0.0%] | 10 (10) | 0.084 | 0.252 | yes | 3 of 12 |
| 31 | base | Trust 2.0 against the baseline, drawn | 12 | +2.4% | +0.9% to +3.7% | [+2.1%, +2.7%] | 78 (12) | 0.000 | 0.006 | yes | 12 of 12 |
| 31 | base | Trust 2.0 against the rotating baseline | 12 | +2.6% | -1.5% to +4.6% | [+0.9%, +3.0%] | 71 (12) | 0.009 | 0.083 | yes | 10 of 12 |
| 31 | base | rotating baseline against the baseline, drawn | 12 | +0.2% | -1.2% to +3.9% | [-0.6%, +0.6%] | 31.5 (10) | 0.711 | 1.000 | yes | 6 of 12 |
| 31 | wide | Trust 2.0 against the baseline, drawn | 12 | +2.0% | -0.5% to +4.8% | [+1.0%, +2.6%] | 76 (12) | 0.001 | 0.015 | yes | 11 of 12 |
| 31 | wide | Trust 2.0 against the rotating baseline | 12 | +1.2% | +0.0% to +4.6% | [+1.1%, +2.2%] | 66 (11) | 0.001 | 0.011 | yes | 11 of 12 |
| 31 | wide | rotating baseline against the baseline, drawn | 12 | +0.3% | -2.0% to +1.5% | [-0.7%, +1.0%] | 47 (12) | 0.554 | 1.000 | yes | 6 of 12 |
