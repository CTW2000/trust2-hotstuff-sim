# f25_xb

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | frame | late_p | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | faulty_share_end | accusations_honest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| framers+late | trust2 | 10 | base | 25 | 2 | 0.1 | 6779.5 [6626–6933] | 2553.5 [2333–2774] | 6733 [6555–6911] | 3129.5 [2905–3354] | 188 | 0 | 294 [288–300] | 473 [455–491] | 1.9 [1.8–2] | 19 | 290.5 [286–295] | 2947 [1067–4827] | 0 | 0.2 | 1 |
| late | trust2 | 10 | base | 25 |  | 0.1 | 9906.5 [9873–9940] | 523.5 [485–562] | 9889.5 [9868–9911] | 927 [860–994] | 100 [93–107] | 0 | 192 [183–201] | 1189 [1134–1244] | 4.75 [4.5–5] | 47.5 [45–50] | 230.5 [219–242] | 3319.5 [1971–4668] | 0 |  | 3 [2–4] |
