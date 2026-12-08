# Trust 2.0: bounded and accountable reputation-weighted consensus

**Trust 2.0 is a weighted BFT consensus layer (2-chain HotStuff family) for proof-of-stake ledgers operated mainly by licensed institutions. Voting power is the product of stake capped by certification, a reputation whose total effect is bounded by a budget, and a suspension switch driven by evidence that cannot be forged. This repository holds the prototype built on asonnino/hotstuff, the protocol-level simulator, the bounded model checking and all experiment scripts and results of the paper.**

> The prototype runs only our own nodes on a single machine; it does not connect to or measure any live network. The case study on aptos-core (`prototype/casestudy/`) builds blocks and certificates in memory inside a unit test.

**Where to start**
- `prototype/SPEC.md`: the current rules and default parameters, precise enough for an independent implementation; `prototype/consensus/src/tests/replay_vectors.json` lets such an implementation be checked bit by bit (SPEC.md §9).
- `prototype/PAPER_INDEX.md`: every number of the paper, with its result file, script and record.
- `prototype/RULES_MAP.md`: each rule with its implementation, unit tests and experiments.
- `prototype/DESIGN.md`: the development log (in Chinese), which keeps every superseded design and the record of every run; it is not the specification.

## The scheme in brief

The voting power of node $i$ is

$$T_i=\mathrm{CapNorm}(w_i)\cdot r_i\cdot z_i .$$

- $w_i$ is the base weight the chain already has, its stake.
- CapNorm merges the nodes of one beneficial owner into an entity (bound by certification) and applies two caps: an entity holds at most cap, and the uncertified class at most $u_{\max}$.
- $r_i\in[r_{\min},1]$ is a reputation that can only decrease; the total weight removed by reputation is bounded by the budget $B_{\mathrm{rep}}$.
- $z_i$ is a suspension switch, set only by evidence that the node signed contradictory messages.

**Evidence tiers: the forgeability of a piece of evidence bounds the consequence it may have.**

| Tier | Evidence | Consequence |
|---|---|---|
| G1, unforgeable | Double vote, vote for an invalid block, highQC regression (E3), cross-epoch contradiction, self-contradictory NR bit | Graded penalties: loss of proposing rights, suspension (at most 10% of the base weight at once) or eviction after confirmation by governance |
| G2, joint attestation | AT accusation (timeouts with a share above 2/3 reporting that no usable proposal, header and data, arrived), transaction omission fact | Exclusion from leader election and a reputation reduction within the budget |
| Unused | Whether a view formed a QC, block production time and similar data | Never used |

Weight tables change by epoch: a table is fixed one epoch in advance, takes effect only after the terminal block of the previous epoch is committed, and certificates at the end of an epoch need a quorum on both tables. Blocks embed the timeout certificate (TC), and the signing state is made durable before a signature is sent. Under these rules every safety violation can be attributed, from two commit proofs and the records of one honest node, to validators holding more than one third of one epoch table, and a third party holding only the genesis table can verify the evidence.

## Layout

| Directory | Content |
|---|---|
| `prototype/` | The prototype, built on [asonnino/hotstuff](https://github.com/asonnino/hotstuff) (Rust, 2-chain HotStuff with TCs, Apache-2.0); provenance in `prototype/UPSTREAM.md`. Benchmarks and all prototype results are under `prototype/benchmark/`; the case study on aptos-core is in `prototype/casestudy/` |
| `formal/` | Bounded model checking of accountable safety (Jolteon-type 2-chain HotStuff, with the TC in the voting rule): an explicit-state Python model `mc_jolteon.py` and the TLA+ specification `JolteonAccountability.tla` (4 TLC configurations); the two-epoch handover model `mc_handover.py` and its TLA+ specification `Handover.tla` (9 TLC configurations); the forensic overhead estimate `overhead.py` |
| `sim2/` | Protocol-level event simulator: 2-chain commit, weighted vote counting, leader rules and evidence, adversary models, a synthetic network and a transaction layer, with tests and experiments; see `sim2/README.md` |
| `ttru/` | Static analyses: the cheapest set reaching one third of the voting power (exact knapsack), slashing bounds and an exhaustive check of quorum intersection across epochs. They use an earlier form of the formula, $\mathrm{CapNorm}(s_i+\pi_iK_i)$; with $K=0$ it is the current one |
| `sim/` | Two abstract models of an early stage (`d4_sim.py`, `d4_finite_memory.py`), used by `sim2/experiments/m1_e2_collapse.py` |

## Prototype

Building needs Rust and Clang (for RocksDB). From `prototype/`:

```bash
cargo build --release
```

```bash
cargo test -p consensus --release
```

Message sizes and verification times:

```bash
cargo test -p consensus --release overhead -- --ignored
```

Local experiments run under a CPU quota with `prototype/benchmark/run_local.py`; the batches of the paper are defined in `prototype/benchmark/p5.py` and `fork_local.py`, and `prototype/PAPER_INDEX.md` lists the command and result file behind every number. The final batch ran on a 16-core Linux server with a quota of 12 cores.

## Simulator, model checking and static analyses

Python 3.9 or later:

```bash
pip install -r requirements.txt
```

All commands below run from the repository root.

Checks (from tens of seconds to a few minutes):

```bash
python -m sim2.tests.test_regression
```

```bash
python -m sim2.tests.test_weighted
```

```bash
python -m sim2.tests.test_v05
```

Protocol-level experiments (results go to `sim2/results/`; the full scale needs a multi-core machine, adjustable with `SIM_PROCS` and `SIM_SEEDS`):

```bash
SIM_PROCS=8 python -m sim2.experiments.dirTtru at
```

```bash
SIM_PROCS=8 python -m sim2.experiments.dirTtruReview all
```

```bash
SIM_PROCS=8 python -m sim2.experiments.dirTtruV12 all
```

Bounded model checking (4 nodes, 2 Byzantine, 3 views, a few seconds):

```bash
python formal/mc_jolteon.py --views 3
```

Searching for a counterexample without monotonic signing views (rule R3):

```bash
python formal/mc_jolteon.py --views 3 --no-r3
```

The TLA+ models need Java and `tla2tools.jar`, which is not included; download it from the TLA+ releases (github.com/tlaplus/tlaplus/releases) into `formal/tools/`. From `formal/`:

```bash
java -XX:+UseParallelGC -cp tools/tla2tools.jar tlc2.TLC -workers auto -config JolteonAccountability_base.cfg JolteonAccountability.tla
```

The two-epoch model `Handover.tla` runs through the wrapper `MCHandover.tla`, which supplies the weight tables, with the configurations `Handover_*.cfg`:

```bash
java -XX:+UseParallelGC -cp tools/tla2tools.jar tlc2.TLC -workers auto -config Handover_fix4.cfg MCHandover.tla
```

The two-epoch Python model reproduces the gap at a handover and checks the rules that close it (results in `formal/results/handover.md`):

```bash
python formal/mc_handover.py --witness
python formal/mc_handover.py --views 5 --h5 none --tc-epoch any --votes current --stop-on ledger_fork
python formal/mc_handover.py --views 4 --h5 full --tc-epoch chain --safety
```

Forensic overhead (certificate sizes and the fraction of blocks that embed a TC):

```bash
python formal/overhead.py
```

Static analyses (results go to `ttru/results/`):

```bash
python ttru/ttru_region.py
```

```bash
python ttru/epoch_check.py
```

## Notes

- Model checking covers small configurations only and is not a proof for arbitrary sizes; the proofs are in the paper.
- The simulator results come from synthetic populations (Pareto-distributed stake) and serve to compare designs; they do not describe any real network. Where an older simulation result differs from the paper, the paper and `prototype/PAPER_INDEX.md` prevail.
- The result directories cited by the paper (`prototype/benchmark/results-final/`, `results-rmain/`, `results-margin/`, `results-handover/`, `results-n4/`, `formal/results/`) and the tables of the current scheme in `sim2/results/` (`dirTtru_v12*`, `dirTtru_review*`, `dirTtru_sens_h1p`, `dirTtru_gamma_h1p`, `dirTtru_grid_h1p`, `dirTtru_ablation_h1p`) are in English. Tables written by earlier runs (the other files in `sim2/results/`, `ttru/results/` and `prototype/benchmark/results-p5/`) still carry Chinese labels; the scripts now print English, so rerunning them gives English tables.
- The graded penalties of the simulator are in `sim2/punish.py` (`dirTtruV12`; long horizons, parameter sensitivity and $n=100$ in `dirTtruV12b`). An entity that reaches L4 by repeat offenses alone, with neither evidence of malice nor a fork, is lowered to L3 by governance by default (`repeat_evict=False`); the early `dirTtruG1` follows the older rule (suspension on first proof).
