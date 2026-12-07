use crate::config::{Committee, Parameters};
use crate::core::{Core, Faults};
use crate::epoch::{EpochConfig, REFERENCE_EPOCH_LENGTH};
use crate::error::ConsensusError;
use crate::helper::Helper;
use crate::mempool::MempoolDriver;
use crate::inclusion::Inclusion;
use crate::messages::{Attestation, Block, Otx, Timeout, Vote, QC, TC};
use crate::proposer::Proposer;
use crate::synchronizer::Synchronizer;
use async_trait::async_trait;
use bytes::Bytes;
use crypto::{Digest, PublicKey, SignatureService};
use futures::SinkExt as _;
use log::info;
use mempool::ConsensusMempoolMessage;
use network::{MessageHandler, Receiver as NetworkReceiver, Writer};
use serde::{Deserialize, Serialize};
use std::error::Error;
use std::time::Duration;
use store::Store;
use tokio::sync::mpsc::{channel, Receiver, Sender};

#[cfg(test)]
#[path = "tests/consensus_tests.rs"]
pub mod consensus_tests;

/// The default channel capacity for each channel of the consensus.
pub const CHANNEL_CAPACITY: usize = 1_000;

/// The consensus round number.
pub type Round = u64;

#[derive(Serialize, Deserialize, Debug)]
pub enum ConsensusMessage {
    Propose(Block),
    Vote(Vote),
    Timeout(Timeout),
    TC(TC),
    SyncRequest(Digest, PublicKey),
    /// G2 inclusion attestations (DESIGN.md §12.4).
    Otx(Otx),
    Attest(Attestation),
    /// Experiment switch (DESIGN.md §15.44): with votes to all members, the QC a member assembled, sent to the
    /// leader of the next round.
    QC(QC),
    /// H6 (DESIGN.md §15.48): the commit proof by which the sender entered its epoch. It goes out with every
    /// timeout and TC of the sender, so that a node still in the epoch before can enter on it.
    Entry(QC),
}

pub struct Consensus;

impl Consensus {
    #[allow(clippy::too_many_arguments)]
    pub fn spawn(
        name: PublicKey,
        committee: Committee,
        parameters: Parameters,
        signature_service: SignatureService,
        store: Store,
        rx_mempool: Receiver<Digest>,
        tx_mempool: Sender<ConsensusMempoolMessage>,
        tx_commit: Sender<Block>,
    ) {
        // NOTE: This log entry is used to compute performance.
        parameters.log();
        crypto::remember_verified(parameters.verified_cache);

        let (tx_consensus, rx_consensus) = channel(CHANNEL_CAPACITY);
        let (tx_loopback, rx_loopback) = channel(CHANNEL_CAPACITY);
        let (tx_proposer, rx_proposer) = channel(CHANNEL_CAPACITY);
        let (tx_helper, rx_helper) = channel(CHANNEL_CAPACITY);

        // Spawn the network receiver.
        let mut address = committee
            .address(&name)
            .expect("Our public key is not in the committee");
        address.set_ip("0.0.0.0".parse().unwrap());
        NetworkReceiver::spawn(
            address,
            /* handler */
            ConsensusReceiverHandler {
                tx_consensus,
                tx_helper,
            },
        );
        info!(
            "Node {} listening to consensus messages on {}",
            name, address
        );

        // Make the mempool driver.
        let mempool_driver = MempoolDriver::new(store.clone(), tx_mempool, tx_loopback.clone());

        // Make the synchronizer.
        let synchronizer = Synchronizer::new(
            name,
            committee.clone(),
            store.clone(),
            tx_loopback.clone(),
            parameters.sync_retry_delay,
        );

        // Spawn the consensus core.
        crate::messages::set_tc_outside_block(parameters.tc_outside_block);
        crate::core::set_frame_targets(parameters.frame_targets.clone());
        let epoch_config = epoch_config(&parameters);
        Core::spawn(
            name,
            committee.clone(),
            epoch_config,
            Inclusion::new(Duration::from_millis(parameters.attest_guard), parameters.censor),
            Faults {
                equivocate: parameters.equivocate,
                lie_nr: parameters.lie_nr,
                invalid_block: parameters.invalid_block,
                regress: parameters.regress,
                frame: parameters.frame,
                silent: parameters.silent,
                fill_suffix: parameters.fill_suffix,
                withhold_proof: parameters.withhold_proof,
                vote_from: parameters.fork_vote_from,
                vote_until: parameters.fork_vote_until,
                tc_outside_block: parameters.tc_outside_block,
                no_sync: parameters.no_sync,
                no_h2: parameters.no_h2,
                no_h5: parameters.no_h5,
                broadcast_votes: parameters.broadcast_votes,
                forward_qc: parameters.forward_qc,
                no_proof_holder: parameters.no_proof_holder,
                refetch: parameters.refetch,
                ask_once: parameters.ask_once,
            },
            signature_service.clone(),
            store.clone(),
            mempool_driver,
            synchronizer,
            parameters.timeout_delay,
            /* rx_message */ rx_consensus,
            rx_loopback,
            tx_proposer,
            tx_commit,
        );

        // Spawn the block proposer.
        Proposer::spawn(
            name,
            committee.clone(),
            signature_service,
            rx_mempool,
            /* rx_message */ rx_proposer,
            tx_loopback,
        );

        // Spawn the helper module.
        Helper::spawn(committee, store, /* rx_requests */ rx_helper);
    }
}

/// Defines how the network receiver handles incoming primary messages.
#[derive(Clone)]
struct ConsensusReceiverHandler {
    tx_consensus: Sender<ConsensusMessage>,
    tx_helper: Sender<(Digest, PublicKey)>,
}

#[async_trait]
impl MessageHandler for ConsensusReceiverHandler {
    async fn dispatch(&self, writer: &mut Writer, serialized: Bytes) -> Result<(), Box<dyn Error>> {
        // Deserialize and parse the message.
        match bincode::deserialize(&serialized).map_err(ConsensusError::SerializationError)? {
            ConsensusMessage::SyncRequest(missing, origin) => self
                .tx_helper
                .send((missing, origin))
                .await
                .expect("Failed to send consensus message"),
            message @ ConsensusMessage::Propose(..) => {
                // Reply with an ACK.
                let _ = writer.send(Bytes::from("Ack")).await;

                // Pass the message to the consensus core.
                self.tx_consensus
                    .send(message)
                    .await
                    .expect("Failed to consensus message")
            }
            message => self
                .tx_consensus
                .send(message)
                .await
                .expect("Failed to consensus message"),
        }
        Ok(())
    }
}

/// The epoch configuration the parameters give (also used by the offline forensics, DESIGN.md §15.15).
pub(crate) fn epoch_config(parameters: &Parameters) -> EpochConfig {
    EpochConfig {
        length: parameters.epoch_length,
        reference_length: REFERENCE_EPOCH_LENGTH,
        entity_cap_ppm: parameters.entity_cap_ppm,
        class_cap_ppm: parameters.class_cap_ppm,
        l_max_ppm: parameters.l_max_ppm,
        governance_malicious: parameters.governance_malicious,
        leader_rule: parameters.leader_rule,
        g2_threshold: parameters.g2_threshold,
        g2_window: parameters.g2_window,
        g2_no_reputation: parameters.g2_no_reputation,
        aptos_failure_percent: parameters.aptos_failure_percent,
        no_proof_holder: parameters.no_proof_holder,
    }
}
