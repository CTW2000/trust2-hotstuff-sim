# f25_xc

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | stakes | uncertified | entity_cap_ppm | class_cap_ppm | faults | equivocate | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | base_max_ppm | base_min_ppm | faulty_base_ppm | accusations_faulty | g2_excluded_faulty | min_r_faulty | faulty_share_end | g1_levels_faulty | g1_suspensions_faulty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | trust2 | 31 | base | 25 | lognormal:1 | 10 | 50000 | 250000 |  |  | 9982 [9980–9984] | 224 [222–226] | 9973.5 [9972–9975] | 333.5 [331–336] | 0 | 0 | 0 | 643.5 [639–648] | 9.2 [9.1–9.3] | 26 | 66.5 [66–67] | 77 [70–84] | 0 | 50000 | 2624 | 0 |  |  |  |  |  |  |
| silent | trust2 | 31 | base | 25 | lognormal:1 | 10 | 50000 | 250000 | 3 |  | 9398 [8999–9797] | 841.5 [393–1290] | 9298.5 [8980–9617] | 1540.5 [922–2159] | 29.5 [23–36] | 0 | 36.5 [31–42] | 307 [262–352] | 4.35 [3.7–5] | 12.5 [11–14] | 66.5 [66–67] | 73 | 0 | 50000 | 2624 | 112991 | 19 [16–22] | 3 | 900000 | 0.1029 |  |  |
| equivocators | trust2 | 31 | base | 25 | lognormal:1 | 10 | 50000 | 250000 |  | 3 | 9985 [9984–9986] | 224.5 [222–227] | 9967 | 335 [332–338] | 0 | 0 | 0 | 641.5 [639–644] | 9.15 [9.1–9.2] | 26 | 67 | 74 [69–79] | 0 | 50000 | 2624 | 112991 |  |  |  | 0.113 | 9 | 2 |
