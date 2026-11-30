# The pilot of two implementation changes (DESIGN.md 15.60): 38 runs

| block | arm | rounds/s | timed-out rounds per 1000 | stalls | end-to-end ms | consensus ms | tx/s end to end | client misses | honest leaders accused | honest members convicted | ledgers (nodes, conflicts) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | baseline | 6.6 | 72.8 | 37 | 556 | 335 | 9993 | 0 | - | - | - |
| 1 | baseline, remembered checks and retry after 1 s | 7.3 | 39.4 | 23 | 468 | 290 | 9972 | 0 | - | - | - |
| 1 | Trust 2.0 | 5.9 | 91.6 | 43 | 676 | 418 | 9944 | 0 | 1 | 0 | 31, 0 |
| 1 | Trust 2.0, retry after 1 s | 6.9 | 45.9 | 22 | 513 | 319 | 9989 | 0 | 0 | 0 | 31, 0 |
| 1 | Trust 2.0, remembered checks | 6.3 | 81.5 | 39 | 617 | 364 | 9920 | 4 | 0 | 0 | 31, 0 |
| 1 | Trust 2.0, remembered checks and retry after 1 s | 6.7 | 56.4 | 27 | 538 | 332 | 9947 | 0 | 0 | 0 | 31, 0 |
| 2 | baseline | 6.3 | 89.2 | 43 | 636 | 392 | 9984 | 0 | - | - | - |
| 2 | baseline, remembered checks and retry after 1 s | 7.0 | 54.7 | 28 | 498 | 304 | 9986 | 4 | - | - | - |
| 2 | Trust 2.0 | 6.2 | 76.5 | 36 | 624 | 388 | 9989 | 0 | 0 | 0 | 31, 0 |
| 2 | Trust 2.0, remembered checks and retry after 1 s | 7.0 | 49.0 | 24 | 495 | 300 | 9986 | 0 | 0 | 0 | 31, 0 |
| 3 | baseline | 6.6 | 65.7 | 33 | 565 | 349 | 9979 | 4 | - | - | - |
| 3 | baseline, remembered checks and retry after 1 s | 6.8 | 60.7 | 31 | 522 | 312 | 9992 | 0 | - | - | - |
| 3 | Trust 2.0 | 6.6 | 59.2 | 30 | 557 | 343 | 9989 | 0 | 0 | 0 | 31, 0 |
| 3 | Trust 2.0, remembered checks and retry after 1 s | 7.1 | 43.9 | 22 | 503 | 313 | 9982 | 0 | 0 | 0 | 31, 0 |
| 4 | baseline | 6.4 | 76.8 | 37 | 566 | 337 | 9977 | 4 | - | - | - |
| 4 | baseline, remembered checks and retry after 1 s | 7.2 | 41.4 | 22 | 467 | 293 | 10025 | 0 | - | - | - |
| 4 | Trust 2.0 | 6.1 | 83.9 | 41 | 652 | 399 | 9971 | 0 | 0 | 0 | 31, 0 |
| 4 | Trust 2.0, remembered checks and retry after 1 s | 6.7 | 58.1 | 31 | 544 | 325 | 9974 | 0 | 1 | 0 | 31, 0 |
| 5 | baseline | 6.4 | 73.7 | 37 | 559 | 333 | 9987 | 0 | - | - | - |
| 5 | baseline, remembered checks and retry after 1 s | 6.8 | 64.8 | 32 | 542 | 332 | 9977 | 10 | - | - | - |
| 5 | Trust 2.0 | 6.8 | 52.1 | 25 | 543 | 339 | 9986 | 4 | 0 | 0 | 31, 0 |
| 5 | Trust 2.0, remembered checks and retry after 1 s | 6.7 | 63.9 | 31 | 543 | 327 | 9975 | 6 | 0 | 0 | 31, 0 |
| 6 | baseline | 6.5 | 63.1 | 32 | 549 | 343 | 9990 | 0 | - | - | - |
| 6 | baseline, remembered checks and retry after 1 s | 7.0 | 44.4 | 23 | 491 | 306 | 9991 | 0 | - | - | - |
| 6 | Trust 2.0 | 6.6 | 69.8 | 30 | 577 | 357 | 9983 | 6 | 1 | 0 | 31, 0 |
| 6 | Trust 2.0, remembered checks and retry after 1 s | 7.0 | 50.7 | 25 | 547 | 339 | 9989 | 8 | 0 | 0 | 31, 0 |
| 7 | baseline | 6.2 | 77.2 | 39 | 588 | 352 | 9981 | 0 | - | - | - |
| 7 | baseline, remembered checks and retry after 1 s | 7.0 | 44.2 | 23 | 480 | 295 | 10020 | 1 | - | - | - |
| 7 | Trust 2.0 | 6.2 | 79.9 | 36 | 624 | 394 | 9971 | 5 | 0 | 0 | 31, 0 |
| 7 | Trust 2.0, remembered checks and retry after 1 s | 6.8 | 49.5 | 24 | 502 | 308 | 9988 | 0 | 0 | 0 | 31, 0 |
| 8 | baseline | 6.4 | 79.5 | 39 | 591 | 358 | 10010 | 0 | - | - | - |
| 8 | baseline, remembered checks and retry after 1 s | 6.9 | 51.8 | 28 | 505 | 308 | 9983 | 0 | - | - | - |
| 8 | Trust 2.0 | 5.8 | 103.5 | 43 | 719 | 454 | 9959 | 0 | 0 | 0 | 31, 0 |
| 8 | Trust 2.0, remembered checks and retry after 1 s | 6.6 | 63.0 | 29 | 527 | 321 | 9930 | 2 | 0 | 0 | 31, 0 |
| 9 | baseline | 6.4 | 67.8 | 35 | 579 | 356 | 10021 | 0 | - | - | - |
| 9 | baseline, remembered checks and retry after 1 s | 7.5 | 26.0 | 14 | 436 | 279 | 9992 | 3 | - | - | - |
| 9 | Trust 2.0 | 5.8 | 95.7 | 43 | 670 | 405 | 9986 | 0 | 0 | 0 | 31, 0 |
| 9 | Trust 2.0, remembered checks and retry after 1 s | 6.7 | 62.9 | 30 | 549 | 329 | 9991 | 4 | 0 | 0 | 31, 0 |
