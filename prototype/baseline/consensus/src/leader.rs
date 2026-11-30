use crate::config::Committee;
use crate::consensus::Round;
use crypto::PublicKey;
use ed25519_dalek::{Digest as _, Sha512};
use std::convert::TryInto as _;

pub type LeaderElector = RRLeaderElector;

pub struct RRLeaderElector {
    committee: Committee,
    drawn: bool,
}

impl RRLeaderElector {
    pub fn new(committee: Committee) -> Self {
        Self { committee, drawn: false }
    }

    /// Comparison (prototype/DESIGN.md §15.63): the leader of a round is drawn by a hash of the round, uniformly
    /// over the members, as the Trust 2.0 prototype draws it at equal weights, instead of taken in turn. With few
    /// members in few regions the order of a rotation decides how long a round takes; a draw has no order.
    pub fn drawn(committee: Committee) -> Self {
        Self { committee, drawn: true }
    }

    pub fn get_leader(&self, round: Round) -> PublicKey {
        let mut keys: Vec<_> = self.committee.authorities.keys().cloned().collect();
        keys.sort();
        let index = match self.drawn {
            true => ((draw(round) as u128 * keys.len() as u128) >> 64) as usize,
            false => round as usize % self.committee.size(),
        };
        keys[index]
    }
}

/// The first 8 bytes, little endian, of SHA-512(0 as 16 bytes || round as 8 bytes LE): the draw of the Trust 2.0
/// prototype (consensus/src/leader.rs) with the epoch number at 0.
fn draw(round: Round) -> u64 {
    let mut hasher = Sha512::new();
    hasher.update(0u128.to_le_bytes());
    hasher.update(round.to_le_bytes());
    u64::from_le_bytes(hasher.finalize()[..8].try_into().expect("a SHA-512 digest has 64 bytes"))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::common::committee;
    use std::collections::HashMap;

    #[test]
    fn leaders_in_turn_and_drawn() {
        let mut keys: Vec<_> = committee().authorities.keys().cloned().collect();
        keys.sort();
        let n = keys.len();

        // In turn, as upstream.
        let in_turn = RRLeaderElector::new(committee());
        assert!((0..40u64).all(|round| in_turn.get_leader(round) == keys[round as usize % n]));

        // Drawn: the same for every node, every member about as often as the others, and not in turn.
        let drawn = RRLeaderElector::drawn(committee());
        let mut count: HashMap<PublicKey, usize> = HashMap::new();
        for round in 0..4_000u64 {
            assert_eq!(drawn.get_leader(round), RRLeaderElector::drawn(committee()).get_leader(round));
            *count.entry(drawn.get_leader(round)).or_default() += 1;
        }
        assert_eq!(count.len(), n);
        assert!(count.values().all(|c| *c > 4_000 / n * 9 / 10 && *c < 4_000 / n * 11 / 10), "{:?}", count.values());
        assert!((0..40u64).any(|round| drawn.get_leader(round) != in_turn.get_leader(round)));
    }
}
