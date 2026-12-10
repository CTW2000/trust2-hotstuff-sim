# Trust 2.0: current specification

This file records only the current rules and default parameters, so that an independent implementation can be checked against the prototype bit by bit. The history of each rule, earlier configurations and the experiment records are in `DESIGN.md` (a development log in Chinese), which keeps superseded versions and must not be cited as the specification.

- **G2:** durations are counted in views.
- **G1 and reputation recovery:** counted in epochs. They are given for a reference epoch of 100 views and converted to a number of epochs by the epoch length (`epoch::scaled`, see §6).
- **Epoch length:** 25 views by default. An epoch has at least 25 views, so a G1 duration written in views is a lower bound.

`scripts/replay_ref.py` is an integer reference implementation written from this file; it generates the ledger replay vectors of §9.

**Rule names in the paper.** The paper restates these rules under its own labels: N1 corresponds to "Valid block" and R3 in §4 and to the declared-table rules of §3; N2 to R3; N3 to R6; N4 to R8; N5 to H3 and the epoch of the latest signature in R8; N6 to N6. The pacemaker rules P1, P2 and P3 of the paper are P1 and P3 of §4 and the block fetching under "Catch-up" in §3. V3 below is a block-validity rule and is unrelated to the verifier checks V1–V4 of the paper.

## 1. Roster and CapNorm (`consensus/src/ttru.rs`)

- **Entities:**
  - The nodes of one beneficial owner are merged into one entity, whose raw weight $w_k$ is the sum of its members' weights.
  - Entities are numbered by the position of their first member in public-key order.
  - An entity with at least one uncertified member belongs to the uncertified class; otherwise it is licensed.
- **Positive weights only:** an entity with raw weight 0 has share 0; it does not vote, is not drawn as leader and does not count in the feasibility check.
- **Share of the uncertified class:** $U=\min(\lfloor\sum_{k\in U}w_k\cdot10^{18}/\sum_k w_k\rfloor,\ u_{\max},\ n_U\cdot\mathrm{cap})$, where $n_U$ is the number of uncertified entities with positive weight; the licensed class receives $10^{18}-U$.
- **Rejecting a roster (the cap is never relaxed):** `base_weights` returns `Infeasible` when
  - no entity has positive weight (`Empty`);
  - no licensed entity has positive weight (`NoLicensed`);
  - for some class, the number of its entities with positive weight times cap is below the share of the class (`Cap`).
- **Consequences of a rejection:**
  - If the genesis roster is rejected, the node refuses to start (`check_roster`, `node.rs`).
  - An admission, exit, change of class or merger that would make the roster rejected does not take effect. This is a rule of the scheme; the prototype has a fixed roster.
  - If the remaining roster is rejected after an eviction for a fork, nothing is recomputed; the base share of the evicted entities is only set to 0 (`Punishment::evict`).
  - An eviction that is not for a fork always only sets the share to 0, without recomputation: recomputing would hand the evicted share to the uncapped entities of the same class, and which entities are uncapped can be arranged by the adversary. The share of an entity zeroed without recomputation stays counted against L_max in the admission of suspensions until a recomputation, so suspended and evicted base weight together never exceed L_max through a suspension. An eviction for a fork (more than 1/3 in total) recomputes when the roster is feasible; otherwise the remaining entities would all be scaled up by about 1.5.
- **Water-filling cap (`cap_normalize`):** distributes a share $S$ among the entities of one class.
  1. In each round, let $\mathit{rest}=S-\mathrm{cap}\cdot(\text{number of fixed entities})$.
  2. A fixed entity receives cap; an entity not yet fixed receives $\lfloor w_k\cdot\mathit{rest}/\sum_{\text{not fixed}}w\rfloor$, or 0 if the weights of the entities not yet fixed sum to 0.
  3. Every entity not yet fixed whose result exceeds cap becomes fixed, and the round is repeated, until a round fixes no new entity.
- **Fixed point:** a share of 1 is $10^{18}$; every division rounds down.

## 2. Epoch table (`ttru::table`, `Epochs::split`, `Epochs::make_table`)

1. $d_k=\lfloor b_k(10^6-r_k)/10^6\rfloor$, with $r_k$ in parts per million. If $\sum_k d_k>B_{\mathrm{rep}}$, each $d_k$ becomes $\lfloor d_k B_{\mathrm{rep}}/\sum_j d_j\rfloor$.
2. $T_k=(b_k-d_k)z_k$. The integer weight of an entity is $\lfloor T_k\cdot10^6/\sum_j T_j\rfloor$; the total may fall short of $10^6$ by less than the number of entities, and the difference is not distributed.
3. The integer weight of an entity is divided among its members by their raw weights, rounding down; the remainder goes to the member of the entity that comes first in public-key order.
4. A member may lead if and only if its entity is neither excluded by G2 nor barred from proposing by G1. Being barred by G1 covers L1, a running suspension and eviction; an entity queued for suspension proposes as usual (DESIGN §15.31).
5. Quorum: a share above 2/3 of the total.
6. The tables of the initial epoch and of the next epoch are computed directly from the roster ($r=1$, no penalties).

## 3. Epochs and handover (`consensus/src/epoch.rs`, `core.rs`, `leader.rs`)

- **Terminal block:** $G_e$ is the first block of epoch $e$ on the ledger whose view is at least $v(G_{e-1})+25$; $G_0$ is the genesis block, with view 0. Views are counted by number, skipped views included.
- **H1:** $W_{e+2}$ is computed when the ledger reaches $G_e$ and takes effect once the node holds the commit proof of $G_{e+1}$.
- **H2:** a block of epoch $e+1$ must have the node's own $G_e$ as an ancestor; otherwise it is neither stored nor voted for.
- **H3:** a node enters a new epoch only once it holds the commit proof of the terminal block, and after entering it signs no message of the old epoch.
- **H4:** the blocks of the old epoch after the terminal block (suffix blocks) only certify the terminal block, and their content is not applied to the ledger; honest leaders propose them empty.
- **H5 (counting on two tables):** a QC or TC of epoch $e$ whose view is at least $s_e+L$ must reach a share above 2/3 on both $W_e$ and $W_{e+1}$ (DESIGN §15.34). A node without $W_{e+1}$ does not accept such a certificate.
- **H6 (propagation of the entry proof):** a node records the QC that made it enter its current epoch, that is, the QC that completed the commit proof of the terminal block of the previous epoch, called the entry proof. Every time the node broadcasts a timeout or a TC, it attaches its entry proof (`ConsensusMessage::Entry`, sent to the same nodes as the timeout). A node still in the previous epoch that receives it processes it as an ordinary QC if it is a QC past the end of that epoch and verifies, and thereby enters the new epoch; if it lacks the certified block, it requests the block from the signers. An entry proof that does not belong to the node's epoch or is not past the end of the epoch is dropped without verification (DESIGN §15.47, §15.48).
- **Catch-up:** timeouts and TCs carry the highest QC of their sender. A node that receives a timeout or TC of a later epoch first processes the QCs in it that are not later than its own epoch; on receiving a block of a later epoch it requests the block certified by its QC from the signers of that QC, and follows the parents back to the first block of that epoch; on receiving a vote of a later epoch it requests that block from the voter.
- **V3:** the epoch of a TC embedded in a block is not lower than that of the block's QC and not higher than that of the block. The block digest covers the epoch of the QC, so this rule can be decided from the header alone; it is also one of the grounds of E2.
- **Start view:** a block of epoch $e$ declares $s_e$ (`Block::start`), which enters the block digest; a node votes only for a block whose declared value equals its own.
- **Table chain:** a block of epoch $e$ declares the digest of $W_e$ (`Block::table`). A block whose view is at least $s_e+L$, that is, the terminal block and the blocks after it, also declares the digest of $W_{e+1}$ (`Block::next_table`); for earlier blocks this field is empty. Both enter the block digest. A node votes only for a block whose `table` equals the one it computed and whose `next_table` equals the one it computed where it must be declared and is empty where it must be empty (DESIGN §15.43). $W_{e+1}$ is computed once the ledger passes $G_{e-1}$, so every node holds it by the end of epoch $e$; blocks at the start of an epoch do not declare the next table, so a node that entered the new epoch on a commit proof before its ledger reached the terminal block can propose and vote as usual.
- **View range of an epoch:** view $v(G_e)+1$ still belongs to epoch $e$ (the child of $G_e$); epoch $e+1$ starts at view $v(G_e)+2$.
- **Leader election (`leader`):**
  - **Which table draws the leader (DESIGN §15.58, §15.62):** the leader of a view is drawn from the table of the epoch to which the QC extended by the block belongs.
    - For a block inside an epoch the QC belongs to that epoch, and its table is used. For the first block of epoch $e+1$ the QC belongs to epoch $e$, so $W_e$ is used; such a block proposed by a member other than the one $W_e$ draws for that view is rejected.
    - When a node has entered epoch $e+1$ but its highest QC still belongs to epoch $e$ (no block of the new epoch has been certified), it uses $W_e$ to decide whether it proposes and to whom it forwards a TC.
    - Votes go to the leader of the next view drawn from the table of the voter's epoch; this is unchanged.
    - When the commit proof forms on time, the first block of the new epoch is at view $v(G_e)+2$, so the first view of epoch $e+1$ is still led by the old table (recorded in the table as the handover view and its leader); if that view times out, the old table keeps leading until the first block of the new epoch appears.
  - **Attribution on the ledger:** $W_{e+1}$ leads from the view after the first block of epoch $e+1$ on the chain; the leaders of the views up to that block are taken from $W_e$. The first block of epoch $e+1$ on the chain is the block whose QC belongs to epoch $e$.
  - **Candidates and weights:** every other view is drawn only among members with positive weight that may lead, with their integer weights in the table. If there is no such member, every member takes weight 1.
  - **Random value:** $x$ is the first 8 bytes of a SHA-512 digest, read as a little-endian 64-bit unsigned integer. The input of the digest is the epoch number as 16 little-endian bytes followed by the view number as 8 little-endian bytes.
  - **Selection:** the point $\lfloor x\cdot W/2^{64}\rfloor$ is taken ($W$ is the total weight of the candidates); the candidates are accumulated in ascending public-key order, and the member whose interval contains the point is the leader.
- **Table declared by a block:** the block digest covers the digest of the weight table of its epoch, that is, the epoch number and the member weights in public-key order. An honest node votes only for a block that declares its own table; E2 is judged only by the table the block declares.
- **Rejecting blocks with mismatched declarations:** when a node receives a block (a proposal, or an ancestor obtained by synchronization), it checks the declared digest of the current table, the declared digest of the next table and the declared start view; if the node holds the corresponding value and the declaration differs, the block is not stored, not processed and not applied (`handle_proposal`). Hence the ledger of an honest node contains no block that declares another table.

## 4. Protocol rules (`messages.rs`, `core.rs`)

| Rule | Content |
|---|---|
| R1 | Signatures carry the epoch number; a vote signs the block hash; the block hash covers the digest and view of the block certified by the embedded QC and the whole embedded TC |
| R2 | A QC lists the signatures by signer; a TC keeps, per signer, the reported highQC view $h_i$ and the NR bit, and carries the highest QC |
| R3 | Signing views are monotonic: after signing a vote or timeout for view $v$, a node votes for no view up to $v$; at most one timeout per view |
| R5 | The view of the QC attached to a timeout is lower than the view of the timeout |
| R6 | The $h$ reported by a timeout equals the local highQC view; the highQC never decreases; on receiving a TC the node adopts its highest QC |
| R8 | The signing state above is written to disk synchronously (fsync) before a signature leaves the node, so it survives both process crashes and power failures; one synchronous write per vote or timeout. The state includes the epoch of the latest signature: after a restart, if the node's epoch table lags behind it, the node signs no message of an earlier epoch. The implementation keeps and syncs this state separately and does not require blocks and transaction batches to be written with it; blocks lost in a power failure are fetched again (DESIGN §15.41) |
| N6 | NR = 1 states that by the time of the timeout the node had not received both the header and the data of the leader's proposal; a node that voted must sign NR = 0 |
| P1 | Propagation of TCs: a node that assembles a TC itself broadcasts it to all nodes. A node that enters a view on a TC sent by another member, and is not the leader of that view, forwards the TC together with its entry proof (H6) to the leader of that view; at most once per view, and no TC of a view already left is forwarded. A TC embedded in a block is not forwarded, since the author of the block is the leader of that view (DESIGN §15.50) |
| P3 | Catching up on views: a node keeps the TC on which it entered its current view; a node that entered on a QC keeps nothing, since timeouts already carry the highest QC. When the timer expires again in the same view, the node resends the timeout it has signed and broadcasts this TC to all nodes; it does not do so at the first expiry. A node that has entered a new epoch and receives a TC of the previous epoch treats it as a TC of its own epoch if the TC is past the end of that epoch, its view is not below the node's current view and the node's highest QC does not belong to its own epoch; it must then reach a quorum on both the old and the new table (H5). All other messages of earlier epochs are dropped as before (DESIGN §15.67, §15.68) |
| Valid block | The view of the parent is $v-1$, or the block embeds TC$(v-1)$ and the view of the parent is not below $\max_i h_i$ |

## 5. G2 (`aggregator.rs`, `inclusion.rs`, `reputation.rs`)

- **AT accusation:** the timeout signatures of a view that report NR = 1 add up to a share above 2/3. An accusation carries its view and its epoch.
- **Protected transactions:** signed by their owner and numbered; a node forwards a transaction to all nodes when it first receives it.
  - Attestation: on entering a view, a node lists at most 64 pending transactions that it has held for at least $\Delta_g$ (500 ms by default), the earliest by local arrival.
  - Packing: a leader packs at most 1024 transactions in order of local arrival, taking only one of conflicting transactions.
  - Omission fact: a transaction listed by attestations with a share above 2/3 that is still not on chain after a block is certified yields one fact per (view, transaction). The only exemption is a transaction that has become void.
  - The pending state is not persisted.
- **Recording facts:**
  - Accusations on the ledger and valid omission proofs are adverse facts of their views.
  - Only the first fact of each view is kept, with its epoch.
  - A fact whose view is not above the last processed view is dropped and not replayed.
- **CUSUM:** one per entity, in parts per million. Adverse increment +1,609,438 (ln 5), normal increment −587,787 (ln 5/9), floor 0, conviction threshold 5,703,782 (ln 300); that is, 4 consecutive adverse facts convict (3 × ln 5 < ln 300 < 4 × ln 5).
- **Processing by view:** at $G_e$, every view $u$ after the last processed one up to $v(G_e)+1-10$ is processed in order (a lag of 10 views). Each view takes two steps:
  1. **Release:** entities whose exclusion has expired (deadline view not above $u$) are released.
  2. **Observation:** take the entity of the leader of $u$.
     - The leader is determined by the table that leads view $u$ ("Attribution on the ledger" in §3); if there is a fact and it carries an earlier epoch, by the table of that epoch.
     - If that entity is excluded, the view is skipped; otherwise the increment for a view with or without a fact is added.
     - On reaching the threshold the entity is convicted: with headroom it is excluded; without headroom the conviction is void (event `full`). In both cases the statistic is reset to 0.
- **No queue (since 2026-11-12, DESIGN §15.31):** previously a conviction without headroom waited in a queue (strictly first in, first out, void after 500 views). While queued, the convicted entity was not excluded and kept leading; the queue only postponed the exclusion until there was headroom, and it let honest entities framed before GST be excluded after GST. With void convictions, a leader that stays silent is convicted again after about 3 more failures once there is headroom.
- **Exclusion:**
  - An exclusion lasts 500 views (deadline view = view of the exclusion + 500); the statistic is reset and does not accumulate during the exclusion.
  - Headroom: the base shares (CapNorm result of the genesis roster) of the entities excluded at the same time, plus this entity, do not exceed 50%.
- **Reputation:** updated after the views have been processed:
  - An entity excluded in this round loses 0.1, down to 0.7; a void conviction does not lower reputation.
  - An entity still excluded is unchanged.
  - Every other entity recovers $20{,}000\cdot\text{epoch length}/100$ ppm per epoch (5,000 for 25-view epochs), up to $10^6$.
  - The budget $B_{\mathrm{rep}}=0.10$ acts only when the table is built (§2) and does not change reputation itself.

## 6. G1 (`evidence.rs`, `punish.rs`)

- **Evidence:**
  - Safety class: E1, a double vote; E2, a vote for an invalid block (judged by the table the block declares: a structural violation; a TC of the wrong epoch; a TC of the block's epoch that is invalid on the declared table or, past the end of the epoch, lacks a quorum on the declared next table; a TC of the previous epoch that lacks a quorum on the declared table); E3, highQC regression (the timeout is of the same epoch as the vote or of a later one); E4, a cross-epoch contradiction (a vote, together with a vote or timeout that the same signer signed in an earlier epoch for a view not lower).
  - Liveness class: E-NR, a vote followed by NR = 1.
  - Every piece of evidence carries the accused, the signing epoch $e_s$ and the epoch $e_c$ in which it went on chain (the epoch of its block).
- **Converting durations:** a number $n$ of reference epochs becomes $\max(1,\lfloor(100n+\ell/2)/\ell\rfloor)$ epochs, where $\ell$ is the epoch length. Defaults:

| Duration | Reference epochs | Epochs at 25 views |
|---|---|---|
| L1, barred from proposing | 1 | 4 |
| Signing window | 1 | 4 |
| L2 suspension | 4 | 16 |
| L3 suspension | 32 | 128 |
| On-chain window | 32 | 128 |
| Validity and look-back period for repeat offenses | 64 | 256 |
| L4 governance delay | 2 | 8 |

- **Taking effect:** evidence that goes on chain in epoch $e$ (at $G_e$ or before) takes effect in $W_{e+2}$. When $W_k$ is built, all pending evidence with $e_c<k$ is taken in, in on-chain order.
- **Validity:** evidence with $e_c-e_s$ above the look-back period is dropped when it goes on chain.
- **Age of E2 evidence:** E2 is judged by the table the block declares, a node rejects a whole block that carries evidence it cannot judge, and nodes keep only the latest 17 tables. Therefore a proposer drops E2 evidence whose block is from an epoch 14 or more before the current one (`epoch::E2_MAX_AGE`); E1, E3 and E-NR need no table and are not affected (DESIGN §15.31).
- **Deduplication:** signing windows are aligned by signing epoch, that is, evidence with the same $\lfloor e_s/\text{signing window}\rfloor$ belongs to the same window. Each (entity, class, signing window) is recorded once; later evidence only serves to raise the grade. A proposer also keeps pending evidence under the same key and puts only one piece per window on chain (`Epochs::evidence_window`).
- **Repeat offenses:** computed when an item is first graded, as the number of graded items of the same entity and class whose on-chain epoch is not earlier than $e_c-$ look-back period.
- **Correlated share $c$ (safety class):** the larger of the following two, both in base shares of the genesis roster, each entity counted once:
  - the share of the entities involved in safety-class evidence of the same signing window;
  - if $e_c+$ on-chain window $>k$: the share of the entities involved in safety-class evidence whose on-chain epoch lies in $(k-\text{on-chain window},\,k]$.
- **Grading:** recomputed item by item, in the order in which items were taken in, every time a table is built; a grade only rises, and a raised grade is carried out at once. Grade = starting grade + repeat offenses, capped by class:

| Case | Start | Cap |
|---|---|---|
| Liveness class (E-NR) | L1 | L3 |
| Safety class, $c\le$ cap | L2 | L4 |
| Safety class, cap < $c\le1/3$ | L3 | L4 |
| $c>1/3$ or a fork | L4 | L4 |

- **Penalties:**
  - L1 bars proposing until $k+$ L1 duration (exclusive).
  - L2 and L3 request a suspension of the corresponding duration:
    - an entity already suspended is extended from the original start to the new duration (extended only, never shortened);
    - an entity already queued takes the longer duration;
    - otherwise the entity is queued.
  - L4 is confirmed by governance after the governance delay: a fork or evidence of malice leads to eviction; otherwise the grade is lowered, to L3 for a repeat offense and to L2 for a first one.
- **Order when a table is built:**
  1. take in the evidence and grade it;
  2. carry out the governance decisions that are due;
  3. release the suspensions whose deadline epoch is not above $k$;
  4. process the suspension queue first in, first out: entities are suspended (deadline epoch = $k$ + duration) as long as the suspended base share stays within $L_{\max}$; the first one that does not fit and all after it stay queued.
- **Suspension cap:** $L_{\max}$ is the larger of the configured value and the largest base share. Queued entities propose as usual: G1 evidence cannot be forged, so postponing a suspension harms no honest node; if queuing barred proposing, that share would not be limited by $L_{\max}$, and a single widespread client defect would concentrate proposing rights on the remaining members.

## 7. Order of processing when a table is built

When the ledger reaches $G_e$, the node:
1. collects the facts at $G_e$ and before, not counting suffix blocks;
2. processes G2 by view (§5);
3. updates reputations;
4. grades G1, releases and queues suspensions, for $W_{e+2}$ (§6);
5. builds the table (§2), giving $W_{e+2}$;
6. enters epoch $e+1$ and records its handover view and handover leader (§3). The view from which $W_{e+1}$ leads is fixed when the ledger reaches the first block of epoch $e+1$.

## 8. Default parameters

| Parameter | Value |
|---|---|
| cap (per entity) | 5% (a small committee needs at least $(1-U)/n_L$, otherwise the roster is rejected) |
| $u_{\max}$ (uncertified class) | 25% |
| $L_{\max}$ | 10%, and at least cap |
| $B_{\mathrm{rep}}$ | 10% |
| Epoch length | 25 views |
| View timeout | 1 second (prototype experiments) |

## 9. Cross-implementation test vectors

All vectors are in `consensus/src/tests/`:

| Vector | Content | Source |
|---|---|---|
| `ttru_vectors.json` | CapNorm, including rejected boundary cases | Simulator (`sim2/`) |
| `g1_vectors.json` | G1 state per epoch | Simulator |
| `g2_vectors.json` | Log of the CUSUM rules | Simulator |
| `replay_vectors.json` | Ledger replay | `scripts/replay_ref.py` |

### Ledger replay vectors

The vectors give two committed ledgers:
- `small-committee`: 7 members, 910 blocks, 53 terminal blocks;
- `default-caps`: 23 members, default caps, 327 blocks, 13 terminal blocks.

Each block has only its view, its epoch, its accusations (view, epoch) and its evidence (member, E1 or E-NR, signing epoch).

Expected results:
- entity numbering and base shares;
- the view of every terminal block;
- at every terminal block: the last processed view, the G2 and G1 events, the CUSUM of every entity, reputations, exclusions, $z$, eligibility to propose and the G1 suspension queue;
- the weight table of every epoch (integer weights, eligibility to lead, the handover view and its leader);
- the leader of every view.

Cases covered:
- **Facts and timing:** late facts (dropped when exactly at the last processed view, counted when at the next view); facts within the lag that are kept for the next terminal block; negative increments of views without adverse facts; accusations and evidence in suffix blocks being ignored; timed-out views without blocks or accusations moving the terminal block later.
- **G2:** exclusion, a void conviction under the 50% cap, a new conviction and exclusion once there is headroom, release, recovery, the budget being reached.
- **G1:** deduplication within a signing window, L1 rising to L2 for a repeat offense, L3 for a correlated share above cap, queuing under $L_{\max}$, release at the end of a suspension.
- **Leaders and tables:** the handover view being led by the leader of the old table; the old table continuing to lead while the leader of the handover view is silent, until the first block of the new epoch; members with zero weight; the remainder of multi-member entities; $n_U\cdot\mathrm{cap}$ limiting the share of the uncertified class.

Not covered: omission proofs (on the ledger they are adverse facts of their view, like accusations), eviction for a fork and malice confirmed by governance, the reputation floor of 0.7, the validity period of evidence.

**Check against the prototype:** `epoch::replay_tests` replays the ledgers with `Epochs` as `Core::commit` does, and all items above agree bit by bit.

**Discriminating power:** `scripts/replay_mutants.py` turns the reference implementation into 15 common faulty implementations, each of which makes the vectors mismatch. Examples:
- counting the content of suffix blocks;
- a lag of 0 or 5;
- encoding the epoch number in 8 bytes;
- recovery not scaled by the epoch length;
- G1 durations not converted;
- giving the remainder to the last member;
- not applying $n_U\cdot\mathrm{cap}$;
- not keeping the old leader for the handover view;
- the new table leading before the first block of its epoch;
- fixing the next table only one epoch in advance.

### Running

From the repository root:
- `python3 prototype/scripts/gen_replay_vectors.py` generates the replay vectors, using the standard library only;
- `python3 prototype/scripts/replay_mutants.py` checks the discriminating power;
- the generators of the other three vectors are also in `prototype/scripts/` and run with `PYTHONPATH=.`.
