# Ablation: reputation in the voting power

Current rule (B_rep = 0.10) against exclusion from leadership only (B_rep = 0: conviction still removes leader eligibility, reputation does not drop); otherwise as dirTtruV12 (γ = 300, handover rules of the paper), n = 31, the same seeds compared run by run. “Colluder share / base share” is the voting share of the colluders divided by their base share; “final” takes the last three tables, “whole run” the mean over all tables (when participation rewards are paid by table share, this is the reward of the colluders relative to no weight reduction).

| scenario | rule | runs | colluders convicted | colluder share / base share: final (whole run) | commit fraction | max honest weight reduction | max colluder share − 1/3 |
|---|---|---|---|---|---|---|---|
| silent | current rule | 100 | 0.996 | 0.761 (0.853) | 0.970 | 0.000 | -0.034 |
| silent | leader exclusion only | 100 | 0.998 | 1.000 (1.000) | 0.969 | 0.000 | -0.034 |
| chaos | current rule | 50 | nan | 1.000 (1.036) | 1.000 | 0.100 | -0.004 |
| chaos | leader exclusion only | 50 | nan | 1.000 (1.000) | 1.000 | 0.000 | -0.037 |
| frame | current rule | 100 | nan | 1.000 (1.000) | nan | 0.000 | -0.034 |
| frame | leader exclusion only | 100 | nan | 1.000 (1.000) | nan | 0.000 | -0.034 |
| budget | current rule | 100 | nan | 1.056 (1.047) | nan | 0.100 | -0.004 |
| budget | leader exclusion only | 100 | nan | 1.000 (1.000) | nan | 0.000 | -0.037 |
