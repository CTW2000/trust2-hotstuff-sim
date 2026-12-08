# Bounded model checking of the epoch handover (`formal/mc_handover.py`, 2026-11-16)

**Model:** two epochs. The genesis block is the terminal block of the old epoch, so every other old-epoch block is a suffix block, and the new epoch does not end within the bound. Weights are integers, one set per table. An honest node enters the new epoch only once it holds a commit proof of the terminal block, and it signs only messages of its current epoch; after entering the new epoch it may sign one more timeout of the new epoch in the same view. Byzantine nodes sign any message at any time. Environment: server, Python 3.14.

**Properties checked:**
- No honest node holds evidence pointing at itself (E1, generalized E3, E4).
- For any two conflicting direct commits, the set named by the case analysis of the proof holds more than 1/3 of the new table and contains no honest node; otherwise the state is recorded as "named share insufficient".
- Two conflicting blocks committed in the new epoch are recorded as a "ledger fork".

**Rule variants:**
- `--h5 none`: certificates are counted only on the table of their own epoch (before the fix). `suffix`: the S16 draft, in which only the QCs of suffix blocks and the TCs embedded in suffix blocks are counted on both tables. `full`: every old-epoch certificate past the end of the epoch is counted on both tables (current rule).
- `--tc-epoch any`: a block may embed a TC of any epoch (before the fix). `chain`: the epoch of the TC lies between the epoch of the block's QC and the epoch of the block (V3).
- `--votes late`: a node may vote for a block of a view not higher than its current view but higher than any view it has signed (rule N2 of the paper). `current`: votes only in the current view (the prototype's behavior, a subset of the former).

## 1. Byzantine share 30%, honest weights swapped between the two tables (37/33/30 becomes 33/37/30)

| rule | views | votes | states | result |
|---|---|---|---|---|
| before the fix | 3 | late | 1,349,078 (exhaustive) | conflicting direct commits, named share insufficient (30%); no ledger fork within 3 views |
| before the fix | 4 | late | 253,774 (stop on first) | **ledger fork**, 6 steps |
| before the fix | 5 | current | 1,207,672 (stop on first) | **ledger fork**, 7 steps |
| H5 of the S16 draft, V3 | 5 | current | 181,871 (stop on first) | **ledger fork**, 8 steps (an old-epoch TC embedded in a new-epoch block) |
| current rules, E4 of the S16 draft | 3 | late | 166 (stop on first) | **honest node named** (one timeout signed in each epoch in the same view) |
| current rules | 3 | late | 52,349 (exhaustive) | no violation |
| current rules | 4 | late | 3,715,363 (exhaustive) | no violation |
| current rules | 5 | current | 11,303,755 (cut off at 6 GB of memory; everything within 12 steps checked) | no violation |

The 7-step execution before the fix (r0 still in the old epoch, r1 already in the new epoch, r2 Byzantine):

```
r0 votes S1<G> in epoch 1
r0 times out in view 2 of epoch 1 with hq 1
r0 times out in view 3 of epoch 1 with hq 1
r1 votes N2<S1<G>> in epoch 2 (enters epoch 2 first)
r1 votes N3<N2<S1<G>>> in epoch 2
r1 votes N4<S1<G>,TC1(m=1)> in epoch 2
r1 votes N5<N4<S1<G>,TC1(m=1)>> in epoch 2
```

N2 is committed by N3 and N4 by N5, and the two conflict. Each certificate consists of one honest node plus the Byzantine node: the old-epoch TC is r0 and r2 on the old table (67%), and the new-epoch QC is r1 and r2 on the new table (67%).

## 2. Other weights

| weights (old table, new table) | Byzantine share | rule | views | votes | states | result |
|---|---|---|---|---|---|---|
| 25/25/25/25, 25/25/25/25 | 50%, 50% | current | 3 | late | 3,124,501 (exhaustive) | 438,795 states with conflicting commits (14,156 pairs of them ledger forks); in every one the named set holds more than 1/3 of the new table and contains no honest node; the evidence is E1 or E4 |
| 25/25/25/25, 25/25/25/25 | 50%, 50% | current | 4 | current | 10,373,589 (cut off at 8 GB of memory; everything within 7 steps checked) | 108,803 states with conflicting commits (5,324 pairs of them ledger forks), all attributable; besides two QCs in the same view, cases through a TC appear, with evidence E3 (8,627) or E4 (2,763) |
| 35/30/35, 30/35/35 | 35%, 35% | current | 3 | late | 52,349 (exhaustive) | no conflicting commits |
| 35/30/35, 30/35/35 | 35%, 35% | current | 4 | current | 2,811,350 (exhaustive) | no conflicting commits |
| 33/32/35, 38/34/28 | 35%, 28% | current | 4 | late | 1,035,001 (exhaustive) | no conflicting commits |

## 3. Scope

- Only two epochs and one terminal block; conflicts between different terminal blocks (case 1 of the proof of the theorem) are outside the model, since they reduce to conflicts under one table.
- Within 3 views the only forks are two QCs in the same view (classes A and B of the proof); cases through a TC need 4 views or more. With 4 nodes of equal weight and 4 views the state space exceeds exhaustive search in Python, so only executions within 7 steps are checked.
- This is bounded checking, not a machine-checked proof.

## 4. TLA+ specification against TLC (`formal/Handover.tla`)

`Handover.tla` is a TLA+ port of `mc_handover.py`, with states and transitions in one-to-one correspondence; the weight tables are written in the wrapper module `MCHandover.tla` (TLC configuration files cannot hold tuples). Three invariants: `NoHonestEvidence`, `Accountable`, `NoLedgerFork`. Environment: server, TLC 2.19, Java 21, 8 workers. TLC does no symmetry reduction, so configurations with equal weights are compared with Python's `--no-symmetry`.

| configuration | rules and setting | TLC states | Python states | result |
|---|---|---|---|---|
| `Handover_fix3.cfg` | current, 30%, 3 views | 52,349 | 52,349 | no violation |
| `Handover_fix4.cfg` | current, 30%, 4 views | 3,715,363 | 3,715,363 | no violation (6 min 40 s) |
| `Handover_mixed4.cfg` | current, 35% and 28%, 4 views | 1,035,001 | 1,035,001 | no violation |
| `Handover_forks3.cfg` | current, equal weights 50%, 3 views | 6,248,606 | 6,248,606 | no violation (12 min 41 s); 877,590 states with conflicting commits, all attributable |
| `Handover_count3.cfg` | before the fix, 30%, 3 views, no invariant | 1,349,078 | 1,349,078 | state counts compared only |
| `Handover_gap4.cfg` | before the fix, 4 views | stop on first | stop on first | `NoLedgerFork` violated, 6 steps, as in Python |
| `Handover_gap5.cfg` | before the fix, 5 views, votes only in the current view | stop on first | stop on first | `NoLedgerFork` violated, 7 steps, as in Python |
| `Handover_draft5.cfg` | H5 of the S16 draft, 5 views | stop on first | stop on first | `NoLedgerFork` violated, 8 steps, as in Python |
| `Handover_draftE4.cfg` | E4 of the S16 draft, 3 views | stop on first | stop on first | `NoHonestEvidence` violated, 4 steps, as in Python |

For the five exhaustive configurations, the state counts of the two implementations agree one by one.

## 5. Reproduction

```bash
python formal/mc_handover.py --witness
python formal/mc_handover.py --views 5 --h5 none --tc-epoch any --votes current --stop-on ledger_fork
python formal/mc_handover.py --views 4 --h5 full --tc-epoch chain --safety
python formal/mc_handover.py --w1 25,25,25,25 --w2 25,25,25,25 --byz 2,3 --views 3
# TLC (from formal/; tla2tools.jar in formal/tools/)
java -XX:+UseParallelGC -cp tools/tla2tools.jar tlc2.TLC -workers auto -config Handover_fix4.cfg MCHandover.tla
```
