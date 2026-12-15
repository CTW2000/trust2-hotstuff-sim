# f25_late

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | late_p | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | accusations_honest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| late | baseline | 31 | base | 25 | 0.1 | 9987.5 [9971–10103] | 319 [308–394] | 9979 [9964–10078] | 534.5 [519–647] | 17 [15–23] | 0 | 47 [34–63] | 654.5 [609–688] | 6.55 [6.1–6.9] | 0 | 0 | 0 | 0 |  |
| late | trust2 | 31 | base | 25 | 0.1 | 9959 [9604–10070] | 349.5 [302–388] | 9954.5 [9603–10007] | 591 [484–648] | 18.5 [15–25] | 0 | 49.5 [36–71] | 643 [581–684] | 6.45 [5.8–6.8] | 26.5 [24–28] | 320.5 [295–393] | 4682 [1190–4960] | 0 | 1 |
