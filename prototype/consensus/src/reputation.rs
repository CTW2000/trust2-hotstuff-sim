//! G2 on the ledger (prototype/DESIGN.md §12): AT accusations feed a CUSUM per leader; a conviction excludes
//! the leader from leading (exclusion cap on base weight; a conviction without room is discarded, §15.31) and lowers its reputation
//! r within the budget B_rep. The rules and parameters are those of the simulator (sim2/schedule.py
//! `CusumExclusion` with AT evidence, expiry by round and queue=False, sim2/ttru.py `TtruWeights`); the test vectors in
//! tests/g2_vectors.json come from them (prototype/scripts/gen_g2_vectors.py).
//!
//! The state only changes at an epoch change, from the accusations committed up to the terminal block, so
//! every node derives the same reputations, exclusions and leader schedule. Integers only: the CUSUM counts
//! in millionths, r in ppm, weights in fixed point.

use crate::config::EpochNumber;
use crate::consensus::Round;
use crate::ttru::{self, ONE, PPM};
use std::collections::BTreeMap;

#[cfg(test)]
#[path = "tests/reputation_tests.rs"]
pub mod reputation_tests;

#[derive(Clone, Copy, Debug)]
pub struct G2Config {
    /// Facts of rounds <= (terminal round + 1 - lag) are processed at an epoch change.
    pub lag: Round,
    /// CUSUM increments in millionths: ln(q/ρ̄) on an accusation, ln((1-q)/(1-ρ̄)) otherwise; threshold ln γ.
    pub up: i64,
    pub down: i64,
    pub threshold: i64,
    /// An exclusion lasts this many rounds.
    pub exclusion: Round,
    /// At most this much base weight is excluded at once (fixed point); a conviction without room is discarded.
    pub cap: u128,
    pub r_min_ppm: u64,
    pub step_ppm: u64,
    pub recover_ppm: u64,
    /// Reputation budget: at most this much base weight is cut (fixed point).
    pub b_rep: u128,
    /// Experiment switch (DESIGN.md §15.49; 0: off, the protocol): after an adverse fact against a leader is
    /// counted, its leads in the next `window` rounds are not observed at all, so that a run of failures within the
    /// window (a node that stalls for a few seconds and is drawn to lead several times) is one episode.
    pub window: Round,
}

impl Default for G2Config {
    /// The recommended protocol (SPEC.md §5; γ = 300 since DESIGN.md §15.46): q = 0.5, ρ̄ = 0.1, γ = 300, D = 500,
    /// cap 0.5, r_min = 0.7, step 0.1, recovery 0.02, B_rep = 0.10, lag 10. A run of bad facts convicts after
    /// 4 leads: ln 300 = 5.70 lies between 3 ln 5 = 4.83 and 4 ln 5 = 6.44. γ was 10⁴ (6 leads) until the
    /// threshold sweep of 2026-11-04 (DESIGN.md §15.13) and 10² (3 leads) until 2026-11-22 (§15.46): three failed
    /// leads in a row also happen to an honest node whose own messages stall for a few seconds. Convictions
    /// beyond the cap queued (FIFO, dropped after 500 rounds) until §15.31.
    fn default() -> Self {
        Self {
            lag: 10,
            up: 1_609_438,         // ln 5
            down: -587_787,        // ln(5/9)
            threshold: 5_703_782,  // ln 300
            exclusion: 500,
            cap: ONE / 2,
            r_min_ppm: 700_000,
            step_ppm: 100_000,
            recover_ppm: 20_000,
            b_rep: ONE / 10,
            window: 0,
        }
    }
}

/// What the leader rule did, as in the simulator's rule log.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Event {
    Exclude(usize, Round),
    Release(usize, Round),
    /// A conviction without room under the exclusion cap, discarded: the statistic starts over.
    Full(usize, Round),
}

pub struct Reputation {
    config: G2Config,
    /// CapNorm of the base weights (fixed point), by member index.
    base: Vec<u128>,
    cusum: Vec<i64>,
    /// The highest value each statistic has reached (before a conviction resets it); for the experiments only.
    peak: Vec<i64>,
    excluded: Vec<bool>,
    until: Vec<Round>,
    /// With `G2Config::window`: the leads of a member before this round are within its last counted episode.
    quiet_until: Vec<Round>,
    /// Rounds up to here have been processed.
    done: Round,
    r_ppm: Vec<u64>,
    /// Accusations found on the ledger and not processed yet: round -> epoch of the accusation.
    accused: BTreeMap<Round, EpochNumber>,
    log: Vec<Event>,
}

impl Reputation {
    pub fn new(base: Vec<u128>, config: G2Config) -> Self {
        let n = base.len();
        Self {
            config,
            base,
            cusum: vec![0; n],
            peak: vec![0; n],
            excluded: vec![false; n],
            until: vec![0; n],
            quiet_until: vec![0; n],
            done: 0,
            r_ppm: vec![PPM as u64; n],
            accused: BTreeMap::new(),
            log: Vec::new(),
        }
    }

    pub fn config(&self) -> &G2Config {
        &self.config
    }

    /// Rounds up to here are processed; later accusations of them are ignored.
    pub fn done(&self) -> Round {
        self.done
    }

    pub fn r_ppm(&self) -> &[u64] {
        &self.r_ppm
    }

    /// The highest value each statistic has reached so far, in millionths (experiments: the margin to the threshold).
    pub fn peak(&self) -> &[i64] {
        &self.peak
    }

    /// Members barred from leading.
    pub fn excluded(&self) -> &[bool] {
        &self.excluded
    }

    /// Bad facts recorded and not processed yet: round -> epoch.
    pub fn facts(&self) -> &BTreeMap<Round, EpochNumber> {
        &self.accused
    }

    /// The CUSUM statistic of each entity, in millionths (the ledger replay vectors check it).
    pub fn cusum(&self) -> &[i64] {
        &self.cusum
    }

    /// The events of the latest epoch change (`advance`).
    pub fn events(&self) -> &[Event] {
        &self.log
    }

    /// An accusation of `round` (made with the table of `epoch`) found on the ledger. The first one counts;
    /// accusations of rounds already processed come too late and are ignored.
    pub fn record(&mut self, round: Round, epoch: EpochNumber) {
        if round > self.done {
            self.accused.entry(round).or_insert(epoch);
        }
    }

    /// Forget the facts of rounds before `round`: in a single-epoch run no epoch change processes them.
    pub fn forget_before(&mut self, round: Round) {
        self.accused = self.accused.split_off(&round);
    }

    /// Epoch change: process the rounds up to `horizon` in order, then update the reputations. `leader_of`
    /// gives the member that led a round (given the epoch of its accusation, if any), or None if unknown.
    /// Returns the events of this epoch change.
    pub fn advance<F>(&mut self, horizon: Round, leader_of: F) -> &[Event]
    where
        F: Fn(Round, Option<EpochNumber>) -> Option<usize>,
    {
        self.log.clear();
        let mut convicted = vec![false; self.base.len()];
        for u in self.done + 1..=horizon {
            if u < 1 {
                continue;
            }
            self.step(u, &leader_of);
        }
        self.done = self.done.max(horizon);
        self.accused = self.accused.split_off(&(self.done + 1));
        for event in &self.log {
            if let Event::Exclude(k, _) = event {
                convicted[*k] = true;
            }
        }

        // TtruWeights: a conviction lowers r; r stays put during the exclusion and recovers otherwise.
        let c = &self.config;
        for (k, r) in self.r_ppm.iter_mut().enumerate() {
            *r = if convicted[k] {
                r.saturating_sub(c.step_ppm).max(c.r_min_ppm)
            } else if self.excluded[k] {
                *r
            } else {
                (*r + c.recover_ppm).min(PPM as u64)
            };
        }
        &self.log
    }

    /// One round of CusumExclusion._advance (expiry by round).
    fn step<F>(&mut self, u: Round, leader_of: &F)
    where
        F: Fn(Round, Option<EpochNumber>) -> Option<usize>,
    {
        for k in 0..self.base.len() {
            if self.excluded[k] && self.until[k] <= u {
                self.excluded[k] = false;
                self.log.push(Event::Release(k, u));
            }
        }

        let accusation = self.accused.get(&u).copied();
        let leader = match leader_of(u, accusation) {
            Some(k) if !self.excluded[k] => k,
            _ => return,
        };
        if self.config.window > 0 {
            if u < self.quiet_until[leader] {
                return;
            }
            if accusation.is_some() {
                self.quiet_until[leader] = u + self.config.window;
            }
        }
        let increment = match accusation {
            Some(_) => self.config.up,
            None => self.config.down,
        };
        self.cusum[leader] = (self.cusum[leader] + increment).max(0);
        self.peak[leader] = self.peak[leader].max(self.cusum[leader]);
        if self.cusum[leader] >= self.config.threshold {
            self.convict(leader, u);
        }
    }

    fn room(&self, k: usize) -> bool {
        let excluded: u128 = (0..self.base.len())
            .filter(|i| self.excluded[*i])
            .map(|i| self.base[i])
            .sum();
        excluded + self.base[k] <= self.config.cap
    }

    /// Exclude if the cap leaves room; otherwise discard the conviction (DESIGN.md §15.31). A leader that keeps
    /// failing is convicted again once there is room, a few leads later; a framed one is not excluded late.
    fn convict(&mut self, k: usize, u: Round) {
        if self.room(k) {
            self.exclude(k, u);
        } else {
            self.cusum[k] = 0;
            self.log.push(Event::Full(k, u));
        }
    }

    fn exclude(&mut self, k: usize, u: Round) {
        self.excluded[k] = true;
        self.until[k] = u + self.config.exclusion;
        self.cusum[k] = 0;
        self.log.push(Event::Exclude(k, u));
    }

    /// Integer stakes of the next table: T = base · r · z within the budget (`ttru::table`).
    pub fn stakes(&self, z: &[bool]) -> Vec<u64> {
        self.stakes_on(&self.base, z)
    }

    /// The same on other base shares (G1 recomputes them when it evicts a fork culprit).
    pub fn stakes_on(&self, base: &[u128], z: &[bool]) -> Vec<u64> {
        ttru::table(base, &self.r_ppm, z, self.config.b_rep)
    }
}
