# f25_xb

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | frame | late_p | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | accusations_honest | honest_cut | faulty_share_end | accusations_faulty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| framers+late | trust2 | 10 | base | 25 | 2 | 0.1 | 7359.5 [7140–7579] | 2670 [2530–2810] | 7328.5 [7110–7547] | 3313.5 [3137–3490] | 190 [188–192] | 0 | 300.5 [298–303] | 458 [452–464] | 1.85 [1.8–1.9] | 18.5 [18–19] | 191.5 [166–217] | 1073 [1064–1082] | 2.5 [2–3] | 0 | 0.2 | 1 |
| late | trust2 | 10 | base | 25 |  | 0.1 | 9880.5 [9780–9981] | 548 [533–563] | 9845 [9750–9940] | 979.5 [943–1016] | 105 [101–109] | 0 | 203 [191–215] | 1166.5 [1129–1204] | 4.65 [4.5–4.8] | 47.5 [46–49] | 194 [181–207] | 1596.5 [1192–2001] | 4 [3–5] | 0 |  |  |
