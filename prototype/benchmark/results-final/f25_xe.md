# f25_xe

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | equivocate | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | g1_levels_faulty | g1_suspensions_faulty | faulty_share_end | entity_size | base_max_ppm | base_min_ppm | faulty_base_ppm | g1_levels_honest | g1_suspensions_honest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| separate | trust2 | 31 | base | 25 |  | 9983 [9979–9987] | 230 [229–231] | 9972.5 [9962–9983] | 341 [339–343] | 0 | 0 | 0 | 627 [625–629] | 8.95 [8.9–9] | 26 | 67 | 72 [69–75] | 0 |  |  |  |  |  |  |  |  |  |
| separate+equivocator | trust2 | 31 | base | 25 | 1 | 9982 [9978–9986] | 232 | 9973.5 [9973–9974] | 343.5 [343–344] | 0 | 0 | 0 | 620.5 [619–622] | 8.85 [8.8–8.9] | 25 | 67 | 69 | 0 | 3 | 2 | 0.0323 |  |  |  |  |  |  |
| bound | trust2 | 31 | base | 25 |  | 9983.5 [9982–9985] | 230 [228–232] | 9977 [9970–9984] | 341.5 [338–345] | 0 | 0 | 0 | 621 [614–628] | 8.9 [8.8–9] | 25.5 [25–26] | 66.5 [66–67] | 71.5 [70–73] | 0 |  |  |  | 5 | 36538 | 10000 | 0 |  |  |
| bound+equivocator | trust2 | 31 | base | 25 | 1 | 9984.5 [9981–9988] | 231 | 9979.5 [9973–9986] | 342 | 0 | 0 | 0 | 623.5 [622–625] | 8.9 | 25 | 66.5 [66–67] | 74.5 [72–77] | 0 | 3 | 2 | 0.01 | 5 | 36538 | 10000 | 10000 | 12 | 8 |
