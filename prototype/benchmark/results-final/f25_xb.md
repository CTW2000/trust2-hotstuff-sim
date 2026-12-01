# f25_xb

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | frame | late_p | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | accusations_honest | honest_cut | faulty_share_end | accusations_faulty | g2_excluded_faulty | min_r_faulty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| framers+late | trust2 | 10 | base | 25 | 2 | 0.1 | 7383 [6922–7844] | 2162.5 [2008–2317] | 7376.5 [6916–7837] | 2875 [2799–2951] | 186.5 [185–188] | 0 | 294 [287–301] | 475.5 [465–486] | 1.9 | 19.5 [19–20] | 618.5 [206–1031] | 8284.5 [1065–15504] | 2 | 0 | 0.19595 [0.1919–0.2] | 6 | 1 | 900000 |
| late | trust2 | 10 | base | 25 |  | 0.1 | 9849 [9740–9958] | 475.5 [464–487] | 9842.5 [9731–9954] | 871.5 [866–877] | 100.5 [96–105] | 0 | 203.5 [195–212] | 1180 [1152–1208] | 4.7 [4.6–4.8] | 47.5 [46–49] | 186.5 [184–189] | 1078 [1066–1090] | 3 | 0 |  |  |  |  |
