# Index from the paper to the results

This file maps the claims of the paper (TruStuff, submitted to ACM CCS 2027; "Trust 2.0" and `trust2` in the code are the earlier name) to the result files, the scripts that produced them and the records in `DESIGN.md` (a development log in Chinese; section numbers are given so that the record of each run can be found). Every row of a result file records all parameters of its run.

- Prototype results are under `prototype/benchmark/`. The final batch (on the build of commit 19ba7a9; plan in DESIGN §15.78, results and acceptance in §15.80) is in `results-final/`, `results-rmain/`, `results-epoch/`, `results-margin/` and `results-p5/tgt_rep.csv`; `results-final/NUMBERS.txt` is the summary printed by `final_numbers.py` at the end of that batch. The numbers below are those of this batch. The directories `results-final-v1/` to `-v5/`, `results-rmain-v1/`, `-v2/`, `results-epoch-v1/`, `-v2/`, `results-margin-v1/` and `results-p5/tgt_rep-v1.csv` hold earlier runs and are kept for comparison only.
- Most batches are defined in `p5.py` (`python3 p5.py <batch>` runs one, `python3 p5.py report` writes the `.md` tables); forks are run by `fork_local.py` and `run_fork_package.sh`; the whole final batch is `run_final_p3.sh`, and the leader-rule comparison and the epoch length are `run_rest.sh`.
- The current rules are in `SPEC.md`.

## Section 5: Security analysis

| Claim | Where |
|---|---|
| Bounded model checking of accountable safety on one table: 4 nodes of equal weight, 4 views, 58.8 million states, no violation; a counterexample within 3 views without monotonic signing views | `formal/JolteonAccountability.tla` and its configurations (TLC), `formal/mc_jolteon.py`; `formal/results/jolteon.md` and the TLC logs in `formal/results/jolteon_logs/`; DESIGN §15.79 |
| Two-epoch model: the fork at a handover within 5 views without H5, no violation with it | `formal/mc_handover.py`, `formal/Handover.tla`, `formal/MCHandover.tla`; `formal/results/handover.md` |
| Table 4, last row: the chain halts at the 11th failed node of 31 without the budget and at the 13th with it | `results-margin/margin.csv` (`margin.py`); DESIGN §15.65 (pilot), §15.69–15.70, §15.80 |
| Proposition 10, proof of (d): facts shifted at handovers cause 1.3 convictions of honest entities per year in expectation at $n=31$ and 0.11 at $n=100$ (Byzantine base share 0.3, epochs of 25 views, 9 views per second) | `benchmark/shiftrate.py` (analytic, independence model); DESIGN §15.62, §15.75 |

## Section 6.1: Weights and reputation

| Claim | Where |
|---|---|
| Table 5 and the comparison of leader rules (no reputation, Aptos-style, failed proposal, TruStuff; 31 nodes, 10 key sets, 930 runs): views per second and views to restrict 3 silent leaders (147 against 78), 71% fewer timeouts than without reputation, the share of honest member-epochs at the failure weight, convictions of honest leaders, about 137 thousand honest-led views under models P, B and Q without a conviction, the 143 paired comparisons that can be computed | `results-rmain/rmainstat.md`, `rmainextra.md`, `partA.csv`–`partD.csv`, `facts.tgz` (`rmain.py`, `rmainstat.py`, `rmainextra.py`); plan in DESIGN §15.53, §15.71 and §15.78, results in §15.80 (the previous batch, with `cpu.csv` and `aptos_check.txt`, in `results-rmain-v2/` and §15.72) |
| The threshold chosen after the runs ($\ln 300$) against the rule fixed beforehand ($\ln 10^2$) | `results-rmain/rmainextra.md` (sections on the thresholds); the registered rule and the choice in DESIGN §15.53, the final batch in §15.80 |
| 3 silent leaders, TruStuff against the baseline: 56% fewer timeouts | `results-final/fin_silent.csv`, `fin_silent.md`; DESIGN §15.70, §15.80 |
| Targeted framing before GST: only the targets are convicted, total reduction at most 7.4%, colluding share at most 0.209 (bound 0.2151) | `results-final/tgt_frame.csv`, `tgt_frame.md`; DESIGN §15.70, §15.80 |
| Framing that reaches the budget (11 and 16 of 31 nodes framed, 5 runs each, 1800 s): the unscaled reduction first exceeds the budget at 688.6–749.4 s and 589.2–723.0 s, the scaled reduction stays at 10%, no other node is convicted, 6 of the other nodes reach the bound 0.2151 without exceeding it | `results-p5/tgt_rep.csv`, `tgt_rep_stat.txt` (`p5.py tgtrep`, `widestat.py`); DESIGN §15.76, §15.80 |
| Unresponsive weight introduced gradually, with and without the budget, 5 key sets | `results-margin/margin.csv`; DESIGN §15.65, §15.70, §15.80 |

## Section 6.2: Accountability while weights change

| Claim | Where |
|---|---|
| 12 single-epoch forks, all culprits identified from one side's commit proof and one honest record; with the TC out of the block no node can be blamed | `results-final/fork.jsonl`; summary in `NUMBERS.txt` ("Forks within one epoch"); DESIGN §15.70 |
| 18 forks after 242–258 epochs, 36 adjudications, evidence packages of 734–789 kB all accepted by a verifier that holds only the genesis table | `results-final/fork_package.jsonl`; summary in `NUMBERS.txt` ("Forks across epochs"); DESIGN §15.70, §15.80 |
| Evidence package for a fork in epoch 100 at $n=100$: 1.40 MB, verified in 188 ms | `results-final/package_cost.txt`; DESIGN §15.64 |
| A fork at a handover under a scripted schedule: conflicting commits with H5 off, none with it | `results-handover/off.json`, `on.json`, `half.json`; DESIGN §15.54 |
| A TC fork on the unmodified safety-rules module of aptos-core: no validator identifiable from the two ledgers, 2 with the TC | `prototype/casestudy/`; DESIGN §15.37 |

## Section 6.3: Overhead

| Claim | Where |
|---|---|
| Votes and QCs 16 bytes larger, a block without a TC 136 bytes larger; verification times | `results-final/x1_overhead_*.txt` (`cargo test -p consensus --release overhead -- --ignored`) |
| A table change takes about 0.4 ms at $n=100$ | DESIGN §14.4 |
| End-to-end latency with injected delay: 10,000 tx/s for 4 to 31 members, 2,000 tx/s for 31 to 100 | `results-final/r7_x2.csv`, `scale.csv`; `results-n4/` (baselines with drawn leaders, `n4repstat.md`); DESIGN §15.70 |
| The highest load without timeouts is the same for both versions | `results-final/r7_xt.csv`, `r7_xt.md` (`r7stat.py`) |
| Without injected delay a view takes 0.4–1.2 ms longer, 0.3–0.8 ms of it for the synchronous write | `results-final/sync.csv`, `sync.md` |
| Under 10% late messages the latency is 11.8% higher (95% interval 0.8% to 18.3%; the previous batch 4.4%, see DESIGN §15.80 for the comparison; a check with and without the ask-once limit found no effect of it, and the stalls added concentrate at epoch handovers) | `results-final/f25_late.csv`, `lc.csv` (`stats_a4.py`); the check in `results-ab/` (`abtest.py`, `abstat.py`, `abagree.py`, `abpos.py`); DESIGN §15.70, §15.80, §15.81 |
| Epoch lengths of 25, 50, 100 and 400 views under 10% late messages and with 3 silent leaders; H5 on and off (8 key sets) | `results-epoch/epoch.csv`, `epochstat.md`, `facts.tgz` (`epochlen.py`, `epochstat.py`); DESIGN §15.56, §15.80 |
| YCSB and SmallBank with a deterministic execution layer: the state digests agree in all 54 runs | `results-final/wl.csv`, `wl.md`, `wlsat.csv` |

## Further batches

Batches that the paper no longer reports in detail are still in the repository: G1 grading on the prototype (`results-final/fin_g1_*.stat`), long runs under correlated lateness (`a1*`, `r3_long*`), censoring nodes and the load of protected transactions (`f25_censor*`, `r4_*`), handover disturbance (`r2_handover*`), counting on two tables (`h5live*`) and the throughput–latency curves (`r7_xt*`, `xtplot.py`). The protocol-level simulations are in `sim2/` and the static analyses in `ttru/`.

## Version tags

The tag `paper-v12` marks the code and data of an earlier version of the paper (2026-11-12). The numbers of the submission come from the final batch described above.
