# Overhead of the forensic rules (certificate and evidence sizes, verification work, frequency of blocks embedding a TC)

## Certificate and evidence sizes (bytes; BLS12-381 minpk, minimal encoding)

| n | QC | TC (per-signer hq) | E1 evidence (all culprits) | E3 evidence (all culprits) | pairings to verify a TC (d distinct hq) |
|---|---|---|---|---|---|
| 31 | 148 | 432 | 296 | 836 | d + 1, plus 2 for the attached QC (the QC itself is 2) |
| 100 | 157 | 818 | 314 | 1231 | d + 1, plus 2 for the attached QC (the QC itself is 2) |
| 200 | 169 | 1378 | 338 | 1803 | d + 1, plus 2 for the attached QC (the QC itself is 2) |

Note: byte counts use the minimal encoding; the actual structures of Aptos (e.g. VoteData carries two BlockInfo) are larger, so the relative overhead of embedding a TC is smaller in practice; pairings are counted after aggregating public keys per message; the number of signers is 2n/3+1 with equal weights.


## Fraction of blocks that must embed a TC (simulation, n=31, 8 populations per cell, second half of the views)

| scenario | ε | fraction of blocks embedding a TC (mean [min–max]) | fraction of views ending in a timeout | extra bytes per block at n=100 | at n=200 |
|---|---|---|---|---|---|
| no adversary | 0.0 | 0.0000 [0.0000–0.0000] | 0.0000 | 0.0 | 0.0 |
| no adversary | 0.05 | 0.0005 [0.0000–0.0010] | 0.0005 | 0.4 | 0.7 |
| no adversary | 0.1 | 0.0068 [0.0020–0.0141] | 0.0068 | 5.6 | 9.4 |
| no adversary | 0.2 | 0.0970 [0.0889–0.1020] | 0.0973 | 79.3 | 133.6 |
| silent leaders | 0.0 | 0.0469 [0.0368–0.0991] | 0.0499 | 38.4 | 64.7 |
| targeted partial sending | 0.0 | 0.2422 [0.2051–0.2626] | 0.2418 | 198.1 | 333.7 |
| slow leaders (1.8 s) | 0.0 | 0.0000 [0.0000–0.0000] | 0.0000 | 0.0 | 0.0 |
| vote withholding + false NR | 0.1 | 0.2505 [0.1586–0.3566] | 0.2510 | 204.9 | 345.2 |

Note: extra bytes per block = fraction of blocks embedding a TC × TC size. With the simulated block payload of 250 kB, even if every block embeds a TC, the share of the block taken by the TC at n=200 is only about 0.55%.
