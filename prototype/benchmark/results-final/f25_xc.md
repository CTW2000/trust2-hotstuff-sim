# f25_xc

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | stakes | uncertified | entity_cap_ppm | class_cap_ppm | faults | equivocate | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | base_max_ppm | base_min_ppm | faulty_base_ppm | accusations_faulty | g2_excluded_faulty | min_r_faulty | faulty_share_end | g1_levels_faulty | g1_suspensions_faulty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | trust2 | 31 | base | 25 | lognormal:1 | 10 | 50000 | 250000 |  |  | 9981 [9980–9982] | 221.5 [218–225] | 9972.5 [9972–9973] | 332 [328–336] | 0 | 0 | 0 | 648 [637–659] | 9.25 [9.1–9.4] | 26.5 [26–27] | 67 | 70.5 [69–72] | 0 | 50000 | 2624 | 0 |  |  |  |  |  |  |
| silent | trust2 | 31 | base | 25 | lognormal:1 | 10 | 50000 | 250000 | 3 |  | 9972 [9753–10191] | 447 [406–488] | 9669 [9532–9806] | 1137.5 [1021–1254] | 28 | 0 | 34 | 330.5 [329–332] | 4.7 | 14 | 67.5 [67–68] | 71.5 [70–73] | 0 | 50000 | 2624 | 112991 | 17 | 2.5 [2–3] | 900000 | 0.1038 [0.1029–0.1047] |  |  |
| equivocators | trust2 | 31 | base | 25 | lognormal:1 | 10 | 50000 | 250000 |  | 3 | 9985 [9981–9989] | 223.5 [223–224] | 9976 [9975–9977] | 333.5 [332–335] | 0 | 0 | 0 | 643.5 [642–645] | 9.2 | 26 | 67 | 71.5 [69–74] | 0 | 50000 | 2624 | 112991 |  |  |  | 0.113 | 9 | 2 |
