use crate::aggregator::{Accuser, Aggregator};
use crate::config::{Committee, EpochNumber};
use crate::consensus::{ConsensusMessage, Round};
use crate::epoch::{EpochConfig, Epochs};
use crate::error::{ConsensusError, ConsensusResult};
use crate::evidence::Detector;
use crate::inclusion::Inclusion;
use crate::leader::leader;
use crate::mempool::MempoolDriver;
use crate::messages::{
    extends_validly, table_digest, vote_digest, Accusation, Attestation, Block, Evidence, OmitProof, Otx, SignedTimeout, Timeout,
    Vote, QC, TC,
};
use crate::proposer::ProposerMessage;
use crate::synchronizer::{holders, Synchronizer, SYNC_FANOUT};
use crate::timer::Timer;
use async_recursion::async_recursion;
use bytes::Bytes;
use crypto::Hash as _;
use crypto::{Digest, PublicKey, SignatureService};
use log::{debug, error, info, warn};
use network::SimpleSender;
use std::cmp::max;
use std::collections::{HashMap, HashSet, VecDeque};
use store::Store;
use tokio::sync::mpsc::{Receiver, Sender};
use std::sync::OnceLock;
use std::time::{Duration, Instant};

#[cfg(test)]
#[path = "tests/core_tests.rs"]
pub mod core_tests;

#[cfg(test)]
#[path = "tests/handover_tests.rs"]
pub mod handover_tests;

/// Messages of the next epoch wait in `Deferred` up to this many bytes, shared equally by the members.
const MAX_DEFERRED_BYTES: usize = 64 << 20;

/// At most this many blocks of a later epoch requested at a time (cleared when we enter a new epoch).
const MAX_REQUESTED: usize = 2_000;

/// At most this many verified blocks past the end of the epoch kept for enter_on_proof (cleared when we enter).
const MAX_HEADERS: usize = 1_000;

/// A block of a later epoch is asked for again only after this long (the request or the replies may be late). Asking
/// on every copy of every reply would multiply the requests: each reply is itself a block of the later epoch.
const REQUEST_AGAIN_AFTER: Duration = Duration::from_millis(1_000);

/// R8: where the store keeps what a restart must not forget.
pub(crate) const SAFETY_STATE: &[u8] = b"safety_state";
/// G1 evidence detection looks this many rounds back.
const DETECT_WINDOW: Round = 300;

// A single-epoch ledger keeps SINGLE_EPOCH_LEDGER_WINDOW rounds of committed blocks; it must outlast every honest
// omission proof, which is for a round at most two detection windows old (attestations live until the periodic
// cleanup, which runs once per window), plus the rounds until the proof is included and committed.
const _: () = assert!(3 * DETECT_WINDOW <= crate::epoch::SINGLE_EPOCH_LEDGER_WINDOW);

/// A current-epoch consensus message for a round more than this far beyond ours is dropped, so that a faulty
/// member cannot grow the per-round aggregator / accuser / detector / inclusion maps by signing messages for
/// arbitrary future rounds. A node that fell behind still catches up: the certificate a far message carries (a
/// block's QC, a timeout's high QC) is processed before the message is dropped, and a TC is never dropped --
/// certificates need 2f+1 signatures, so a faulty member cannot forge them (handle_message).
const ACCEPT_WINDOW: Round = 1_000;

/// Messages of the next epoch, kept until we enter it: its votes and timeouts can reach us before the commit proof
/// that moves us there. Only the next epoch, so a message cannot sit here for good: everything leaves when we
/// enter it. Each member has an equal share of the bytes, so a faulty one cannot crowd out the others.
#[derive(Default)]
struct Deferred {
    messages: Vec<ConsensusMessage>,
    bytes: HashMap<PublicKey, usize>,
}

impl Deferred {
    /// Keep a message signed by `author`, one of `members` members; `next` is the next epoch.
    fn add(&mut self, next: EpochNumber, members: usize, author: PublicKey, message: ConsensusMessage) -> bool {
        if epoch_of(&message) != next {
            return false;
        }
        let size = bincode::serialized_size(&message).map_or(usize::MAX, |size| size as usize);
        let used = self.bytes.entry(author).or_insert(0);
        if used.saturating_add(size) > MAX_DEFERRED_BYTES / members {
            return false;
        }
        *used += size;
        self.messages.push(message);
        true
    }

    fn take(&mut self) -> Vec<ConsensusMessage> {
        self.bytes.clear();
        std::mem::take(&mut self.messages)
    }

    /// The QC of the block of the lowest round kept here: it certifies the block we need next (the first block of
    /// the next epoch, or the child of our terminal block), unless that one is here too.
    fn first_link(&self) -> Option<QC> {
        let blocks = self.messages.iter().filter_map(|message| match message {
            ConsensusMessage::Propose(block) => Some(block),
            _ => None,
        });
        blocks.min_by_key(|block| block.round).map(|block| block.qc.clone())
    }
}

/// Experiment switches (not part of the protocol, DESIGN.md §13.3).
#[derive(Clone, Copy, Default)]
pub struct Faults {
    /// Send a second vote for another digest with every vote (E1).
    pub equivocate: bool,
    /// After every vote, also broadcast an NR = 1 timeout of the same round (NR self-contradiction).
    pub lie_nr: bool,
    /// As leader, extend an older QC without a TC (a block that breaks the voting rule) and vote for it (E2).
    pub invalid_block: bool,
    /// After every vote, also broadcast a timeout of the same round with an older high QC (E3).
    pub regress: bool,
    /// Never vote, and report NR = 1 in every timeout (withheld votes plus NR lies against the leaders: the
    /// framing colluders of the simulator, which leave no G1 evidence).
    pub frame: bool,
    /// As leader, never propose; vote and time out as usual (a Byzantine silent leader).
    pub silent: bool,
    /// As leader, fill blocks after the terminal block (H4 test, DESIGN.md §15.25).
    pub fill_suffix: bool,
    /// As leader of the first block of an epoch, send it to half of the other nodes (handover test, §15.25).
    pub withhold_proof: bool,
    /// Vote only in rounds vote_from..=vote_until (0: unbounded): one half of a split-brain member (§15.15).
    pub vote_from: Round,
    pub vote_until: Round,
    /// Keep blocks in the store without their TC (§15.15, S3; the digest leaves it out, see messages.rs).
    pub tc_outside_block: bool,
    /// Ablation (§15.26): store and vote for blocks of a new epoch that do not extend our terminal block (H2 off).
    pub no_h2: bool,
    /// Ablation (§15.33): write the safety state without syncing it, as before -- it then survives a crash of the
    /// process but not a loss of power.
    pub no_sync: bool,
    /// Ablation (§15.34): count certificates past the end of an epoch under the table of that epoch alone (H5 off).
    pub no_h5: bool,
    /// Comparison (§15.58, §15.62): the table of the epoch before names the leader only at the round terminal + 2,
    /// not until a block of the new epoch is certified.
    pub no_proof_holder: bool,
    /// Comparison (§15.42): send every vote to all members, not only to the next leader. Every member then counts
    /// the votes and can assemble the QC, so a block stays certified when the next leader is slow or silent.
    pub broadcast_votes: bool,
    /// With `broadcast_votes` (§15.44): a member that assembles the QC of a round sends it to the leader of the next
    /// round, and that leader proposes on the first one it gets. Without it, a leader that the votes reach late
    /// stays in the round before while the members that did assemble the QC wait for its block, time out with
    /// NR = 1, and so accuse it.
    pub forward_qc: bool,
    /// Trial (DESIGN.md §15.73). A node whose ledger is behind the terminal block of the epoch before its own has no
    /// table of the next epoch, so it cannot judge a certificate past the end of its epoch (H5) and refuses the
    /// blocks that carry one -- among them the child of its terminal block, without which it cannot enter the next
    /// epoch. Once the ledger gets there nothing asked for those blocks again: the request made when the first block
    /// of the next epoch came was answered while the table was still missing. With this switch (a) when a further
    /// table becomes known, the messages kept for the next epoch are handled again and the blocks asked for may be
    /// asked for again; (b) every time the timer fires, the block the high QC certifies is asked for if it is not
    /// here, and so is the block before the oldest block kept for the next epoch (the first block of that epoch,
    /// which carries the commit proof: when it is late the node asks three signers once, and if all three answers
    /// are late too it stays in its epoch until a member of the next one times out and sends its entry proof).
    pub refetch: bool,
    /// Trial (DESIGN.md §15.73). A leader near the end of an epoch holds its proposal back until it has the block its
    /// high QC certifies and that block's parent, and asks three signers for the former (`propose`). Every block past
    /// the end of the epoch that arrives meanwhile makes it try again -- and ask again, although the answers are
    /// such blocks themselves. While the parent is missing (the ledger of the node stands still for want of an older
    /// block) every answer brings three more: thousands of requests and answers within seconds, behind which the
    /// node handles everything else late. With this switch the request is made at most once per REQUEST_AGAIN_AFTER,
    /// as every other request for a block is.
    pub ask_once: bool,
}

/// Experiment switch (DESIGN.md §15.27): with `Faults::frame`, frame only in the rounds these members lead (set once
/// per process; unset or empty: every round).
static FRAME_TARGETS: OnceLock<HashSet<PublicKey>> = OnceLock::new();

pub fn set_frame_targets(targets: Vec<PublicKey>) {
    if !targets.is_empty() {
        let _ = FRAME_TARGETS.set(targets.into_iter().collect());
    }
}


impl Faults {
    /// Whether the vote window lets us vote in `round` (DESIGN.md §15.15).
    pub fn votes_in(&self, round: Round) -> bool {
        round >= self.vote_from && (self.vote_until == 0 || round <= self.vote_until)
    }
}

pub struct Core {
    name: PublicKey,
    epochs: Epochs,
    store: Store,
    signature_service: SignatureService,
    mempool_driver: MempoolDriver,
    synchronizer: Synchronizer,
    rx_message: Receiver<ConsensusMessage>,
    rx_loopback: Receiver<Block>,
    tx_proposer: Sender<ProposerMessage>,
    tx_commit: Sender<Block>,
    round: Round,
    last_voted_round: Round,
    last_committed_round: Round,
    high_qc: QC,
    // The high QC before the current one (used only by the experiment switches).
    prev_high_qc: QC,
    // N6: highest round for which we hold a usable proposal (the leader's signed block and its payload).
    ready_round: Round,
    // R3: the timeout we signed for the current round, resent if the timer fires again in that round.
    last_timeout: Option<Timeout>,
    /// R8/H3: the epoch of the last vote or timeout we signed. Kept with the safety state, so that a restart whose
    /// tables are behind does not sign in an epoch before it (E4 would then hold against an honest node).
    signed_epoch: EpochNumber,
    timer: Timer,
    aggregator: Aggregator,
    // G2: NR = 1 timeouts gathered into AT accusations, which go to the proposer for the ledger.
    accuser: Accuser,
    // G2: observed transactions, attestations and omission proofs; the highest QC round whose block we hold
    // and have marked certified.
    inclusion: Inclusion,
    last_certified: Round,
    // G1: contradictions among the signed messages we verified.
    detector: Detector,
    faults: Faults,
    network: SimpleSender,
    // Messages of the next epoch, and those to handle again after entering a new epoch.
    deferred: Deferred,
    replay: VecDeque<ConsensusMessage>,
    // Blocks of a later epoch already requested, and when (cleared when we enter a new epoch).
    requested: HashMap<Digest, Instant>,
    // Verified blocks of the current epoch past its end, stored or not: the terminal block and its child, which
    // let us enter the next epoch before every block before them is here (cleared when we enter a new epoch).
    headers: HashMap<Digest, Block>,
    // A proposal for the round held back until we have the block certified by our high QC.
    pending_proposal: Option<(Round, Option<TC>)>,
    // H6 (§15.48): the QC that completed the commit proof of the terminal block of the epoch before ours, by which
    // we entered our epoch. It goes out with our timeouts and TCs, so that a node still in that epoch enters on it.
    entry: Option<QC>,
    // The entry proof of another node that we have verified and processed (cleared when we enter an epoch).
    entry_seen: Option<Digest>,
    // P3 (§15.68): the TC on which we entered the current round; none if we entered it on a QC, which our timeouts
    // carry anyway. It goes to all when the timer fires again in this round.
    entered_on: Option<TC>,
    // The round at the last round-based cleanup of the detection / accusation / inclusion state.
    last_cleanup: Round,
}

impl Core {
    #[allow(clippy::too_many_arguments)]
    pub fn spawn(
        name: PublicKey,
        committee: Committee,
        epoch_config: EpochConfig,
        inclusion: Inclusion,
        faults: Faults,
        signature_service: SignatureService,
        store: Store,
        mempool_driver: MempoolDriver,
        synchronizer: Synchronizer,
        timeout_delay: u64,
        rx_message: Receiver<ConsensusMessage>,
        rx_loopback: Receiver<Block>,
        tx_proposer: Sender<ProposerMessage>,
        tx_commit: Sender<Block>,
    ) {
        tokio::spawn(async move {
            Self::new(
                name,
                committee,
                epoch_config,
                inclusion,
                faults,
                signature_service,
                store,
                mempool_driver,
                synchronizer,
                timeout_delay,
                rx_message,
                rx_loopback,
                tx_proposer,
                tx_commit,
            )
            .run()
            .await
        });
    }

    #[allow(clippy::too_many_arguments)]
    fn new(
        name: PublicKey,
        committee: Committee,
        epoch_config: EpochConfig,
        inclusion: Inclusion,
        faults: Faults,
        signature_service: SignatureService,
        store: Store,
        mempool_driver: MempoolDriver,
        synchronizer: Synchronizer,
        timeout_delay: u64,
        rx_message: Receiver<ConsensusMessage>,
        rx_loopback: Receiver<Block>,
        tx_proposer: Sender<ProposerMessage>,
        tx_commit: Sender<Block>,
    ) -> Self {
        let epochs = Epochs::new(&committee, epoch_config);
        let mut detector = Detector::new();
        detector.set_tables(epochs.tables());
        detector.set_length(epochs.length());
        Self {
            name,
            epochs,
            signature_service,
            store,
            mempool_driver,
            synchronizer,
            rx_message,
            rx_loopback,
            tx_proposer,
            tx_commit,
            round: 1,
            last_voted_round: 0,
            last_committed_round: 0,
            high_qc: QC::genesis(),
            prev_high_qc: QC::genesis(),
            ready_round: 0,
            last_timeout: None,
            signed_epoch: 0,
            timer: Timer::new(timeout_delay),
            aggregator: Aggregator::new(),
            accuser: Accuser::new(),
            inclusion,
            last_certified: 0,
            detector,
            faults,
            network: SimpleSender::new(),
            deferred: Deferred::default(),
            replay: VecDeque::new(),
            requested: HashMap::new(),
            headers: HashMap::new(),
            pending_proposal: None,
            entry: None,
            entry_seen: None,
            entered_on: None,
            last_cleanup: 0,
        }
    }

    async fn store_block(&mut self, block: &Block) {
        let key = block.digest().to_vec();
        let value = match self.faults.tc_outside_block {
            // Experiment switch (DESIGN.md §15.15, S3): the TC is not part of the block, so the store does not keep it.
            true => bincode::serialize(&Block { tc: None, ..block.clone() }),
            false => bincode::serialize(block),
        }
        .expect("Failed to serialize block");
        self.store.write(key, value).await;
    }

    async fn read_block(&mut self, digest: &Digest) -> ConsensusResult<Option<Block>> {
        match self.store.read(digest.to_vec()).await? {
            Some(bytes) => Ok(Some(bincode::deserialize(&bytes)?)),
            None => Ok(None),
        }
    }

    fn committee(&self) -> &Committee {
        self.epochs.current()
    }

    /// The leader of `round` for what we do in it: whether we propose, and to whom a certificate goes. While no
    /// block of our epoch is certified -- our high QC is of the epoch before -- the table of that epoch still
    /// names it (§15.58, §15.62), so the member that assembles the commit proof of the terminal block leads the
    /// round the proof moves it to, as the members still in the old epoch expect.
    fn leader_now(&self, round: Round) -> PublicKey {
        let epoch = self.epochs.epoch();
        if !self.faults.no_proof_holder && epoch > self.epochs.origin() && self.high_qc.epoch + 1 == epoch {
            if let Some(old) = self.epochs.get(epoch - 1) {
                return leader(old, round);
            }
        }
        leader(self.committee(), round)
    }

    fn table(&self, epoch: u128) -> ConsensusResult<&Committee> {
        self.epochs.get(epoch).ok_or(ConsensusError::UnknownEpoch(epoch))
    }

    /// H5 (DESIGN.md §15.34): the second table a certificate of `epoch` for `round` is counted under, if any: the
    /// table of the next epoch, once the round is at or past the end of `epoch`. Without that table (a node that
    /// entered the epoch on a commit proof before its ledger got there) such a certificate cannot be judged yet.
    fn also(&self, epoch: EpochNumber, round: Round) -> ConsensusResult<Option<&Committee>> {
        if self.faults.no_h5 || !self.epochs.past_end_of(epoch, round) {
            return Ok(None);
        }
        self.table(epoch + 1).map(Some)
    }

    /// Certificates are verified against the weight table of their own epoch and, past its end, also against the
    /// table of the next one (H5).
    fn verify_qc(&self, qc: &QC) -> ConsensusResult<()> {
        if *qc == QC::genesis() {
            return Ok(());
        }
        qc.verify(self.table(qc.epoch)?)?;
        if let Some(next) = self.also(qc.epoch, qc.round)? {
            ensure!(qc.has_quorum_in(next), ConsensusError::QCRequiresQuorum);
        }
        Ok(())
    }

    fn verify_tc(&self, tc: &TC) -> ConsensusResult<()> {
        tc.verify(self.table(tc.epoch)?)?;
        if let Some(next) = self.also(tc.epoch, tc.round)? {
            ensure!(tc.has_quorum_in(next), ConsensusError::TCRequiresQuorum);
        }
        self.verify_qc(&tc.high_qc)
    }

    /// The table chain: the digest of the weight table of the epoch after `epoch`, if we have that table.
    fn next_table(&self, epoch: EpochNumber) -> Option<Digest> {
        self.epochs.get(epoch + 1).map(table_digest)
    }

    /// The table chain (DESIGN.md §15.43): what a block of `epoch` at `round` names as the next table, where
    /// `start` is the start of that epoch the block states (`Block::start`, checked against ours where we know
    /// ours). At or past the end of its epoch, s_e + L (the terminal block and the blocks after it), it names the
    /// table of the next epoch, which every node has had since its ledger passed the terminal block of the epoch
    /// before; `None` if we do not have it. Before the end it names none (the empty digest): the table of the next
    /// epoch is computed only when the ledger reaches the terminal block of the epoch before, and a node that
    /// entered the epoch on the commit proof alone (enter_on_proof) must be able to propose and vote without it.
    fn names_next_table(&self, epoch: EpochNumber, start: Round, round: Round) -> Option<Digest> {
        let length = self.epochs.length();
        match length > 0 && round >= start.saturating_add(length) {
            true => self.next_table(epoch),
            false => Some(Digest::default()),
        }
    }

    /// G2: add a verified timeout to the accuser; a new accusation goes to the proposer.
    async fn accuse(&mut self, timeout: &Timeout, committee: &Committee) {
        if let Some(accusation) = self.accuser.add(timeout, committee) {
            self.propose_accusation(accusation).await;
        }
    }

    /// G2: a verified TC whose NR = 1 reports alone exceed 2/3 is an accusation of its round.
    async fn accuse_from_tc(&mut self, tc: &TC) {
        if tc.round <= self.epochs.done() {
            return;
        }
        let accusation = match self.epochs.get(tc.epoch) {
            Some(committee) => Accusation::from_tc(tc, committee),
            None => None,
        };
        if let Some(accusation) = accusation {
            if self.accuser.note(&accusation) {
                self.propose_accusation(accusation).await;
            }
        }
    }

    /// G2: an observed transaction from a client or a node; forwarded to everyone on first receipt.
    async fn handle_otx(&mut self, otx: Otx) -> ConsensusResult<()> {
        if !self.inclusion.knows(&otx) {
            otx.verify()?;
        }
        if self.inclusion.receive(otx.clone(), Instant::now()) {
            let addresses = self
                .committee()
                .broadcast_addresses(&self.name)
                .into_iter()
                .map(|(_, x)| x)
                .collect();
            let message = bincode::serialize(&ConsensusMessage::Otx(otx))
                .expect("Failed to serialize observed transaction");
            self.network.broadcast(addresses, Bytes::from(message)).await;
        }
        Ok(())
    }

    /// G2: on entering a round, attest the observed transactions held for at least the guard.
    async fn attest_round(&mut self) {
        let otxs = self.inclusion.to_attest(Instant::now());
        if otxs.is_empty() {
            return;
        }
        let attestation = Attestation::new(
            self.round,
            self.epochs.epoch(),
            otxs,
            self.name,
            self.signature_service.clone(),
        )
        .await;
        debug!("Created {:?}", attestation);
        let addresses = self
            .committee()
            .broadcast_addresses(&self.name)
            .into_iter()
            .map(|(_, x)| x)
            .collect();
        let message = bincode::serialize(&ConsensusMessage::Attest(attestation.clone()))
            .expect("Failed to serialize attestation");
        self.network.broadcast(addresses, Bytes::from(message)).await;
        let proofs = self.inclusion.attest(attestation, self.epochs.current());
        self.propose_omissions(proofs).await;
    }

    async fn handle_attestation(&mut self, attestation: Attestation) -> ConsensusResult<()> {
        attestation.verify(self.committee())?;
        let proofs = self.inclusion.attest(attestation, self.epochs.current());
        self.propose_omissions(proofs).await;
        Ok(())
    }

    /// G2: a block we hold is certified; an omission it makes provable goes to the proposer.
    async fn certify(&mut self, block: &Block) {
        // H4: a block after the terminal block of its epoch only certifies that block and carries no transactions.
        if block.qc.epoch == block.epoch && self.epochs.suffix_after(block.epoch, block.qc.round) {
            return;
        }
        let proofs = match self.epochs.get(block.epoch) {
            Some(committee) => self.inclusion.certify(block, committee),
            None => return,
        };
        self.propose_omissions(proofs).await;
    }

    async fn propose_omissions(&mut self, proofs: Vec<OmitProof>) {
        for proof in proofs {
            debug!("Assembled {:?}", proof);
            self.tx_proposer
                .send(ProposerMessage::Omit(proof))
                .await
                .expect("Failed to send message to proposer");
        }
    }

    /// G1: evidence found by the detector goes to the proposer for the ledger.
    async fn propose_evidence(&mut self, found: Vec<Evidence>) {
        for evidence in found {
            info!("G1: found {:?}", evidence);
            self.tx_proposer
                .send(ProposerMessage::Evidence(self.epochs.evidence_window(&evidence), evidence))
                .await
                .expect("Failed to send message to proposer");
        }
    }

    async fn propose_accusation(&mut self, accusation: Accusation) {
        debug!("Assembled {:?}", accusation);
        self.tx_proposer
            .send(ProposerMessage::Accuse(accusation))
            .await
            .expect("Failed to send message to proposer");
    }

    /// Whether a message is for a round more than ACCEPT_WINDOW beyond ours. Never a TC: it is a certificate
    /// (2f+1 signatures), so it cannot be forged to fill our maps, and it moves a node that fell behind forward.
    fn beyond_window(&self, message: &ConsensusMessage) -> bool {
        !matches!(message, ConsensusMessage::TC(_) | ConsensusMessage::Entry(_))
            && round_of(message).map_or(false, |round| round > self.round.saturating_add(ACCEPT_WINDOW))
    }

    /// A message of a later epoch, signed by `author`: kept if it is of the next epoch and within `author`'s share.
    /// One of a later epoch than that goes: a node that far behind catches up through block synchronization.
    fn defer(&mut self, author: PublicKey, message: ConsensusMessage) {
        let (next, members) = (self.epochs.epoch() + 1, self.committee().size());
        self.deferred.add(next, members, author, message);
    }

    /// Ask a node for a block we miss (its sync helper answers with a Propose message).
    async fn request_block(&mut self, digest: Digest, from: PublicKey) {
        if let Some(address) = self.committee().address(&from) {
            let message = bincode::serialize(&ConsensusMessage::SyncRequest(digest, self.name))
                .expect("Failed to serialize sync request");
            self.network.send(address, Bytes::from(message)).await;
        }
    }

    /// Ask a few signers of `qc` for the block it certifies, as the synchronizer asks for a missing parent: each of
    /// them stored the block before voting for it, so one late request or reply does not hold us up. Here the
    /// missing block decides the epoch (H3), which the synchronizer does not see.
    async fn request_certified(&mut self, qc: &QC) {
        let addresses = holders(qc, self.committee(), &self.name);
        let message = bincode::serialize(&ConsensusMessage::SyncRequest(qc.hash.clone(), self.name))
            .expect("Failed to serialize sync request");
        self.network.lucky_broadcast(addresses, Bytes::from(message), SYNC_FANOUT).await;
    }

    /// A QC of our epoch or an older one, embedded in a message of a later epoch, may be the commit proof of our
    /// terminal block: process it, which enters the next epoch (H3). A QC of the next epoch is not processed
    /// before we enter it, although its table is known (H1'): our high QC stays within our epoch.
    async fn catch_up(&mut self, qc: &QC) {
        if qc.epoch <= self.epochs.epoch() && self.verify_qc(qc).is_ok() {
            self.process_qc(qc).await;
        }
    }

    fn asked_recently(&self, digest: &Digest) -> bool {
        matches!(self.requested.get(digest), Some(at) if at.elapsed() < REQUEST_AGAIN_AFTER)
    }

    /// Whether to ask for a block of a later epoch now (and note that we do): not asked for in the last
    /// REQUEST_AGAIN_AFTER, and within MAX_REQUESTED blocks.
    fn ask_now(&mut self, digest: &Digest) -> bool {
        if self.asked_recently(digest) || (!self.requested.contains_key(digest) && self.requested.len() >= MAX_REQUESTED) {
            return false;
        }
        self.requested.insert(digest.clone(), Instant::now());
        true
    }

    /// After catching up from the QC a timeout or TC of a later `epoch` carries, we may still be behind for want of
    /// the block it certifies, without which we cannot tell whether it is the commit proof. Fetch that block now
    /// rather than wait for a block of the new epoch to ask for it: a stalling round brings none, and the others may
    /// be counting on our vote.
    async fn fetch_if_behind(&mut self, epoch: EpochNumber, qc: &QC) {
        if epoch <= self.epochs.epoch() || qc.epoch > self.epochs.epoch() || self.asked_recently(&qc.hash) {
            return;
        }
        let missing = matches!(self.read_block(&qc.hash).await, Ok(None)) && !self.headers.contains_key(&qc.hash);
        if missing && self.verify_qc(qc).is_ok() && self.ask_now(&qc.hash) {
            self.request_certified(qc).await;
        }
    }

    /// A block we hold, stored or (past the end of the epoch) only verified.
    async fn block_or_header(&mut self, digest: &Digest) -> Option<Block> {
        match self.headers.get(digest) {
            Some(block) => Some(block.clone()),
            None => self.read_block(digest).await.ok().flatten(),
        }
    }

    /// H3 before our ledger gets there: `qc`, of our epoch, certifies b1 whose parent b0, at the adjacent round,
    /// is the terminal block of the epoch. Holding both and the proof is enough to enter the next epoch, whose
    /// table we know (H1'), even if a block before b0 is still missing and the ledger cannot follow yet.
    async fn enter_on_proof(&mut self, qc: &QC) {
        if qc.epoch != self.epochs.epoch() || !self.epochs.past_end(qc.round) {
            return;
        }
        let b1 = match self.block_or_header(&qc.hash).await {
            Some(block) => block,
            None => return,
        };
        let b0 = match self.block_or_header(&b1.qc.hash).await {
            Some(block) => block,
            None => return,
        };
        if b0.round + 1 == b1.round && self.epochs.enter_early(&b0) {
            debug!("Entered epoch {} before the ledger reached B{}", self.epochs.epoch(), b0.round);
            self.entered(&b0);
        }
    }

    /// The ledger reaches a terminal block (H1): the next epoch's table is ready, and we enter it now unless we
    /// already did (enter_on_proof).
    fn reach_terminal(&mut self, terminal: &Block) {
        let entered = self.epochs.enter_next(terminal);
        self.detector.set_tables(self.epochs.tables());
        if entered {
            self.entered(terminal);
        } else {
            self.accuser.cleanup(self.epochs.done() + 1);
            self.inclusion.cleanup(self.epochs.done() + 1);
            if self.faults.refetch {
                // We entered this epoch before the ledger got here, and only now know the table after it: what we
                // kept for the next epoch, or asked for, could not be judged until now.
                self.replay.extend(self.deferred.take());
                self.requested.clear();
            }
        }
    }

    /// Trial (`Faults::refetch`): ask the signers of our high QC for the block it certifies, if we do not hold it,
    /// and the signers of the QC in the oldest block kept for the next epoch for the block before that one.
    async fn refetch(&mut self) {
        let wanted: Vec<QC> = std::iter::once(self.high_qc.clone()).chain(self.deferred.first_link()).collect();
        for qc in wanted {
            if qc == QC::genesis() || self.block_or_header(&qc.hash).await.is_some() {
                continue;
            }
            if self.ask_now(&qc.hash) {
                debug!("Asking again for {} of round {}", qc.hash, qc.round);
                self.request_certified(&qc).await;
            }
        }
    }

    /// H3: we are in a new epoch; messages of it that arrived early are handled again.
    fn entered(&mut self, terminal: &Block) {
        info!(
            "Entered epoch {} at round {} (terminal block B{})",
            self.epochs.epoch(),
            self.round,
            terminal.round
        );
        self.replay.extend(self.deferred.take());
        self.requested.clear();
        self.headers.clear();
        self.entry_seen = None;
        self.accuser.cleanup(self.epochs.done() + 1);
        self.inclusion.cleanup(self.epochs.done() + 1);
        self.detector.cleanup(self.round.saturating_sub(DETECT_WINDOW));
    }

    /// H6 (§15.48): if we went from epoch `before` to the next while `qc`, a QC of `before`, was processed, it is
    /// the QC that completed the commit proof of the terminal block: our entry proof.
    fn note_entry(&mut self, before: EpochNumber, qc: &QC) {
        let now = self.epochs.epoch();
        if now == before + 1 && qc.epoch == before {
            self.entry = Some(qc.clone());
        } else if now > before {
            self.entry = None; // entered otherwise (several epochs at once): no proof of ours to pass on
        }
    }

    /// The frame that carries our entry proof, if we have one.
    fn entry_message(&self) -> Option<Bytes> {
        self.entry.as_ref().map(|qc| {
            let message = bincode::serialize(&ConsensusMessage::Entry(qc.clone())).expect("Failed to serialize entry proof");
            Bytes::from(message)
        })
    }

    /// H6: every timeout and TC we send goes out with our entry proof. The members that entered an epoch may hold
    /// no QC of the epoch before any more (their high QC is of the new epoch), and a node left behind gets no block
    /// when the round stalls; without this it could not enter, and two honest groups could stall for good.
    async fn broadcast_entry(&mut self) {
        if let Some(message) = self.entry_message() {
            let addresses = self.committee().broadcast_addresses(&self.name).into_iter().map(|(_, x)| x).collect();
            self.network.broadcast(addresses, message).await;
        }
    }

    /// H6: the entry proof of a member of the next epoch, while we are still in ours. It is a QC of our epoch past
    /// its end: process it as any QC, which enters the next epoch when it completes the commit proof of our
    /// terminal block (H3), and propose if we lead the round it moves us to. A QC that is not of our epoch or not
    /// past its end is dropped unverified, and one we have processed is not verified again; the message is not
    /// signed by its sender, and a forged one costs us what a forged TC does.
    async fn handle_entry(&mut self, qc: &QC) -> ConsensusResult<()> {
        if qc.epoch != self.epochs.epoch() || !self.epochs.past_end(qc.round) {
            return Ok(());
        }
        let digest = qc.digest();
        if self.entry_seen.as_ref() != Some(&digest) {
            self.verify_qc(qc)?;
            self.entry_seen = Some(digest);
            debug!("Processing the entry proof {:?}", qc);
            let round = self.round;
            self.process_qc(qc).await;
            if self.round > round && self.name == self.leader_now(self.round) {
                self.propose(None).await;
            }
        }
        if qc.epoch == self.epochs.epoch() {
            // Still in our epoch: the block it certifies is missing. Ask its signers for it; when it comes it
            // completes the proof our high QC already is (process_block).
            let missing = matches!(self.read_block(&qc.hash).await, Ok(None)) && !self.headers.contains_key(&qc.hash);
            if missing && self.ask_now(&qc.hash) {
                self.request_certified(qc).await;
            }
        }
        Ok(())
    }

    fn increase_last_voted_round(&mut self, target: Round) {
        self.last_voted_round = max(self.last_voted_round, target);
    }

    async fn make_vote(&mut self, block: &Block) -> Option<Vote> {
        // H3: we sign no message of an epoch other than the current one, nor of one before an epoch we have
        // signed in (after a restart the tables can be behind what we signed, R8).
        if block.epoch != self.epochs.epoch() || block.epoch < self.signed_epoch {
            return None;
        }
        // The table chain: at or past the end of the epoch we vote only for a block that names our table of the
        // next epoch too; before the end, only for one that names none (names_next_table).
        if self.epochs.start_of(block.epoch) != Some(block.start)
            || self.names_next_table(block.epoch, block.start, block.round).map_or(true, |digest| digest != block.next_table)
        {
            return None;
        }
        // Experiment switch (DESIGN.md §15.15): one half of a split-brain member votes only in its rounds.
        if !self.faults.votes_in(block.round) {
            return None;
        }

        // Check if we can vote for this block (the second rule is shared with the E2 evidence check).
        let safety_rule_1 = block.round > self.last_voted_round;
        let safety_rule_2 = extends_validly(block.round, block.qc.round, block.tc.as_ref());
        if !(safety_rule_1 && safety_rule_2) {
            return None;
        }

        // Ensure we won't vote for contradicting blocks, even after a restart.
        self.increase_last_voted_round(block.round);
        self.signed_epoch = block.epoch;
        self.remember().await;
        Some(Vote::new(block, self.name, self.signature_service.clone()).await)
    }

    /// R8: what a restart must not forget is on disk before anything we sign leaves this node. One synced write per
    /// vote or timeout, so at most two per round. The record has a small file of its own (DESIGN.md §15.41): the sync
    /// writes out nothing else, in particular not the transaction batches the database holds. Blocks are therefore
    /// not synced; a node that lost some after a loss of power fetches them again, like any node that fell behind.
    async fn remember(&mut self) {
        let state = (self.last_voted_round, &self.high_qc, &self.last_timeout, self.signed_epoch);
        let bytes = bincode::serialize(&state).expect("Failed to serialize the safety state");
        if self.faults.no_sync {
            // Ablation: the state written like any other record, to the database and without waiting for it. It
            // survives a crash of the process once the store has taken it, and is lost with the power.
            self.store.write(SAFETY_STATE.to_vec(), bytes).await;
        } else {
            self.store.write_safe(bytes).await;
        }
    }

    /// R8: pick up what a previous run remembered, if there was one. We stay in the last round we signed in and sign
    /// nothing that contradicts it: its timeout is resent as it was, and a first timeout after a vote reports NR = 0.
    /// The table stays behind until the chain has been replayed, as for any node that fell far behind.
    async fn restore(&mut self) -> bool {
        // The synced record, or the one the ablation without the sync left in the database.
        let bytes = match self.store.read_safe().await {
            Some(bytes) => bytes,
            None => match self.store.read(SAFETY_STATE.to_vec()).await {
                Ok(Some(bytes)) => bytes,
                _ => return false,
            },
        };
        let (last_voted_round, high_qc, last_timeout, signed_epoch): (Round, QC, Option<Timeout>, EpochNumber) =
            bincode::deserialize(&bytes).expect("Failed to deserialize the safety state");
        self.signed_epoch = signed_epoch;
        info!("Restored the safety state of round {}", last_voted_round);
        self.last_voted_round = last_voted_round;
        self.high_qc = high_qc;
        self.last_timeout = last_timeout;
        self.round = last_voted_round.max(1);
        self.ready_round = last_voted_round;
        true
    }

    /// R8: the ledger and the tables are in memory, the chain is in the store. Commit it up to the last commit proof
    /// we can find there: nothing of a later epoch can be processed before that, and waiting for the network to lead a
    /// fetch back to the first epoch can take very long.
    async fn replay(&mut self) -> ConsensusResult<()> {
        let digest = self.high_qc.hash.clone();
        let mut b1 = match self.read_block(&digest).await? {
            Some(block) => block,
            None => return Ok(()),
        };
        while b1.qc != QC::genesis() {
            let b0 = match self.read_block(&b1.qc.hash).await? {
                Some(block) => block,
                None => return Ok(()),
            };
            if b0.round + 1 == b1.round {
                return self.commit(b0).await;
            }
            b1 = b0;
        }
        Ok(())
    }

    async fn commit(&mut self, block: Block) -> ConsensusResult<()> {
        if self.last_committed_round >= block.round {
            return Ok(());
        }

        // Ensure we commit the entire chain, oldest first. This is needed after view-change.
        let mut to_commit = VecDeque::new();
        let mut parent = block.clone();
        while self.last_committed_round + 1 < parent.round {
            let ancestor = self
                .synchronizer
                .get_parent_block(&parent)
                .await?
                .expect("We should have all the ancestors by now");
            if ancestor.round <= self.last_committed_round {
                break;
            }
            to_commit.push_front(ancestor.clone());
            parent = ancestor;
        }
        to_commit.push_back(block.clone());

        // Save the last committed block.
        self.last_committed_round = block.round;

        // Send all the newly committed blocks to the node's application layer.
        while let Some(block) = to_commit.pop_front() {
            // H4: a block after the terminal block of its epoch only certifies that block: nothing in it goes on
            // the ledger, nor to the application.
            if self.epochs.after_terminal(&block) {
                // NOTE: this log entry is used to count the blocks left off the ledger (benchmark/p5.py).
                info!(
                    "Committed {} after the terminal block of epoch {}: not on the ledger (H4), {} batches",
                    block,
                    block.epoch,
                    block.payload.len()
                );
                for x in &block.payload {
                    // NOTE: this log entry is used to check that no batch of such a block is committed.
                    info!("Off the ledger {} -> {:?}", block, x);
                }
                for x in &block.otxs {
                    // NOTE: this log entry is used to check that such a block's protected transactions stay pending
                    // and reach the ledger in a later block (benchmark/localstat.py).
                    info!("Off the ledger {} -> observed transaction {}", block, x.id());
                }
                continue;
            }
            // NOTE: this log entry is used to compare the ledgers of the nodes (benchmark/localstat.py).
            info!("Ledger: {} {}", block, block.digest());
            // G2: the evidence on the ledger, up to and including the terminal block, decides the next table.
            self.epochs.record(&block);
            self.inclusion.commit(&block, Instant::now());
            if !block.accusations.is_empty() {
                let keys = block.accusations.iter().map(|a| (a.epoch, a.round)).collect();
                self.tx_proposer
                    .send(ProposerMessage::Accused(keys))
                    .await
                    .expect("Failed to send message to proposer");
            }
            if !block.omissions.is_empty() {
                let keys = block.omissions.iter().map(|o| (o.epoch, o.round, o.otx.id())).collect();
                self.tx_proposer
                    .send(ProposerMessage::Omitted(keys))
                    .await
                    .expect("Failed to send message to proposer");
            }
            if !block.evidence.is_empty() {
                for evidence in &block.evidence {
                    self.detector.on_ledger(evidence);
                }
                let windows = block.evidence.iter().map(|e| self.epochs.evidence_window(e)).collect();
                self.tx_proposer
                    .send(ProposerMessage::Evidenced(windows))
                    .await
                    .expect("Failed to send message to proposer");
            }

            // H1/H3: committing the terminal block of the epoch moves us to the next epoch.
            if self.epochs.is_terminal(&block) {
                self.reach_terminal(&block);
            }

            for x in &block.otxs {
                // NOTE: This log entry is used to measure the inclusion delay of observed transactions.
                info!("Committed {} -> observed transaction {}", block, x.id());
            }
            if !block.payload.is_empty() {
                info!("Committed {}", block);

                #[cfg(feature = "benchmark")]
                for x in &block.payload {
                    // NOTE: This log entry is used to compute performance.
                    info!("Committed {} -> {:?}", block, x);
                }
            }
            debug!("Committed {:?}", block);
            if let Err(e) = self.tx_commit.send(block).await {
                warn!("Failed to send block through the commit channel: {}", e);
            }
        }
        Ok(())
    }

    fn update_high_qc(&mut self, qc: &QC) {
        if qc.round > self.high_qc.round {
            self.prev_high_qc = std::mem::replace(&mut self.high_qc, qc.clone());
        }
    }

    async fn local_timeout_round(&mut self) -> ConsensusResult<()> {
        warn!("Timeout reached for round {}", self.round);

        // Increase the last voted round.
        self.increase_last_voted_round(self.round);

        // Make a timeout message. R3: sign at most one timeout per round; if the timer fires again in the
        // same round, resend the one we already signed. N6: NR when no usable proposal arrived this round.
        let epoch = self.epochs.epoch();
        // After a restart the table is behind until the chain is replayed: the timeout may be of a later epoch.
        let resent = matches!(&self.last_timeout, Some(t) if t.round == self.round && t.epoch >= epoch);
        // P3: the timer has fired in this round before, in this epoch or in the one we were in then.
        let again = matches!(&self.last_timeout, Some(t) if t.round == self.round);
        // H3 across a restart (R8): we have signed in a later epoch than the one our tables are in. Sign nothing of
        // the older epoch; the chain or the others bring us back to ours.
        if !resent && epoch < self.signed_epoch {
            self.timer.reset();
            return Ok(());
        }
        let timeout = match &self.last_timeout {
            Some(timeout) if resent => timeout.clone(),
            _ => {
                let timeout = Timeout::new(
                    self.high_qc.clone(),
                    self.round,
                    epoch,
                    /* nr */ self.ready_round < self.round || self.frames(self.round),
                    self.name,
                    self.signature_service.clone(),
                )
                .await;
                debug!("Created {:?}", timeout);
                self.last_timeout = Some(timeout.clone());
                self.signed_epoch = epoch;
                self.remember().await;
                timeout
            }
        };

        // Reset the timer.
        self.timer.reset();

        // Broadcast the timeout message.
        debug!("Broadcasting {:?}", timeout);
        let addresses = self
            .committee()
            .broadcast_addresses(&self.name)
            .into_iter()
            .map(|(_, x)| x)
            .collect();
        let message = bincode::serialize(&ConsensusMessage::Timeout(timeout.clone()))
            .expect("Failed to serialize timeout message");
        self.network
            .broadcast(addresses, Bytes::from(message))
            .await;

        // H6: with it, the proof by which we entered our epoch, for the nodes still in the epoch before.
        self.broadcast_entry().await;

        // P3: the round has outlived a second timer; the others may not have the TC that brought us here.
        if again {
            self.hand_on_tc().await;
        }

        // Trial: we stand still, perhaps for want of the block our high QC certifies.
        if self.faults.refetch {
            self.refetch().await;
        }

        // Process our message (once: a resent timeout is already in our aggregator).
        if resent {
            return Ok(());
        }
        self.handle_timeout(&timeout).await
    }

    #[async_recursion]
    async fn handle_vote(&mut self, vote: &Vote) -> ConsensusResult<()> {
        debug!("Processing {:?}", vote);
        if vote.round < self.round {
            return Ok(());
        }

        // Ensure the vote is well formed.
        let committee = self.committee().clone();
        vote.verify(&committee)?;
        let found = self.detector.vote(vote.clone());
        self.propose_evidence(found).await;

        // Add the new vote to our aggregator and see if we have a quorum.
        let also = self.also(vote.epoch, vote.round)?.cloned();
        if let Some(qc) = self.aggregator.add_vote_with(vote.clone(), &committee, also.as_ref())? {
            debug!("Assembled {:?}", qc);

            // Process the QC (this may commit, and move us to the next epoch, before we propose).
            self.process_qc(&qc).await;

            // Make a new block if we are the next leader.
            let next_leader = self.leader_now(self.round);
            if self.name == next_leader {
                self.propose(None).await;
            } else if self.faults.forward_qc && !self.faults.frame {
                // §15.44: the next leader may not have gathered these votes in time. (A framer does not help it.)
                debug!("Forwarding {:?} to {}", qc, next_leader);
                let address = self.committee().address(&next_leader);
                if let Some(address) = address {
                    let message = bincode::serialize(&ConsensusMessage::QC(qc)).expect("Failed to serialize QC");
                    self.network.send(address, Bytes::from(message)).await;
                }
            }
        }
        Ok(())
    }

    /// Experiment switch `Faults::forward_qc` (DESIGN.md §15.44): the QC of a round, assembled by another member from
    /// the votes sent to all. It moves us to the next round as our own would, and we propose if we lead that round.
    /// A QC of a round we have left is dropped unverified, so we propose at most once on forwarded QCs of a round;
    /// the message is not signed by its sender, and a forged one costs us what a forged TC does.
    async fn handle_qc(&mut self, qc: &QC) -> ConsensusResult<()> {
        if !self.faults.forward_qc || qc.round < self.round {
            return Ok(());
        }
        self.verify_qc(qc)?;
        debug!("Processing forwarded {:?}", qc);
        self.process_qc(qc).await;
        if self.name == self.leader_now(self.round) {
            self.propose(None).await;
        }
        Ok(())
    }

    async fn handle_timeout(&mut self, timeout: &Timeout) -> ConsensusResult<()> {
        debug!("Processing {:?}", timeout);
        if timeout.round < self.round {
            // G2: a late NR = 1 timeout still counts towards an accusation of its round; G1: it may contradict
            // a vote of its author.
            if timeout.round + DETECT_WINDOW > self.round {
                let committee = self.committee().clone();
                timeout.verify(&committee)?;
                let found = self.detector.timeout(SignedTimeout::from(timeout));
                self.propose_evidence(found).await;
                if timeout.nr && timeout.round > self.epochs.done() {
                    self.accuse(timeout, &committee).await;
                }
            }
            return Ok(());
        }

        // Ensure the timeout is well formed.
        let committee = self.committee().clone();
        timeout.verify(&committee)?;
        self.verify_qc(&timeout.high_qc)?;
        self.accuse(timeout, &committee).await;
        let found = self.detector.timeout(SignedTimeout::from(timeout));
        self.propose_evidence(found).await;

        // Process the QC embedded in the timeout.
        self.process_qc(&timeout.high_qc).await;
        if timeout.epoch != self.epochs.epoch() {
            return Ok(()); // the QC moved us to the next epoch
        }

        // Add the new vote to our aggregator and see if we have a quorum.
        let also = self.also(timeout.epoch, timeout.round)?.cloned();
        if let Some(tc) = self.aggregator.add_timeout_with(timeout.clone(), &committee, also.as_ref())? {
            debug!("Assembled {:?}", tc);

            // Try to advance the round.
            self.advance_on(&tc).await;

            // Broadcast the TC.
            debug!("Broadcasting {:?}", tc);
            let addresses = self
                .committee()
                .broadcast_addresses(&self.name)
                .into_iter()
                .map(|(_, x)| x)
                .collect();
            let message = bincode::serialize(&ConsensusMessage::TC(tc.clone()))
                .expect("Failed to serialize timeout certificate");
            self.network
                .broadcast(addresses, Bytes::from(message))
                .await;

            self.broadcast_entry().await;

            // Make a new block if we are the next leader.
            if self.name == self.leader_now(self.round) {
                self.propose(Some(tc)).await;
            }
        }
        Ok(())
    }

    #[async_recursion]
    async fn advance_round(&mut self, round: Round) {
        if round < self.round {
            return;
        }
        // Reset the timer and advance round.
        self.timer.reset();
        self.round = round + 1;
        self.entered_on = None; // P3: advance_on keeps the TC, if it was one
        debug!("Moved to round {}", self.round);

        // Cleanup the vote aggregator.
        self.aggregator.cleanup(&self.round);

        // Bound the detection / accusation / inclusion state by round between handovers. The detector's window
        // is round-based in every mode. The accuser and inclusion are normally bounded by the cleanup at each
        // epoch handover (which keeps the rounds not yet processed by the leader rule, up to done()); only a
        // single-epoch run, with no handover, needs them bounded here, where their per-round state is never
        // consumed and so can keep just the detection window.
        if let Some(floor) = periodic_cleanup_floor(self.round, self.last_cleanup) {
            self.last_cleanup = self.round;
            self.detector.cleanup(floor);
            if self.epochs.single_epoch() {
                self.accuser.cleanup(floor);
                self.inclusion.cleanup(floor);
            }
        }

        self.attest_round().await;
    }

    /// Near the end of an epoch our high QC may be the commit proof of the terminal block, which we can
    /// only tell once we hold the block it certifies and that block's parent (votes can arrive before the
    /// block). Then propose only when they are here, so that our block carries the right epoch; ask for them.
    async fn propose(&mut self, tc: Option<TC>) {
        let qc = self.high_qc.clone();
        let missing = match self.block_or_header(&qc.hash).await {
            Some(b1) => self.block_or_header(&b1.qc.hash).await.is_none(),
            None => true,
        };
        if self.epochs.may_end(qc.round) && missing {
            debug!("Proposal for round {} waits for {}", self.round, qc.hash);
            self.pending_proposal = Some((self.round, tc));
            if !self.faults.ask_once || self.ask_now(&qc.hash) {
                self.request_certified(&qc).await;
            }
            return;
        }
        self.generate_proposal(tc).await;
    }

    #[async_recursion]
    async fn generate_proposal(&mut self, tc: Option<TC>) {
        if self.faults.silent {
            return;
        }
        let committee = self.committee().clone();
        // The table chain: at or past the end of the epoch the block names the next table too; before the end it
        // names none, so we propose even if we entered this epoch before our ledger got there (names_next_table).
        let start = self.epochs.start_of(committee.epoch).unwrap_or(0);
        let next_table = match self.names_next_table(committee.epoch, start, self.round) {
            Some(digest) => digest,
            None => {
                debug!("No proposal for round {}: the table of the next epoch is not known yet", self.round);
                return;
            }
        };
        // Experiment switch: extend an older QC without a TC, a block no honest node votes for (E2).
        let older = self.prev_high_qc.clone();
        let (qc, tc) = match self.faults.invalid_block && older != QC::genesis() && older.round + 1 < self.round {
            true => (older, None),
            false => (self.high_qc.clone(), tc),
        };
        // H4: a block after the terminal block of the epoch only certifies it: propose it empty.
        let suffix = qc.epoch == committee.epoch
            && self.epochs.suffix_after(committee.epoch, qc.round)
            && !self.faults.fill_suffix;
        let otxs = if suffix { Vec::new() } else { self.inclusion.select() };
        // Experiment switch: the first block of an epoch (its QC is of the previous one) to half the nodes only.
        let withhold = self.faults.withhold_proof && qc.epoch < committee.epoch;
        self.tx_proposer
            .send(ProposerMessage::Make {
                round: self.round,
                qc,
                tc,
                start,
                committee,
                next_table,
                done: self.epochs.done(),
                otxs,
                suffix,
                withhold,
            })
            .await
            .expect("Failed to send message to proposer");
    }

    /// Experiment switch: a second vote of the same round for another digest, to the next leader (E1).
    async fn vote_twice(&mut self, vote: &Vote) {
        let mut hash = vote.hash.clone();
        hash.0[0] ^= 0xff;
        let digest = vote_digest(vote.epoch, &hash, vote.round);
        let signature = self.signature_service.request_signature(digest).await;
        let other = Vote { hash, signature, ..vote.clone() };
        let next_leader = leader(self.committee(), self.round + 1);
        if let Some(address) = self.committee().address(&next_leader) {
            let message = bincode::serialize(&ConsensusMessage::Vote(other)).expect("Failed to serialize vote");
            self.network.send(address, Bytes::from(message)).await;
        }
    }

    /// Experiment switch: after voting, claim no usable proposal in the same round (NR self-contradiction).
    async fn lie_about_nr(&mut self, block: &Block) {
        let timeout = Timeout::new(
            self.high_qc.clone(),
            block.round,
            block.epoch,
            /* nr */ true,
            self.name,
            self.signature_service.clone(),
        )
        .await;
        let addresses = self
            .committee()
            .broadcast_addresses(&self.name)
            .into_iter()
            .map(|(_, x)| x)
            .collect();
        let message = bincode::serialize(&ConsensusMessage::Timeout(timeout)).expect("Failed to serialize timeout");
        self.network.broadcast(addresses, Bytes::from(message)).await;
    }

    /// Experiment switch: after voting for a block certifying round j, a timeout of the same round reporting an
    /// older high QC (below j) (E3).
    async fn regress(&mut self, block: &Block) {
        if self.prev_high_qc.round >= block.qc.round {
            return;
        }
        let timeout = Timeout::new(
            self.prev_high_qc.clone(),
            block.round,
            block.epoch,
            /* nr */ false,
            self.name,
            self.signature_service.clone(),
        )
        .await;
        let addresses = self
            .committee()
            .broadcast_addresses(&self.name)
            .into_iter()
            .map(|(_, x)| x)
            .collect();
        let message = bincode::serialize(&ConsensusMessage::Timeout(timeout)).expect("Failed to serialize timeout");
        self.network.broadcast(addresses, Bytes::from(message)).await;
    }

    async fn cleanup_proposer(&mut self, b0: &Block, b1: &Block, block: &Block) {
        let digests = b0
            .payload
            .iter()
            .cloned()
            .chain(b1.payload.iter().cloned())
            .chain(block.payload.iter().cloned())
            .collect();
        self.tx_proposer
            .send(ProposerMessage::Cleanup(digests))
            .await
            .expect("Failed to send message to proposer");
    }

    #[async_recursion]
    async fn process_qc(&mut self, qc: &QC) {
        let before = self.epochs.epoch();
        // G1: the votes of its signers (every QC we process is verified).
        let found = self.detector.qc(qc);
        self.propose_evidence(found).await;

        // G2: the block it certifies, if we hold it, before we attest in the next round.
        if qc.round > self.last_certified {
            if let Ok(Some(block)) = self.read_block(&qc.hash).await {
                self.last_certified = qc.round;
                self.certify(&block).await;
            }
        }
        self.advance_round(qc.round).await;
        self.update_high_qc(qc);
        if let Err(e) = self.try_commit_via_qc(qc).await {
            warn!("{}", e);
        }
        // The commit proof of our terminal block, while a block before it is missing.
        self.enter_on_proof(qc).await;
        self.note_entry(before, qc);
    }

    /// Commit as soon as we hold a commit proof, a QC for b1 whose parent b0 is from the round just
    /// before (2-chain), rather than only when the next block is processed: a leader that assembles the
    /// commit proof of the terminal block then enters the next epoch before it proposes (H3).
    async fn try_commit_via_qc(&mut self, qc: &QC) -> ConsensusResult<()> {
        if qc.round <= self.last_committed_round + 1 {
            return Ok(());
        }
        let b1 = match self.read_block(&qc.hash).await? {
            Some(b1) if b1.qc != QC::genesis() => b1,
            _ => return Ok(()),
        };
        if let Some(b0) = self.read_block(&b1.qc.hash).await? {
            if b0.round + 1 == b1.round {
                self.mempool_driver.cleanup(b0.round).await;
                self.commit(b0).await?;
            }
        }
        Ok(())
    }

    /// Experiment switch (`Faults::frame`): whether we withhold our vote and report NR = 1 in `round` -- in every round,
    /// or (targeted framing, §15.27) only in the rounds a target leads.
    fn frames(&self, round: Round) -> bool {
        self.faults.frame
            && FRAME_TARGETS.get().map_or(true, |targets| targets.contains(&leader(self.committee(), round)))
    }

    /// H2: whether `block`, whose parent is `parent`, has as an ancestor the terminal block of the epoch before its
    /// own that we entered its epoch on. A parent of the same epoch was stored, so it passed this check already.
    async fn extends_terminal(&mut self, block: &Block, parent: &Block) -> bool {
        let epoch = block.epoch;
        if epoch <= self.epochs.origin() || parent.epoch == epoch {
            return true;
        }
        let (terminal, terminal_round) = match self.epochs.terminal(epoch - 1) {
            Some((digest, round)) => (digest.clone(), *round),
            None => return true, // not kept any more: the block is far too old to be voted on
        };
        let mut current = parent.clone();
        loop {
            if current.digest() == terminal {
                return true;
            }
            if current.epoch + 1 != epoch || current.round <= terminal_round {
                return false;
            }
            current = match self.read_block(&current.qc.hash).await {
                Ok(Some(ancestor)) => ancestor,
                _ => return false,
            };
        }
    }

    #[async_recursion]
    async fn process_block(&mut self, block: &Block) -> ConsensusResult<()> {
        debug!("Processing {:?}", block);

        // We only get here once the block's payload is available (N6: the proposal is usable). Count it only
        // when it is the proposal for the round we are in (self.round is already advanced by the caller): a
        // block of another round, e.g. a far-future one from a faulty leader, must not raise ready_round, or
        // our later timeouts of this round would wrongly report NR = 0 and no AT accusation could ever form.
        if block.round == self.round {
            self.ready_round = max(self.ready_round, block.round);
        }

        // Let's see if we have the last three ancestors of the block, that is:
        //      b0 <- |qc0; b1| <- |qc1; block|
        // If we don't, the synchronizer asks for them to other nodes. It will
        // then ensure we process both ancestors in the correct order, and
        // finally make us resume processing this block.
        let (b0, b1) = match self.synchronizer.get_ancestors(block).await? {
            Some(ancestors) => ancestors,
            None => {
                debug!("Processing of {} suspended: missing parent", block.digest());
                return Ok(());
            }
        };

        // H2: a block of a later epoch must have the terminal block we entered its epoch on as an ancestor. A block
        // that does not is never stored, so nothing built on it can be committed here either.
        if !self.extends_terminal(block, &b1).await {
            if !self.faults.no_h2 {
                // NOTE: this log entry is used to count the blocks refused by H2 (benchmark/fork_local.py).
                warn!("Refusing {}: it does not extend the terminal block of epoch {} (H2)", block, block.epoch - 1);
                return Ok(());
            }
            // NOTE: this log entry counts what H2 would have refused, in the ablation (benchmark/fork_local.py).
            warn!("Storing {} although it does not extend the terminal block of epoch {} (H2 off)", block, block.epoch - 1);
        }

        // Store the block only if we have already processed all its ancestors.
        self.store_block(block).await;


        // G2: the block's QC certifies its parent.
        self.certify(&b1).await;

        // A block fetched by synchronization may complete the commit proof we already hold (for instance
        // the child of the terminal block when we catch up with a later epoch).
        let high_qc = self.high_qc.clone();
        let before = self.epochs.epoch();
        if let Err(e) = self.try_commit_via_qc(&high_qc).await {
            warn!("{}", e);
        }
        self.note_entry(before, &high_qc);

        // The block our held-back proposal was waiting for (we may have entered the next epoch meanwhile).
        if let Some((round, _)) = self.pending_proposal {
            if round != self.round {
                self.pending_proposal = None;
            } else if block.digest() == high_qc.hash {
                let (_, tc) = self.pending_proposal.take().unwrap();
                self.generate_proposal(tc).await;
            }
        }

        self.cleanup_proposer(&b0, &b1, block).await;

        // Check if we can commit the head of the 2-chain.
        // Note that we commit blocks only if we have all its ancestors.
        if b0.round + 1 == b1.round {
            self.mempool_driver.cleanup(b0.round).await;
            let before = self.epochs.epoch();
            self.commit(b0).await?;
            self.note_entry(before, &block.qc);
        }

        // Ensure the block's round is as expected.
        // This check is important: it prevents bad leaders from producing blocks
        // far in the future that may cause overflow on the round number.
        if block.round != self.round {
            return Ok(());
        }

        // See if we can vote for this block.
        let vote = match self.make_vote(block).await {
            Some(_) if self.frames(block.round) => None,
            Some(vote) => Some(vote),
            // Experiment switch: vote for our own invalid block anyway (E2).
            None if self.faults.invalid_block && block.author == self.name && block.round == self.round => {
                Some(Vote::new(block, self.name, self.signature_service.clone()).await)
            }
            None => None,
        };
        if let Some(vote) = vote {
            debug!("Created {:?}", vote);
            if self.faults.lie_nr {
                self.lie_about_nr(block).await;
            }
            if self.faults.equivocate {
                self.vote_twice(&vote).await;
            }
            if self.faults.regress {
                self.regress(block).await;
            }
            let next_leader = leader(self.committee(), self.round + 1);
            if self.faults.broadcast_votes {
                debug!("Broadcasting {:?}", vote);
                let addresses = self
                    .committee()
                    .broadcast_addresses(&self.name)
                    .into_iter()
                    .map(|(_, x)| x)
                    .collect();
                let message = bincode::serialize(&ConsensusMessage::Vote(vote.clone()))
                    .expect("Failed to serialize vote");
                self.network.broadcast(addresses, Bytes::from(message)).await;
                self.handle_vote(&vote).await?;
            } else if next_leader == self.name {
                self.handle_vote(&vote).await?;
            } else {
                debug!("Sending {:?} to {}", vote, next_leader);
                let address = self
                    .committee()
                    .address(&next_leader)
                    .expect("The next leader is not in the committee");
                let message = bincode::serialize(&ConsensusMessage::Vote(vote))
                    .expect("Failed to serialize vote");
                self.network.send(address, Bytes::from(message)).await;
            }
        }
        Ok(())
    }

    async fn handle_proposal(&mut self, block: &Block) -> ConsensusResult<()> {
        let digest = block.digest();

        // A block of a later epoch: its QC may be the commit proof of our terminal block (H3). Otherwise
        // keep it until we get there, and fetch its parent.
        if block.epoch > self.epochs.epoch() {
            self.catch_up(&block.qc).await;
            if block.epoch > self.epochs.epoch() {
                self.defer(block.author, ConsensusMessage::Propose(block.clone()));
                if self.ask_now(&block.qc.hash) {
                    self.request_certified(&block.qc).await;
                }
                return Ok(());
            }
        }

        // A block of an epoch whose table we no longer keep is too old to matter.
        if self.epochs.get(block.epoch).is_none() {
            debug!("Dropping {} of old epoch {}", block, block.epoch);
            return Ok(());
        }

        // Ensure the block proposer is the right leader for the round (in the table of its epoch).
        let committee = self.table(block.epoch)?;
        // The first block of an epoch, whose QC is of the epoch before, is from the leader of its round in the
        // table of that epoch (§15.58, §15.62).
        let first_of_epoch = block.epoch > self.epochs.origin() && block.qc.epoch + 1 == block.epoch;
        let expected = match !self.faults.no_proof_holder && first_of_epoch {
            true => leader(self.table(block.qc.epoch)?, block.round),
            false => leader(committee, block.round),
        };
        ensure!(
            block.author == expected,
            ConsensusError::WrongLeader {
                digest,
                leader: block.author,
                round: block.round
            }
        );

        // Check the block is correctly formed, names our table of its epoch (E2: the table of its chain), and its
        // certificates against the tables of their epochs.
        block.verify(committee)?;
        ensure!(block.table == table_digest(committee), ConsensusError::MalformedBlock(digest.clone()));
        // The table chain: past the end of its epoch, a block that names another next table than ours is of another
        // branch (when we do not have that table the block is processed but gets no vote, make_vote); before the
        // end it names none.
        ensure!(
            self.names_next_table(block.epoch, block.start, block.round).map_or(true, |next| next == block.next_table),
            ConsensusError::MalformedBlock(digest.clone())
        );
        // The start of its epoch on our chain (which certificates are past the end of the epoch, H5).
        ensure!(
            self.epochs.start_of(block.epoch).map_or(true, |start| start == block.start),
            ConsensusError::MalformedBlock(digest.clone())
        );
        // V3 (DESIGN.md §15.34): the QC is of the block's epoch or an earlier one, and the TC of an epoch from the
        // QC's to the block's -- the first block of an epoch may carry a TC of the previous one, no block an older.
        let tc_epoch = block.tc.as_ref().map_or(block.epoch, |tc| tc.epoch);
        ensure!(
            block.qc.epoch <= tc_epoch && tc_epoch <= block.epoch,
            ConsensusError::MalformedBlock(digest.clone())
        );
        self.verify_qc(&block.qc)?;
        if let Some(ref tc) = block.tc {
            if let Err(e) = self.verify_tc(tc) {
                // E2: the block is invalid; votes for it that reach us are evidence, so the detector keeps it.
                let found = self.detector.block(block);
                self.propose_evidence(found).await;
                return Err(e);
            }
        }
        for accusation in &block.accusations {
            accusation.verify(self.table(accusation.epoch)?)?;
        }
        for omission in &block.omissions {
            omission.verify(self.table(omission.epoch)?)?;
        }
        for evidence in &block.evidence {
            let epochs = &self.epochs;
            evidence.verify_with(|digest| epochs.table_by_digest(digest), epochs.length())?;
        }
        let mut found = self.detector.block(block);
        if let Some(ref tc) = block.tc {
            found.extend(self.detector.tc(tc));
        }
        self.propose_evidence(found).await;

        // A block past the end of our epoch may be its terminal block or the child of it (enter_on_proof).
        let current = block.epoch == self.epochs.epoch();
        if current && self.epochs.past_end(block.round) && self.headers.len() < MAX_HEADERS {
            self.headers.insert(digest.clone(), block.clone());
            // It may complete the commit proof our high QC already is: nothing else would check again, as a
            // timeout repeated in the same round is resent without being processed.
            let high_qc = self.high_qc.clone();
            let before = self.epochs.epoch();
            self.enter_on_proof(&high_qc).await;
            self.note_entry(before, &high_qc);
            // It may be one a held-back proposal waits for (propose).
            if matches!(self.pending_proposal, Some((round, _)) if round == self.round) {
                let (_, tc) = self.pending_proposal.take().unwrap();
                self.propose(tc).await;
            }
        }

        // Process the QC. This may allow us to advance round.
        self.process_qc(&block.qc).await;

        // Process the TC (if any). This may also allow us to advance round. R6: adopt the QC it carries.
        if let Some(ref tc) = block.tc {
            self.accuse_from_tc(tc).await;
            self.process_qc(&tc.high_qc).await;
            self.advance_on(tc).await;
        }

        // Let's see if we have the block's data. If we don't, the mempool
        // will get it and then make us resume processing this block.
        if !self.mempool_driver.verify(block.clone()).await? {
            debug!("Processing of {} suspended: missing payload", digest);
            return Ok(());
        }

        // All check pass, we can process this block.
        self.process_block(block).await
    }

    /// P3 (DESIGN.md §15.68): move to the round after `tc` and keep the TC we entered it on.
    async fn advance_on(&mut self, tc: &TC) {
        let before = self.round;
        self.advance_round(tc.round).await;
        if self.round > before {
            self.entered_on = Some(tc.clone());
        }
    }

    /// P3 (DESIGN.md §15.68): send the TC on which we entered this round to all. A member that assembles a TC before
    /// the honest nodes do may send it to some of them only; those move on without having timed out, the others
    /// are then short of a quorum of timeouts for the round before, and with a silent leader in the new round the
    /// two groups would stay one round apart for good. A node that entered on a QC needs no such step: its timeouts
    /// carry its high QC. Called when the timer fires again in the same round, so a round that ends on its first
    /// timeouts sees no further message.
    async fn hand_on_tc(&mut self) {
        let tc = match &self.entered_on {
            Some(tc) if tc.round + 1 == self.round => tc.clone(),
            _ => return,
        };
        debug!("Handing on {:?}", tc);
        let addresses = self
            .committee()
            .broadcast_addresses(&self.name)
            .into_iter()
            .map(|(_, x)| x)
            .collect();
        let message = bincode::serialize(&ConsensusMessage::TC(tc)).expect("Failed to serialize timeout certificate");
        self.network.broadcast(addresses, Bytes::from(message)).await;
    }

    async fn handle_tc(&mut self, tc: TC) -> ConsensusResult<()> {
        self.verify_tc(&tc)?;
        self.accuse_from_tc(&tc).await;
        let found = self.detector.tc(&tc);
        self.propose_evidence(found).await;
        if tc.round < self.round {
            return Ok(());
        }
        self.process_qc(&tc.high_qc).await;
        self.advance_on(&tc).await;
        let next_leader = self.leader_now(self.round);
        if self.name == next_leader {
            self.propose(Some(tc)).await;
        } else {
            self.pass_on(&tc, &next_leader).await;
        }
        Ok(())
    }

    /// P1 (DESIGN.md §15.50): a TC that another member assembled, and that moved us to a round we do not lead, goes
    /// on to the leader of that round, with our entry proof (H6). A TC we assemble is sent to all; one we receive may
    /// have been sent to us and not to that leader, which would then stay behind while we time out on it with
    /// NR = 1. To the leader alone: its block carries the TC to the others. At most once per round, as a TC of a
    /// round we have left does not get here.
    async fn pass_on(&mut self, tc: &TC, to: &PublicKey) {
        let address = match self.committee().address(to) {
            Some(address) => address,
            None => return,
        };
        debug!("Passing {:?} on to {}", tc, to);
        let message = bincode::serialize(&ConsensusMessage::TC(tc.clone())).expect("Failed to serialize TC");
        self.network.send(address, Bytes::from(message)).await;
        if let Some(entry) = self.entry_message() {
            self.network.send(address, entry).await;
        }
    }

    /// Votes, timeouts and TCs of the current epoch are handled; those of a later epoch wait (their QC is
    /// processed first, it may move us there); those of an older epoch are dropped (H3), but for a TC of the epoch
    /// before that still moves us on (P3).
    async fn handle_message(&mut self, message: ConsensusMessage) -> ConsensusResult<()> {
        // Observed transactions carry no epoch.
        let message = match message {
            ConsensusMessage::Otx(otx) => return self.handle_otx(otx).await,
            message => message,
        };
        let epoch = epoch_of(&message);
        let mut author = None;
        if epoch > self.epochs.epoch() {
            // We do not know that epoch's table yet, but the members and their keys do not change between epochs,
            // so a message of a later epoch can at least be checked to come from a member. Nothing below acts on
            // it (asking for blocks, keeping it, verifying the certificates it carries) until then.
            author = signer_of(&message, self.committee());
            if author.is_none() {
                debug!("Dropping a message of later epoch {} not signed by a member", epoch);
                return Ok(());
            }
            let carried = match &message {
                ConsensusMessage::Timeout(timeout) => Some(timeout.high_qc.clone()),
                ConsensusMessage::TC(tc) => Some(tc.high_qc.clone()),
                _ => None,
            };
            if let Some(qc) = carried {
                self.catch_up(&qc).await;
                self.fetch_if_behind(epoch, &qc).await;
            }
        }
        // 1.13: a current-epoch message for a round implausibly far beyond ours. First catch up from the
        // certificate it carries (that is how a node that fell behind jumps forward; a faulty member cannot forge
        // one), then drop the message itself if it is still beyond the window, before it reaches the per-round
        // aggregator / accuser / detector / inclusion maps. A later epoch's messages are bounded instead by
        // Deferred; an earlier epoch's are dropped below.
        if epoch == self.epochs.epoch() && self.beyond_window(&message) {
            // Check the message's own signature (one check) before its certificate (2f+1), as for a message
            // within the window, so junk from a non-member stays cheap to drop.
            match &message {
                ConsensusMessage::Propose(block) if block.verify(self.committee()).is_ok() => {
                    self.catch_up(&block.qc.clone()).await
                }
                ConsensusMessage::Timeout(timeout) if timeout.verify(self.committee()).is_ok() => {
                    self.catch_up(&timeout.high_qc.clone()).await
                }
                _ => (),
            }
            if self.beyond_window(&message) {
                debug!("Dropping a message for a far-future round (we are at round {})", self.round);
                return Ok(());
            }
        }
        match message {
            ConsensusMessage::Propose(block) => self.handle_proposal(&block).await,
            m if epoch > self.epochs.epoch() => {
                // Votes of the next epoch can reach us before the block they vote for (which carries the
                // commit proof that moves us there), and that block may be lost: ask the voter for it.
                if let ConsensusMessage::Vote(vote) = &m {
                    if self.ask_now(&vote.hash) {
                        self.request_block(vote.hash.clone(), vote.author).await;
                    }
                }
                if let Some(author) = author {
                    self.defer(author, m);
                }
                Ok(())
            }
            // P3 (DESIGN.md §15.68): a TC of the epoch before ours, past its end, for a round we have not left. The
            // nodes that moved on in the old epoch entered their round on it; handle_tc counts it on both tables
            // (H5, verify_tc). Not once we hold a QC of our epoch: no valid TC of the old epoch reaches that far.
            ConsensusMessage::TC(tc)
                if epoch + 1 == self.epochs.epoch()
                    && tc.round >= self.round
                    && self.high_qc.epoch <= tc.epoch
                    && self.epochs.past_end_of(tc.epoch, tc.round) =>
            {
                self.handle_tc(tc).await
            }
            _ if epoch < self.epochs.epoch() => Ok(()),
            ConsensusMessage::Vote(vote) => self.handle_vote(&vote).await,
            ConsensusMessage::Timeout(timeout) => self.handle_timeout(&timeout).await,
            ConsensusMessage::TC(tc) => self.handle_tc(tc).await,
            ConsensusMessage::Attest(attestation) => self.handle_attestation(attestation).await,
            ConsensusMessage::QC(qc) => self.handle_qc(&qc).await,
            ConsensusMessage::Entry(qc) => self.handle_entry(&qc).await,
            _ => panic!("Unexpected protocol message"),
        }
    }

    fn log_result(result: ConsensusResult<()>) {
        match result {
            Ok(()) => (),
            Err(ConsensusError::StoreError(e)) => error!("{}", e),
            Err(ConsensusError::SerializationError(e)) => error!("Store corrupted. {}", e),
            Err(e) => warn!("{}", e),
        }
    }

    pub async fn run(&mut self) {
        // Upon booting, generate the very first block (if we are the leader).
        // Also, schedule a timer in case we don't hear from the leader.
        self.timer.reset();
        let restored = self.restore().await;
        if restored {
            let result = self.replay().await;
            Self::log_result(result);
        } else if self.name == leader(self.committee(), self.round) {
            self.generate_proposal(None).await;
        }

        // This is the main loop: it processes incoming blocks and votes,
        // and receive timeout notifications from our Timeout Manager.
        loop {
            let result = tokio::select! {
                Some(message) = self.rx_message.recv() => self.handle_message(message).await,
                Some(block) = self.rx_loopback.recv() => self.process_block(&block).await,
                () = &mut self.timer => self.local_timeout_round().await,
            };
            Self::log_result(result);

            // Messages of an epoch we just entered.
            while let Some(message) = self.replay.pop_front() {
                let result = self.handle_message(message).await;
                Self::log_result(result);
            }
        }
    }
}

fn epoch_of(message: &ConsensusMessage) -> u128 {
    match message {
        ConsensusMessage::Propose(block) => block.epoch,
        ConsensusMessage::Vote(vote) => vote.epoch,
        ConsensusMessage::Timeout(timeout) => timeout.epoch,
        ConsensusMessage::TC(tc) => tc.epoch,
        ConsensusMessage::Attest(attestation) => attestation.epoch,
        ConsensusMessage::QC(qc) | ConsensusMessage::Entry(qc) => qc.epoch,
        ConsensusMessage::SyncRequest(..) | ConsensusMessage::Otx(..) => 0,
    }
}

/// The member that signed a message of an epoch whose table we do not know yet, if the signature holds. The
/// signature is checked only once the signer is known to be a member, so junk from anyone else stays cheap. A TC
/// counts against its first signer, and all of its signers must be members.
fn signer_of(message: &ConsensusMessage, committee: &Committee) -> Option<PublicKey> {
    let member = |name: &PublicKey| committee.address(name).is_some();
    let author = match message {
        ConsensusMessage::Propose(block) => block.author,
        ConsensusMessage::Vote(vote) => vote.author,
        ConsensusMessage::Timeout(timeout) => timeout.author,
        ConsensusMessage::Attest(attestation) => attestation.author,
        ConsensusMessage::TC(tc) if tc.votes.iter().all(|(name, ..)| member(name)) => tc.votes.first()?.0,
        _ => return None,
    };
    if !member(&author) {
        return None;
    }
    let signed = match message {
        ConsensusMessage::Propose(block) => block.signature.verify(&block.digest(), &block.author).is_ok(),
        ConsensusMessage::Vote(vote) => vote.signature.verify(&vote.digest(), &vote.author).is_ok(),
        ConsensusMessage::Timeout(timeout) => SignedTimeout::from(timeout).verify().is_ok(),
        ConsensusMessage::Attest(attestation) => attestation.signature.verify(&attestation.digest(), &author).is_ok(),
        ConsensusMessage::TC(tc) => tc.check_signatures().is_ok(),
        _ => false,
    };
    signed.then(|| author)
}

/// When a round advance is far enough past the previous cleanup (`last`) to run the round-based cleanup again,
/// the floor to clean to -- the start of the detection window. None until a full window has passed, so the
/// cleanup runs about once per DETECT_WINDOW rounds rather than on every advance.
fn periodic_cleanup_floor(round: Round, last: Round) -> Option<Round> {
    match round >= last.saturating_add(DETECT_WINDOW) {
        true => Some(round.saturating_sub(DETECT_WINDOW)),
        false => None,
    }
}

/// The round a consensus message is about, for the acceptance-window check (None for messages that carry no
/// round, which are never dropped by it).
fn round_of(message: &ConsensusMessage) -> Option<Round> {
    match message {
        ConsensusMessage::Propose(block) => Some(block.round),
        ConsensusMessage::Vote(vote) => Some(vote.round),
        ConsensusMessage::Timeout(timeout) => Some(timeout.round),
        ConsensusMessage::TC(tc) => Some(tc.round),
        ConsensusMessage::Attest(attestation) => Some(attestation.round),
        ConsensusMessage::QC(qc) | ConsensusMessage::Entry(qc) => Some(qc.round),
        ConsensusMessage::SyncRequest(..) | ConsensusMessage::Otx(..) => None,
    }
}
