# f25_xe

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | equivocate | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | g1_levels_faulty | g1_suspensions_faulty | faulty_share_end | entity_size | base_max_ppm | base_min_ppm | faulty_base_ppm | g1_levels_honest | g1_suspensions_honest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| separate | trust2 | 31 | base | 25 |  | 9978 [9974–9982] | 229.5 [229–230] | 9968 [9967–9969] | 341 | 0 | 0 | 0 | 628.5 [628–629] | 9 | 26 | 67 | 70.5 [69–72] | 0 |  |  |  |  |  |  |  |  |  |
| separate+equivocator | trust2 | 31 | base | 25 | 1 | 9980.5 [9978–9983] | 232 | 9968.5 [9966–9971] | 343.5 [343–344] | 0 | 0 | 0 | 620 | 8.9 | 25 | 66.5 [66–67] | 73 [70–76] | 0 | 3 | 2 | 0.0323 |  |  |  |  |  |  |
| bound | trust2 | 31 | base | 25 |  | 9977.5 [9977–9978] | 229.5 [228–231] | 9968 [9966–9970] | 340.5 [338–343] | 0 | 0 | 0 | 627 [624–630] | 8.95 [8.9–9] | 25.5 [25–26] | 67.5 [67–68] | 70 | 0 |  |  |  | 5 | 36538 | 10000 | 0 |  |  |
| bound+equivocator | trust2 | 31 | base | 25 | 1 | 9982 [9979–9985] | 229.5 [228–231] | 9974 [9968–9980] | 341.5 [339–344] | 0 | 0 | 0 | 625.5 [621–630] | 8.95 [8.9–9] | 25.5 [25–26] | 66.5 [66–67] | 69 | 0 | 3 | 2 | 0.01 | 5 | 36538 | 10000 | 10000 | 12 | 8 |
