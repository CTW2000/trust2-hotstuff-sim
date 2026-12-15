# fin_silent

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | faults | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | accusations_faulty | g2_excluded_faulty | min_r_faulty | faulty_share_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| silent | baseline | 31 | base | 25 | 3 | 9620 [7517–9843] | 347 [314–359] | 9620 [7386–9724] | 1168 [1079–1176] | 57 [57–59] | 0 [0–4] | 64 [64–65] | 336 [329–338] | 3.4 [3.3–3.4] | 0 | 0 | 0 | 0 |  |  |  |  |
| silent | trust2 | 31 | base | 25 | 3 | 9812 [9741–10162] | 281 [268–368] | 9760 [9622–9978] | 702 [594–778] | 25 [21–26] | 0 | 32 [30–34] | 602 [583–612] | 6 [5.8–6.1] | 24 [24–25] | 67 [66–67] | 71 [69–72] | 0 | 16 [15–17] | 3 | 900000 | 0.0879 [0.0879–0.0884] |
