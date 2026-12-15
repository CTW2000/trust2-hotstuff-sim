# fin_silent

Median over the runs (range in brackets).

| scenario | build | nodes | net | epoch_length | faults | consensus_tps | consensus_latency_ms | e2e_tps | e2e_latency_ms | timeouts | client_misses | timeout_rounds | top_round | rounds_per_s | epochs | lag_median_ms | lag_max_ms | honest_cut | accusations_faulty | g2_excluded_faulty | min_r_faulty | faulty_share_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| silent | baseline | 31 | base | 25 | 3 | 9616 [7541–9917] | 897 [330–1095] | 9609 [7426–9893] | 1732 [1170–1856] | 57 [57–60] | 0 | 65 [64–66] | 332 [318–334] | 3.3 [3.2–3.3] | 0 | 0 | 0 | 0 |  |  |  |  |
| silent | trust2 | 31 | base | 25 | 3 | 9844 [9590–10112] | 352 [281–403] | 9698 [9589–9905] | 793 [688–914] | 24 [22–29] | 0 | 30 [29–33] | 617 [591–633] | 6.2 [5.9–6.3] | 25 [24–26] | 66 [66–67] | 72 [71–77] | 0 | 17 [14–17] | 3 | 900000 | 0.0881 [0.0879–0.0882] |
