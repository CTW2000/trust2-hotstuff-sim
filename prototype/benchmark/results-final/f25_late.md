# f25_late

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | late_p | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | accusations_honest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| late | baseline | 31 | base | 25 | 0.1 | 9992.5 [9975–10103] | 329 [285–370] | 9975.5 [9962–10094] | 534 [467–614] | 17 [12–22] | 0 | 45.5 [30–58] | 679 [624–717] | 6.8 [6.2–7.2] | 0 | 0 | 0 | 0 |  |
| late | trust2 | 31 | base | 25 | 0.1 | 9980.5 [9853–10074] | 341 [299–393] | 9971 [9844–10030] | 570 [518–678] | 20 [13–27] | 0 | 49.5 [31–71] | 648.5 [587–710] | 6.5 [5.9–7.1] | 26 [24–29] | 320.5 [261–455] | 3301 [1067–5043] | 0 | 1 [1–2] |
