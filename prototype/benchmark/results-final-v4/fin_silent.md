# fin_silent

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | faults | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | accusations_faulty | g2_excluded_faulty | min_r_faulty | faulty_share_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| silent | baseline | 31 | base | 25 | 3 | 9863 [7574–9913] | 345 [332–356] | 9760 [7572–9837] | 1177 [1095–1194] | 58 [57–58] | 0 | 65 [64–66] | 330 [322–334] | 3.3 [3.2–3.3] | 0 | 0 | 0 | 0 |  |  |  |  |
| silent | trust2 | 31 | base | 25 | 3 | 9635 [9390–9754] | 294 [279–352] | 9630 [9389–9674] | 757 [600–788] | 25 [21–28] | 0 | 31 [29–36] | 612 [568–627] | 6.1 [5.7–6.3] | 25 [23–26] | 67 | 71 [70–73] | 0 | 16 [15–18] | 3 | 900000 | 0.0879 [0.0879–0.0882] |
