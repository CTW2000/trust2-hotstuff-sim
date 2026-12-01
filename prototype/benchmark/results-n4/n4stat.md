# n = 4 with the baseline drawing its leaders by hash (DESIGN.md 15.63): 144 runs

Blocks 1-9: key sets with the slow order of the rotation; blocks 10-12: with the fast one.

## The normal case, network base

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) |
|---|---|---|---|---|---|---|
| 1 | 324 (9.9) | 327 (9.9) | 325 (9.9) | +0.3% | -0.6% | 0, 0, 0 |
| 2 | 326 (9.8) | 327 (9.8) | 338 (9.6) | +3.7% | +3.4% | 0, 0, 0 |
| 3 | 327 (9.8) | 328 (9.8) | 337 (9.6) | +3.1% | +2.7% | 0, 0, 0 |
| 4 | 327 (9.8) | 325 (9.9) | 328 (9.9) | +0.3% | +0.9% | 0, 0, 0 |
| 5 | 326 (9.9) | 328 (9.9) | 339 (9.7) | +4.0% | +3.4% | 0, 0, 0 |
| 6 | 326 (9.9) | 328 (9.8) | 337 (9.6) | +3.4% | +2.7% | 0, 0, 0 |
| 7 | 326 (9.8) | 327 (9.9) | 329 (9.9) | +0.9% | +0.6% | 0, 0, 0 |
| 8 | 327 (9.8) | 325 (9.8) | 332 (9.8) | +1.5% | +2.2% | 0, 0, 0 |
| 9 | 325 (9.9) | 326 (9.8) | 329 (9.9) | +1.2% | +0.9% | 0, 0, 0 |
| 10 | 282 (11.8) | 327 (9.8) | 335 (9.7) | +18.8% | +2.4% | 0, 0, 0 |
| 11 | 282 (11.9) | 328 (9.8) | 334 (9.7) | +18.4% | +1.8% | 0, 0, 0 |
| 12 | 282 (11.8) | 329 (9.8) | 336 (9.8) | +19.1% | +2.1% | 0, 0, 0 |

Trust 2.0 against baseline: median +3.2%, from +0.3% to +19.1% (12 blocks)

Trust 2.0 against baseline-drawn: median +2.1%, from -0.6% to +3.4% (12 blocks)

## The normal case, network wide

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) |
|---|---|---|---|---|---|---|
| 1 | 617 (5.1) | 622 (5.1) | 626 (5.2) | +1.5% | +0.6% | 0, 0, 0 |
| 2 | 623 (5.1) | 612 (5.2) | 631 (5.1) | +1.3% | +3.1% | 0, 0, 0 |
| 3 | 621 (5.1) | 613 (5.2) | 629 (5.2) | +1.3% | +2.6% | 0, 0, 0 |
| 4 | 611 (5.2) | 614 (5.2) | 614 (5.2) | +0.5% | +0.0% | 0, 0, 0 |
| 5 | 609 (5.2) | 616 (5.2) | 630 (5.1) | +3.4% | +2.3% | 0, 0, 0 |
| 6 | 620 (5.1) | 615 (5.2) | 628 (5.2) | +1.3% | +2.1% | 0, 0, 0 |
| 7 | 618 (5.1) | 608 (5.2) | 622 (5.2) | +0.6% | +2.3% | 0, 0, 0 |
| 8 | 609 (5.2) | 614 (5.2) | 620 (5.2) | +1.8% | +1.0% | 0, 0, 0 |
| 9 | 618 (5.1) | 606 (5.2) | 619 (5.2) | +0.2% | +2.1% | 0, 0, 0 |
| 10 | 540 (6.0) | 614 (5.2) | 621 (5.2) | +15.0% | +1.1% | 0, 0, 0 |
| 11 | 545 (6.0) | 622 (5.2) | 624 (5.2) | +14.5% | +0.3% | 0, 0, 0 |
| 12 | 545 (6.0) | 619 (5.2) | 622 (5.2) | +14.1% | +0.5% | 0, 0, 0 |

Trust 2.0 against baseline: median +1.4%, from +0.2% to +15.0% (12 blocks)

Trust 2.0 against baseline-drawn: median +1.6%, from +0.0% to +3.1% (12 blocks)

## Throughput-latency, base network, tx/s 50000

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) |
|---|---|---|---|---|---|---|
| 1 | 327 (9.7) | 326 (9.7) | 330 (9.7) | +0.9% | +1.2% | 0, 0, 0 |
| 2 | 329 (9.7) | 330 (9.7) | 339 (9.4) | +3.0% | +2.7% | 0, 0, 0 |
| 10 | 283 (11.6) | 329 (9.7) | 336 (9.5) | +18.7% | +2.1% | 0, 0, 0 |
| 11 | 283 (11.6) | 329 (9.6) | 336 (9.6) | +18.7% | +2.1% | 0, 0, 0 |

Trust 2.0 against baseline: median +10.9%, from +0.9% to +18.7% (4 blocks)

Trust 2.0 against baseline-drawn: median +2.1%, from +1.2% to +2.7% (4 blocks)

## Throughput-latency, base network, tx/s 100000

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) |
|---|---|---|---|---|---|---|
| 1 | 334 (9.5) | 334 (9.4) | 339 (9.4) | +1.5% | +1.5% | 0, 0, 0 |
| 2 | 336 (9.4) | 338 (9.4) | 349 (9.2) | +3.9% | +3.3% | 0, 0, 0 |
| 10 | 290 (11.2) | 339 (9.3) | 346 (9.2) | +19.3% | +2.1% | 0, 0, 0 |
| 11 | 290 (11.3) | 337 (9.4) | 344 (9.3) | +18.6% | +2.1% | 0, 0, 0 |

Trust 2.0 against baseline: median +11.2%, from +1.5% to +19.3% (4 blocks)

Trust 2.0 against baseline-drawn: median +2.1%, from +1.5% to +3.3% (4 blocks)

## Throughput-latency, base network, tx/s 200000

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) |
|---|---|---|---|---|---|---|
| 1 | 365 (8.7) | 366 (8.7) | 372 (8.6) | +1.9% | +1.6% | 0, 0, 0 |
| 2 | 365 (8.7) | 364 (8.8) | 383 (8.3) | +4.9% | +5.2% | 0, 0, 0 |
| 10 | 314 (10.4) | 370 (8.6) | 389 (8.3) | +23.9% | +5.1% | 0, 0, 0 |
| 11 | 315 (10.4) | 368 (8.6) | 379 (8.4) | +20.3% | +3.0% | 0, 0, 0 |

Trust 2.0 against baseline: median +12.6%, from +1.9% to +23.9% (4 blocks)

Trust 2.0 against baseline-drawn: median +4.1%, from +1.6% to +5.2% (4 blocks)

## Database workload, base network, ycsb-a

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) | blocks with unequal states (three arms) |
|---|---|---|---|---|---|---|---|
| 1 | 326 (9.8) | 325 (9.9) | 331 (9.9) | +1.5% | +1.8% | 0, 0, 0 | 0, 0, 0 |
| 2 | 329 (9.8) | 331 (9.8) | 340 (9.6) | +3.3% | +2.7% | 0, 0, 0 | 0, 0, 0 |
| 10 | 282 (11.8) | 330 (9.8) | 335 (9.7) | +18.8% | +1.5% | 0, 0, 0 | 0, 0, 0 |
| 11 | 283 (11.8) | 329 (9.8) | 334 (9.8) | +18.0% | +1.5% | 0, 0, 0 | 0, 0, 0 |

Trust 2.0 against baseline: median +10.7%, from +1.5% to +18.8% (4 blocks)

Trust 2.0 against baseline-drawn: median +1.7%, from +1.5% to +2.7% (4 blocks)

## Database workload, base network, ycsb-b

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) | blocks with unequal states (three arms) |
|---|---|---|---|---|---|---|---|
| 1 | 327 (9.9) | 326 (9.8) | 331 (9.8) | +1.2% | +1.5% | 0, 0, 0 | 0, 0, 0 |
| 2 | 328 (9.8) | 329 (9.8) | 340 (9.6) | +3.7% | +3.3% | 0, 0, 0 | 0, 0, 0 |
| 10 | 283 (11.8) | 330 (9.8) | 335 (9.7) | +18.4% | +1.5% | 0, 0, 0 | 0, 0, 0 |
| 11 | 283 (11.8) | 330 (9.8) | 335 (9.8) | +18.4% | +1.5% | 0, 0, 0 | 0, 0, 0 |

Trust 2.0 against baseline: median +11.0%, from +1.2% to +18.4% (4 blocks)

Trust 2.0 against baseline-drawn: median +1.5%, from +1.5% to +3.3% (4 blocks)

## Database workload, base network, smallbank

| block | baseline: e2e ms (rounds/s) | baseline, drawn | Trust 2.0 | Trust 2.0 against the baseline | against the baseline, drawn | timeouts (three arms) | blocks with unequal states (three arms) |
|---|---|---|---|---|---|---|---|
| 1 | 324 (9.9) | 326 (9.8) | 329 (9.9) | +1.5% | +0.9% | 0, 0, 0 | 0, 0, 0 |
| 2 | 328 (9.8) | 329 (9.8) | 339 (9.6) | +3.4% | +3.0% | 0, 0, 0 | 0, 0, 0 |
| 10 | 283 (11.9) | 329 (9.8) | 335 (9.7) | +18.4% | +1.8% | 0, 0, 0 | 0, 0, 0 |
| 11 | 283 (11.8) | 328 (9.8) | 334 (9.8) | +18.0% | +1.8% | 0, 0, 0 | 0, 0, 0 |

Trust 2.0 against baseline: median +10.7%, from +1.5% to +18.4% (4 blocks)

Trust 2.0 against baseline-drawn: median +1.8%, from +0.9% to +3.0% (4 blocks)

