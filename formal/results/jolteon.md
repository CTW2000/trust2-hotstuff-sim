# Bounded model checking of accountable safety on one table (`formal/JolteonAccountability.tla`, 2026-12-10)

**Model:** the TLA+ specification of `formal/mc_jolteon.py` (single table, Jolteon-type 2-chain HotStuff with the TC in the voting rule): two honest and two Byzantine replicas of equal weight (Byzantine share 1/2, so that forks are possible), views 1..V, every leader Byzantine, an asynchronous network under adversarial scheduling. Invariants: `NoHonestE3` (no honest replica holds E3, lemma 1) and `Theorem1` (for every fork and every choice of signer sets, the case analysis of the theorem names a set of more than 1/3 that contains no honest replica). Symmetry reduction over the honest and over the Byzantine replicas (`SYMMETRY Symm`).

**Environment:** lab server, TLC 2.19, Java 21, 8 workers, heap 20 GB. Script `jolteon_logs/mcj_batch.sh`; the hashes of the specification, the configurations and `tla2tools.jar` are in `jolteon_logs/inputs.sha256` (identical to the files of this folder). Full TLC output: `jolteon_logs/tlc_<configuration>.log`, resource use: `.err`.

| configuration | rules | views | distinct states (generated) | depth | time | result |
|---|---|---|---|---|---|---|
| `JolteonAccountability_noR3.cfg` | late votes allowed (no R3: signing views need not increase) | 3 | 1,172 (3,330; stopped at the violation) | 7 | under 1 s | **`NoHonestE3` violated** after 5 steps |
| `JolteonAccountability_base.cfg` | current rules | 3 | 123,904 (341,283) | 13 | 2 s | no violation |
| `JolteonAccountability_base4.cfg` | current rules | 4 | **58,799,585** (194,765,858) | 17 | 24 min 49 s, 16 GB peak | no violation |

**The counterexample without R3** (`tlc_noR3.log`): h0 votes in view 1 for a block justified by the genesis QC; h1 times out in view 3 reporting the genesis QC as its highest, and then votes in view 2 for a block justified by the QC of view 1. Its timeout of view 3 and its later vote of view 2 form E3 against an honest replica, so the forensic case analysis could name it. R3 (an honest replica signs only in views higher than every view it has signed) rules out that vote.

`JolteonAccountability_nonadopt4.cfg` (the TC carries only rounds) was not run in this batch.
