# f25_xe

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | equivocate | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | g1_levels_faulty | g1_suspensions_faulty | faulty_share_end | entity_size | base_max_ppm | base_min_ppm | faulty_base_ppm | g1_levels_honest | g1_suspensions_honest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| separate | trust2 | 31 | base | 25 |  | 9977 | 228 | 9965.5 [9959–9972] | 337.5 [337–338] | 0 | 0 | 0 | 631.5 [630–633] | 9 | 26 | 67 | 77.5 [71–84] | 0 |  |  |  |  |  |  |  |  |  |
| separate+equivocator | trust2 | 31 | base | 25 | 1 | 9976.5 [9973–9980] | 231.5 [231–232] | 9966.5 [9966–9967] | 342.5 [342–343] | 0 | 0 | 0 | 623.5 [622–625] | 8.9 | 25.5 [25–26] | 66 | 69.5 [69–70] | 0 | 3 | 2 | 0.0323 |  |  |  |  |  |  |
| bound | trust2 | 31 | base | 25 |  | 9982.5 [9979–9986] | 229.5 [228–231] | 9974 [9973–9975] | 341.5 [340–343] | 0 | 0 | 0 | 626 [624–628] | 8.95 [8.9–9] | 25.5 [25–26] | 66.5 [66–67] | 71 [70–72] | 0 |  |  |  | 5 | 36538 | 10000 | 0 |  |  |
| bound+equivocator | trust2 | 31 | base | 25 | 1 | 9976.5 [9976–9977] | 230.5 [230–231] | 9962 | 341 | 0 | 0 | 0 | 623 | 8.9 | 25 | 66.5 [66–67] | 75 [72–78] | 0 | 3 | 2 | 0.01 | 5 | 36538 | 10000 | 10000 | 12 | 8 |
