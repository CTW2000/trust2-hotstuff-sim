# f25_late

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | late_p | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | accusations_honest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| late | baseline | 31 | base | 25 | 0.1 | 9988.5 [9976–10101] | 327 [295–373] | 9980.5 [9974–10091] | 559.5 [478–599] | 15 [11–22] | 0 | 43.5 [29–62] | 677 [628–721] | 6.8 [6.3–7.2] | 0 | 0 | 0 | 0 |  |
| late | trust2 | 31 | base | 25 | 0.1 | 9979 [9863–10089] | 322.5 [297–388] | 9973.5 [9855–10081] | 539.5 [481–663] | 17 [13–25] | 0 [0–4] | 40.5 [31–59] | 677 [592–718] | 6.8 [5.9–7.2] | 27.5 [24–29] | 316 [283–353] | 4417 [430–5430] | 0 | 1 [1–2] |
