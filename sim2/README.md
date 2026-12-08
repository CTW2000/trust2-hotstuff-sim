# sim2: protocol-level event simulator

> Runs abstract protocol models only; it does not connect to or measure any real system. All commands run from the repository root.

## Architecture

| File | Role |
|---|---|
| `engine_event.py` | **The single definition of the protocol rules**: one state machine per replica plus a global event queue. Supports the vote modes P1 and P2, three roles and adversary plans, and can solve any range of views in place. It also handles weighted vote counting (`RunConfig.vote_weights`), signature records (`track_signed`) and the monotonic signing-view rule (`vote_monotone`, that is, R3) |
| `engine_fast.py` | Two closed-form cores: a QC core (no timeout within a view) and a pure TC core (no QC can form anywhere). When their conditions fail, the event engine solves the range; configurations with weights, signature records and the like are handed to the event engine entirely |
| `common.py` | Configuration `RunConfig`, roles, the shared state `State`, chain and commit (`commit_times`, 2-chain commit); weighted quorum `weighted_hit` (share strictly above 2/3); proposal arrival times `proposal_timing`, including proposal forwarding (`RunConfig.prop_forward`: `"hdr"` forwards the header and nodes missing the block fetch it in a cascade, `"full"` forwards the whole proposal; `_forwarded_timing`), serial uplink sending (`uplink_serial`), NR covering the block data (`nr_requires_data`) and the proposal bytes per view `st.prop_bytes` |
| `schedule.py` | Leader rules and evidence with a lag:<br>• R0 uniform, R1/R2 failure-rate profiles, R3 Carousel-style exclusion;<br>• **R5 `CusumExclusion`**: CUSUM conviction, exclusion cap (optionally by weight, strict first-in-first-out queue), expiry, permanent ban by G1, optional doubling of the exclusion period for repeat offenses (`double`) and external bans (`bars`); an optional second CUSUM on soft evidence (which only removes leader eligibility);<br>• evidence `bad_fact`: "failed proposer", AT accusation, transaction inclusion attestation `omit`, "no QC" `noqc`, weighted block production time `slot`;<br>• slot duration score `slot_score` and its weighted version `weighted_slot_score` (certificates assembled by the leader of $u+2$); threshold `slot_threshold` (absolute, or a multiple of the median of recent views, capped below the timeout);<br>• self-contradictory NR `liars`, E3 evidence check `e3_violators`;<br>• `verify_leaders`: recomputes the leaders afterwards from the final facts and checks that no fact was used before it was final |
| `ttru.py` | T_tru weights: base weight CapNorm(stake + π·K) (entity cap, cap on the uncertified class; K = 0 is the current formula), one weight table per epoch; reputation r only decreases and the total reduction is bounded by the budget B_rep; z = 0 on G1 proof, or graded penalties (`punish=`) |
| `punish.py` | Graded G1 penalties `GradedPunishment`: safety and liveness classes, correlated share (base shares, the larger of the signing window and the on-chain window), deduplication within a window, repeat-offense counting, L1 loss of proposing rights, L2/L3 suspension (cap on the suspended share and a first-in-first-out queue), queued entities losing proposing rights first; L4 eviction after confirmation by governance, caps recomputed only when the culprits of a fork are evicted (relaxing the entity cap if infeasible), other evictions only setting the weight to 0; safety-class evidence injected at the weight layer |
| `txlayer.py` | Transaction layer and transaction inclusion attestations (G2): forwarding, guard window, due decision (count or weighted threshold), exemptions, censoring and framing adversaries |
| `adversary.py` | Adversary plug-ins (one `ViewPlan` per view): collector framing, vote withholding, silent leaders, partial sending (optionally aimed at the heaviest honest nodes), adaptive partial sending that knows the rules, slow leaders, data withholding, timed release (`TimedRelease`, `AdaptiveTimedRelease`), NR misreporting (including greedy liars), combinations |
| `net.py` | Synthetic network: regional and access delays, bounded jitter, bandwidth, independent lateness (model P), regional failures, an asynchronous period before GST |

**Protocols:** in P2 votes are broadcast; in P1 votes go only to the next leader (single collector). Both use 2-chain commit, a Jolteon-style pacemaker (TCs carry the highQC) and forwarding. (P1 and P2 here are vote modes of the simulator and are unrelated to the pacemaker rules P1–P3 of the paper.)

**Facts used by leader rules:** the leader of view $v$ may use only facts of views $u\le v-\mathrm{lag}$ (default lag = 10). Agreement between the two engines does not prove that a fact was final when used, so `verify_leaders` checks this afterwards, and the tests require 0 inconsistencies.

## Checks

```bash
python -m sim2.tests.test_regression
```

```bash
python -m sim2.tests.test_weighted
```

```bash
python -m sim2.tests.test_v05
```

```bash
python -m sim2.tests.test_v012
```

Other tests: `test_m0`, `test_m1prep`, `test_m2`, `test_m3`, `test_rules`, `test_dirA`, `test_nrc`, `test_inc`.

- `test_regression`: 144 outputs saved before a refactoring, reproduced bit by bit by both engines (288 runs; golden data in `tests/golden/`).
- `test_weighted`: with equal shares, weighted counting agrees bit by bit with counting by number; the liveness threshold flips at 1/3; the reputation budget scales; in weighted runs all leaders come from final facts; known properties of targeted partial sending.
- `test_v012`: the caps of formula A; graded penalties for isolated, repeated and correlated faults, downgrading and queuing for client defects, eviction for a fork (relaxing the cap when recomputation is infeasible); protocol runs with greedy NR liars (honest nodes never penalized, the suspended share within its cap, leaders recomputable from the final facts); doubling of the AT exclusion period.
- `test_v05`: the queue state machine of soft evidence, the exclusion cap by weight (first in, first out), the E3 check (including positive cases under adversarial scheduling), R3, finality of facts in soft-evidence runs, the weighted due threshold for transactions; timing and bytes of proposal forwarding (hand-built network), data withholding and the NR definition under forwarding, randomized property tests of the weighted quantile bound, relative thresholds.

## Experiments

The scripts are in `experiments/` and write to `results/`. Experiments on T_tru:

| Script | Content |
|---|---|
| `dirTtru.py at / budget` | AT + CUSUM under weights; the reputation budget bound |
| `dirTtruTune.py run / run_x / run_beta / plot` | Joint tuning of the AT threshold x and the CUSUM ρ̄; sample size and colluding share |
| `dirTtruSoft.py run / plot` | Evaluation record (not part of the recommended scheme): "no QC" as soft evidence in P2; throughput under leader attacks |
| `dirTtruSlot.py run / plot` | Evaluation record (not part of the recommended scheme): a weighted block production time score as soft evidence (slow leaders, partial sending) |
| `dirTtruFwd.py run / net / timed / plot` | Evaluation record (not part of the recommended scheme): the effect of proposal forwarding on partial sending, data withholding, vote withholding with lateness and slow leaders (two baselines); false convictions of the production-time threshold under different networks and its cost at 100 Mbps; timed release |
| `dirTtruRobust.py async / adaptive` | The disordered period before GST (random delays, regional failures, adversarial scheduling); an adaptive attacker that knows the rules |
| `dirTtruG1.py` | Closed loop of G1 evidence (self-contradictory NR), with z = 0 at the most severe grade |
| `dirTtruInc.py reliab / detect` | Reliability of weighted transaction inclusion attestations and detection of censorship |
| `dirTtruE3.py` | Hard check of E3 evidence against honest nodes (with the R3 switch and positive cases) |
| `dirTtruV12.py frame / silent / chaos / budget / g1live / g1safe / deposit / all` | Reruns for the current scheme (formula A, graded penalties, suspension cap, AT doubling off / on): framing, silent leaders, the disordered period, the budget bound; liveness-class G1 grading against the old rule; injected safety-class G1 (isolated faults, repeated faults with an "evict then recompute" control, decoy suspensions, client defects, forks); static statistics of deposit allocation |
| `dirTtruReview.py frame / silent / chaos / budget / all` | Parameter review of the recommended protocol: 50 populations per cell, bootstrap 95% intervals and Wilson upper bounds; framing with lateness (two network geographies), silent leaders, a long disordered period, the budget bound |
| `ttru_perf.py` | Shared metrics (commit fraction, committed blocks per second) and the network of the disordered period |

Parallelism is set with the environment variable `SIM_PROCS` (default 8) and the number of populations with `SIM_SEEDS`. For example:

```bash
SIM_PROCS=8 SIM_SEEDS=8 python -m sim2.experiments.dirTtru at
```

`m0_*`, `m1_*`, `m2_*`, `m3_*`, `dirA*`, `dirC_*` and `dirNRC*` are experiments of early stages (a leader reputation module, collector accountability, online learning, self-contradictory NR), kept for reproduction. `m1_e2_collapse.py` depends on the two abstract models in `sim/` at the repository root.

## Known simplifications

| Item | Note |
|---|---|
| Forks and conflicting blocks are not simulated | Cross-epoch safety and accountable safety rest on the proofs; the simulator switches weight tables at fixed views |
| Certificate formats and signatures are not modeled | Evidence is decided from the state by the protocol rules |
| `noqc` reads "some node formed a QC" | Differs in about 1 of 700 views from the chain-verifiable "the QC is carried by a later proposal" |
| Votes and timeouts carry no SyncInfo; window recomputation does not replay messages in flight before the window | Known approximation, no measured difference |
| The two engines order simultaneous events differently | Cannot occur on networks with continuous jitter; bit-identical results are not guaranteed on integer-grid networks |
| Uplink bandwidth only as a serial sending model (`uplink_serial`, off by default) | No congestion control, gossip fan-out or erasure coding; when off, proposal times are underestimated for large blocks and large $n$ |
| P3 (PBFT) is not implemented | — |
