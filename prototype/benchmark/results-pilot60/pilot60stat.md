# The pilot of two implementation changes (DESIGN.md 15.60): 6 runs

| block | arm | rounds/s | timed-out rounds per 1000 | stalls | end-to-end ms | consensus ms | tx/s end to end | client misses | honest leaders accused | honest members convicted | ledgers (nodes, conflicts) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | baseline | 6.6 | 72.8 | 37 | 556 | 335 | 9993 | 0 | - | - | - |
| 1 | baseline, remembered checks and retry after 1 s | 7.3 | 39.4 | 23 | 468 | 290 | 9972 | 0 | - | - | - |
| 1 | Trust 2.0 | 5.9 | 91.6 | 43 | 676 | 418 | 9944 | 0 | 1 | 0 | 31, 0 |
| 1 | Trust 2.0, retry after 1 s | 6.9 | 45.9 | 22 | 513 | 319 | 9989 | 0 | 0 | 0 | 31, 0 |
| 1 | Trust 2.0, remembered checks | 6.3 | 81.5 | 39 | 617 | 364 | 9920 | 4 | 0 | 0 | 31, 0 |
| 1 | Trust 2.0, remembered checks and retry after 1 s | 6.7 | 56.4 | 27 | 538 | 332 | 9947 | 0 | 0 | 0 | 31, 0 |
