# f25_xc

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | stakes | uncertified | entity_cap_ppm | class_cap_ppm | faults | equivocate | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | base_max_ppm | base_min_ppm | faulty_base_ppm | accusations_faulty | g2_excluded_faulty | min_r_faulty | faulty_share_end | g1_levels_faulty | g1_suspensions_faulty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | trust2 | 31 | base | 25 | lognormal:1 | 10 | 50000 | 250000 |  |  | 9977 [9974–9980] | 222.5 [222–223] | 9964 [9957–9971] | 331.5 [330–333] | 0 | 0 | 0 | 643 [640–646] | 9.15 [9.1–9.2] | 26 | 67 | 74.5 [69–80] | 0 | 50000 | 2624 | 0 |  |  |  |  |  |  |
| silent | trust2 | 31 | base | 25 | lognormal:1 | 10 | 50000 | 250000 | 3 |  | 9686.5 [9578–9795] | 439.5 [310–569] | 9567 [9355–9779] | 1200 [1044–1356] | 30.5 [25–36] | 0 | 37.5 [33–42] | 299 [263–335] | 4.3 [3.8–4.8] | 12.5 [11–14] | 68 | 77.5 [77–78] | 0 | 50000 | 2624 | 112991 | 19 [17–21] | 3 | 900000 | 0.1029 |  |  |
| equivocators | trust2 | 31 | base | 25 | lognormal:1 | 10 | 50000 | 250000 |  | 3 | 9978 [9973–9983] | 222 [221–223] | 9972.5 [9968–9977] | 332 [331–333] | 0 | 0 | 0 | 645 [642–648] | 9.25 [9.2–9.3] | 26 | 67 | 76 [70–82] | 0 | 50000 | 2624 | 112991 |  |  |  | 0.113 | 9 | 2 |
