# Index from the paper to the results

This file maps the claims of the paper (PVLDB submission, December 2026) to the result files, the scripts that produced them and the records in `DESIGN.md` (a development log in Chinese; section numbers are given so that the record of each run can be found). Every row of a result file records all parameters of its run.

- Prototype results are under `prototype/benchmark/`. The final batch is in `results-final/`; `results-final/NUMBERS.txt` is the summary printed by `final_numbers.py` at the end of that batch. The directories `results-final-v1/` to `-v4/` hold earlier full reruns and are kept for comparison only.
- Most batches are defined in `p5.py` (`python3 p5.py <batch>` runs one, `python3 p5.py report` writes the `.md` tables); forks are run by `fork_local.py` and `run_fork_package.sh`; the whole final batch is `run_final_p3.sh`, and the leader-rule comparison and the epoch length are `run_rest.sh`.
- The current rules are in `SPEC.md`.

## Section 5: Security analysis

| Claim | Where |
|---|---|
| Bounded model checking of accountable safety on one table: 4 nodes of equal weight, 4 views, 58.8 million states, no violation; a counterexample within 3 views without monotonic signing views | `formal/JolteonAccountability.tla` and its configurations (TLC), `formal/mc_jolteon.py`; `formal/results/jolteon.md` and the TLC logs in `formal/results/jolteon_logs/`; DESIGN §15.79 |
| Two-epoch model: the fork at a handover within 5 views without H5, no violation with it | `formal/mc_handover.py`, `formal/Handover.tla`, `formal/MCHandover.tla`; `formal/results/handover.md` |
| Table 4, last row: the chain halts at the 11th failed node of 31 without the budget and at the 13th with it | `results-margin/margin.csv` (`margin.py`); DESIGN §15.65 (pilot), §15.69–15.70 |
| Proposition 10, proof of (d): facts shifted at handovers cause 1.3 convictions of honest entities per year in expectation at $n=31$ and 0.11 at $n=100$ (Byzantine base share 0.3, epochs of 25 views, 9 views per second) | `benchmark/shiftrate.py` (analytic, independence model); DESIGN §15.62, §15.75 |

## Section 6.1: Weights and reputation

| Claim | Where |
|---|---|
| Table 5 and the comparison of leader rules (no reputation, Aptos-style, failed proposal, Trust 2.0; 31 nodes, 10 key sets, 930 runs): views per second and views to restrict 3 silent leaders (147 against 78), 71% fewer timeouts than without reputation, the share of honest member-epochs at the failure weight, convictions of honest leaders, about 139 thousand honest-led views with one conviction, the 144 paired comparisons | `results-rmain/rmainstat.md`, `rmainextra.md`, `partA.csv`–`partD.csv`, `cpu.csv`, `facts.tgz` (`rmain.py`, `rmainstat.py`, `rmainextra.py`); plan in DESIGN §15.53 and §15.71, results in §15.72 |
| The threshold chosen after the runs ($\ln 300$) against the rule fixed beforehand ($\ln 10^2$) | `results-rmain/rmainextra.md` (sections on the thresholds); the registered rule and the choice in DESIGN §15.53, the final batch in §15.72 |
| 3 silent leaders, Trust 2.0 against the baseline: 58% fewer timeouts | `results-final/fin_silent.csv`, `fin_silent.md`; DESIGN §15.70 |
| Targeted framing before GST: only the targets are convicted, total reduction at most 7.6%, colluding share at most 0.209 (bound 0.215) | `results-final/tgt_frame.csv`, `tgt_frame.md`; DESIGN §15.70 |
| Unresponsive weight introduced gradually, with and without the budget, 5 key sets | `results-margin/margin.csv`; DESIGN §15.65, §15.70 |

## Section 6.2: Accountability while weights change

| Claim | Where |
|---|---|
| 12 single-epoch forks, all culprits identified from one side's commit proof and one honest record; with the TC out of the block no node can be blamed | `results-final/fork.jsonl`; summary in `NUMBERS.txt` ("Forks within one epoch"); DESIGN §15.70 |
| 18 forks after 237–257 epochs, 36 adjudications, evidence packages of 722–788 kB all accepted by a verifier that holds only the genesis table | `results-final/fork_package.jsonl`; summary in `NUMBERS.txt` ("Forks across epochs"); DESIGN §15.70 |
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
| Under 10% late messages the latency is 4.4% higher (95% interval 0.6% to 11.7%) | `results-final/f25_late.csv`, `lc.csv` (`stats_a4.py`); DESIGN §15.70 |
| YCSB and SmallBank with a deterministic execution layer: the state digests agree in all 54 runs | `results-final/wl.csv`, `wl.md`, `wlsat.csv` |

## Further batches

Batches that the paper no longer reports in detail are still in the repository: G1 grading on the prototype (`results-final/fin_g1_*.stat`), long runs under correlated lateness (`a1*`, `r3_long*`), censoring nodes and the load of protected transactions (`f25_censor*`, `r4_*`), handover disturbance (`r2_handover*`), counting on two tables (`h5live*`), the epoch length (`results-epoch/`, DESIGN §15.56) and the throughput–latency curves (`r7_xt*`, `xtplot.py`). The protocol-level simulations are in `sim2/` and the static analyses in `ttru/`.

## Version tags

The tag `paper-v12` marks the code and data of an earlier version of the paper (2026-11-12). The numbers of the submission come from the final batch described above.
