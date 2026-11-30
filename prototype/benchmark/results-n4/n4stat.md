# The normal case with the baseline drawing its leaders by hash (DESIGN.md 15.63): 18 runs

## n = 4, base network

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) |
|---|---|---|---|---|---|---|
| 1 | 324 (9.9) | 327 (9.9) | 325 (9.9) | +0.3% | -0.6% | 0, 0, 0 |
| 2 | 326 (9.8) | 327 (9.8) | 338 (9.6) | +3.7% | +3.4% | 0, 0, 0 |
| 3 | 327 (9.8) | 328 (9.8) | 337 (9.6) | +3.1% | +2.7% | 0, 0, 0 |

Trust 2.0 against baseline: median +3.1%, from +0.3% to +3.7% (3 blocks)

Trust 2.0 against baseline-drawn: median +2.7%, from -0.6% to +3.4% (3 blocks)

## n = 4, wide network

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) |
|---|---|---|---|---|---|---|
| 1 | 617 (5.1) | 622 (5.1) | 626 (5.2) | +1.5% | +0.6% | 0, 0, 0 |
| 2 | 623 (5.1) | 612 (5.2) | 631 (5.1) | +1.3% | +3.1% | 0, 0, 0 |
| 3 | 621 (5.1) | 613 (5.2) | 629 (5.2) | +1.3% | +2.6% | 0, 0, 0 |

Trust 2.0 against baseline: median +1.3%, from +1.3% to +1.5% (3 blocks)

Trust 2.0 against baseline-drawn: median +2.6%, from +0.6% to +3.1% (3 blocks)

