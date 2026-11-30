use crate::config::{Committee, EpochNumber};
use crate::consensus::Round;
use crate::epoch::{EpochConfig, Epochs};
use crate::messages::{table_digest, Accusation, Attestation, Block, Evidence, OmitProof, Otx, Timeout, Vote, QC, TC};
use bytes::Bytes;
use crypto::Hash as _;
use crypto::{generate_keypair, Digest, PublicKey, SecretKey, Signature};
use futures::sink::SinkExt as _;
use futures::stream::StreamExt as _;
use rand::rngs::StdRng;
use rand::SeedableRng as _;
use std::net::SocketAddr;
use tokio::net::TcpListener;
use tokio::task::JoinHandle;
use tokio_util::codec::{Framed, LengthDelimitedCodec};

// Epoch of the fixture committee.
pub const EPOCH: EpochNumber = 100;

// The epoch configuration of the core tests (no caps; `length` rounds per epoch, 0 for a single epoch).
pub fn test_epoch_config(length: Round) -> EpochConfig {
    EpochConfig {
        length,
        reference_length: 0,
        entity_cap_ppm: 1_000_000,
        class_cap_ppm: 1_000_000,
        l_max_ppm: 100_000,
        governance_malicious: false,
        leader_rule: Default::default(),
        g2_threshold: 0,
        g2_window: 0,
        g2_no_reputation: false,
        aptos_failure_percent: 0,
        no_proof_holder: false,
    }
}

// E2: the digest of the fixture committee's weight table in its first epochs, which the fixture blocks name.
pub fn table() -> Digest {
    table_digest(Epochs::new(&committee(), test_epoch_config(0)).current())
}

// The digest of the fixture committee's weight table of `epoch`: the stakes of the first table under that epoch's
// number (nothing on the ledgers of these tests changes the stakes).
pub fn table_at(epoch: EpochNumber) -> Digest {
    let first = Epochs::new(&committee(), test_epoch_config(0)).current().clone();
    table_digest(&Committee { epoch, ..first })
}

// An observed transaction of owner `owner`, signed by it; `tag` tells apart two with the same nonce.
pub fn signed_otx(owner: u8, nonce: u64, tag: u8) -> Otx {
    let (name, secret) = generate_keypair(&mut StdRng::from_seed([owner + 1; 32]));
    Otx::new_from_key(name, nonce, [tag; 32], &secret)
}

// The same without a signature, for what does not check it. The account of owner `n` is divisible by 4 if `n` is.
pub fn unsigned_otx(owner: u8, nonce: u64, tag: u8) -> Otx {
    Otx { owner: PublicKey([owner; 32]), nonce, data: [tag; 32], signature: Signature::default() }
}

// Fixture.
pub fn keys() -> Vec<(PublicKey, SecretKey)> {
    let mut rng = StdRng::from_seed([0; 32]);
    (0..4).map(|_| generate_keypair(&mut rng)).collect()
}

// Fixture.
pub fn committee() -> Committee {
    Committee::new(
        keys()
            .into_iter()
            .enumerate()
            .map(|(i, (name, _))| {
                let address = format!("127.0.0.1:{}", i).parse().unwrap();
                let stake = 1;
                (name, stake, address)
            })
            .collect(),
        EPOCH,
    )
}

// Fixture.
pub fn committee_with_base_port(base_port: u16) -> Committee {
    let mut committee = committee();
    for authority in committee.authorities.values_mut() {
        let port = authority.address.port();
        authority.address.set_port(base_port + port);
    }
    committee
}

impl Block {
    pub fn new_from_key(
        qc: QC,
        author: PublicKey,
        round: Round,
        payload: Vec<Digest>,
        secret: &SecretKey,
    ) -> Self {
        Self::new_from_key_with_tc(qc, None, author, round, payload, secret)
    }

    pub fn new_from_key_with_tc(
        qc: QC,
        tc: Option<TC>,
        author: PublicKey,
        round: Round,
        payload: Vec<Digest>,
        secret: &SecretKey,
    ) -> Self {
        Self::new_from_key_full(qc, tc, Vec::new(), Vec::new(), Vec::new(), author, round, payload, secret)
    }

    pub fn new_from_key_with_accusations(
        qc: QC,
        accusations: Vec<Accusation>,
        author: PublicKey,
        round: Round,
        secret: &SecretKey,
    ) -> Self {
        Self::new_from_key_full(qc, None, accusations, Vec::new(), Vec::new(), author, round, Vec::new(), secret)
    }

    #[allow(clippy::too_many_arguments)]
    pub fn new_from_key_full(
        qc: QC,
        tc: Option<TC>,
        accusations: Vec<Accusation>,
        otxs: Vec<Otx>,
        omissions: Vec<OmitProof>,
        author: PublicKey,
        round: Round,
        payload: Vec<Digest>,
        secret: &SecretKey,
    ) -> Self {
        let block = Block {
            qc,
            tc,
            accusations,
            otxs,
            omissions,
            evidence: Vec::new(),
            author,
            round,
            epoch: EPOCH,
            table: table(),
            // Before the end of its epoch a block names no next table (the table chain, DESIGN.md §15.43).
            next_table: Digest::default(),
            start: 0,
            payload,
            signature: Signature::default(),
        };
        let signature = Signature::new(&block.digest(), secret);
        Self { signature, ..block }
    }
}

impl PartialEq for Block {
    fn eq(&self, other: &Self) -> bool {
        self.digest() == other.digest()
    }
}

impl Vote {
    pub fn new_from_key(hash: Digest, round: Round, author: PublicKey, secret: &SecretKey) -> Self {
        let vote = Self {
            hash,
            round,
            epoch: EPOCH,
            author,
            signature: Signature::default(),
        };
        let signature = Signature::new(&vote.digest(), &secret);
        Self { signature, ..vote }
    }
}

impl PartialEq for Vote {
    fn eq(&self, other: &Self) -> bool {
        self.digest() == other.digest()
    }
}

impl Timeout {
    pub fn new_from_key(
        high_qc: QC,
        round: Round,
        nr: bool,
        author: PublicKey,
        secret: &SecretKey,
    ) -> Self {
        let timeout = Self {
            high_qc,
            round,
            epoch: EPOCH,
            nr,
            author,
            signature: Signature::default(),
        };
        let signature = Signature::new(&timeout.digest(), &secret);
        Self {
            signature,
            ..timeout
        }
    }
}

impl PartialEq for Timeout {
    fn eq(&self, other: &Self) -> bool {
        self.digest() == other.digest()
    }
}

// Fixture.
pub fn block() -> Block {
    let (public_key, secret_key) = keys().pop().unwrap();
    Block::new_from_key(QC::genesis(), public_key, 1, Vec::new(), &secret_key)
}

// Fixture.
pub fn vote() -> Vote {
    let (public_key, secret_key) = keys().pop().unwrap();
    Vote::new_from_key(block().digest(), 1, public_key, &secret_key)
}

// Fixture.
pub fn qc() -> QC {
    let qc = QC {
        hash: Digest::default(),
        round: 1,
        epoch: EPOCH,
        votes: Vec::new(),
    };
    let digest = qc.digest();
    let mut keys = keys();
    let votes: Vec<_> = (0..3)
        .map(|_| {
            let (public_key, secret_key) = keys.pop().unwrap();
            (public_key, Signature::new(&digest, &secret_key))
        })
        .collect();
    QC { votes, ..qc }
}

// Fixture.
pub fn chain(leaders: Vec<(PublicKey, SecretKey)>) -> Vec<Block> {
    let mut latest_qc = QC::genesis();
    leaders
        .iter()
        .enumerate()
        .map(|(i, key)| {
            // Make a block.
            let (public_key, secret_key) = key;
            let block = Block::new_from_key(
                latest_qc.clone(),
                *public_key,
                1 + i as Round,
                Vec::new(),
                secret_key,
            );

            // Make a qc for that block (it will be used for the next block).
            let qc = QC {
                hash: block.digest(),
                round: block.round,
                epoch: EPOCH,
                votes: Vec::new(),
            };
            let digest = qc.digest();
            let votes: Vec<_> = keys()
                .iter()
                .map(|(public_key, secret_key)| (*public_key, Signature::new(&digest, secret_key)))
                .collect();
            latest_qc = QC { votes, ..qc };

            // Return the block.
            block
        })
        .collect()
}

// Fixture
pub fn listener(address: SocketAddr, expected: Option<Bytes>) -> JoinHandle<()> {
    tokio::spawn(async move {
        let listener = TcpListener::bind(&address).await.unwrap();
        let (socket, _) = listener.accept().await.unwrap();
        let transport = Framed::new(socket, LengthDelimitedCodec::new());
        let (mut writer, mut reader) = transport.split();
        match reader.next().await {
            Some(Ok(received)) => {
                writer.send(Bytes::from("Ack")).await.unwrap();
                if let Some(expected) = expected {
                    assert_eq!(received.freeze(), expected);
                }
            }
            _ => panic!("Failed to receive network message"),
        }
    })
}

impl Block {
    pub fn new_from_key_evidence(
        qc: QC,
        evidence: Vec<Evidence>,
        author: PublicKey,
        round: Round,
        secret: &SecretKey,
    ) -> Self {
        let block = Self { evidence, ..Block::new_from_key(qc, author, round, Vec::new(), secret) };
        let signature = Signature::new(&block.digest(), secret);
        Self { signature, ..block }
    }
}

impl Attestation {
    pub fn new_from_key(round: Round, otxs: Vec<Digest>, author: PublicKey, secret: &SecretKey) -> Self {
        let attestation = Self {
            round,
            epoch: EPOCH,
            otxs,
            author,
            signature: Signature::default(),
        };
        let signature = Signature::new(&attestation.digest(), secret);
        Self { signature, ..attestation }
    }
}
