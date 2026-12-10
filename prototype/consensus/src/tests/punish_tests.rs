use super::*;
use crate::ttru::from_ppm;
use serde::Deserialize;

#[derive(Deserialize)]
struct Epoch {
    z: Vec<bool>,
    bars: Vec<bool>,
    base: Vec<f64>,
    queue: Vec<usize>,
    events: Vec<(String, usize, EpochNumber)>,
}

#[derive(Deserialize)]
struct Case {
    name: String,
    certified: Vec<bool>,
    weights: Vec<u64>,
    cap_ppm: u64,
    u_max_ppm: u64,
    script: Vec<(usize, String, EpochNumber, EpochNumber, bool, bool)>,
    epochs: Vec<Epoch>,
}

fn cases() -> Vec<Case> {
    serde_json::from_str(include_str!("g1_vectors.json")).expect("bad test vectors")
}

fn event(e: &(String, usize, EpochNumber)) -> G1Event {
    let (what, i, k) = (e.0.as_str(), e.1, e.2);
    match what {
        "L1" | "L2" | "L3" | "L4" => G1Event::Level(what[1..].parse().unwrap(), i, k),
        "queue" => G1Event::Queue(i, k),
        "suspend" => G1Event::Suspend(i, k),
        "release" => G1Event::Release(i, k),
        "evict" => G1Event::Evict(i, k),
        "downgrade" => G1Event::Downgrade(i, k),
        x => panic!("unknown event {}", x),
    }
}

/// Replays each simulator run: the same evidence, one table per epoch; every event, z, bar, queue and base
/// share must match.
#[test]
fn graded_punishment_matches_the_simulator() {
    for case in cases() {
        let classes: Vec<Class> = case
            .certified
            .iter()
            .map(|c| if *c { Class::Licensed } else { Class::Uncertified })
            .collect();
        let (cap, u_max) = (from_ppm(case.cap_ppm), from_ppm(case.u_max_ppm));
        let mut punishment = Punishment::new(classes, case.weights.clone(), cap, u_max, PunishConfig::default());
        for (i, kind, es, ec, malicious, fork) in &case.script {
            let kind = if kind == "live" { Kind::Liveness } else { Kind::Safety };
            punishment.record(*i, kind, *es, *ec, *malicious, *fork);
        }
        for (index, epoch) in case.epochs.iter().enumerate() {
            let k = index as EpochNumber + 1;
            let events = punishment.update(k).to_vec();
            let expected: Vec<G1Event> = epoch.events.iter().map(event).collect();
            assert_eq!(events, expected, "{} epoch {}: events", case.name, k);
            assert_eq!(punishment.z(), epoch.z, "{} epoch {}: z", case.name, k);
            assert_eq!(punishment.bars(), epoch.bars, "{} epoch {}: bars", case.name, k);
            assert_eq!(punishment.queue(), epoch.queue, "{} epoch {}: queue", case.name, k);
            for (i, (got, want)) in punishment.base().iter().zip(&epoch.base).enumerate() {
                let got = *got as f64 / ONE as f64;
                assert!((got - want).abs() < 1e-9, "{} epoch {} entity {}: base {} vs {}", case.name, k, i, got, want);
            }
        }
    }
}

#[test]
fn suspended_share_never_exceeds_l_max() {
    for case in cases() {
        let classes: Vec<Class> = case
            .certified
            .iter()
            .map(|c| if *c { Class::Licensed } else { Class::Uncertified })
            .collect();
        let (cap, u_max) = (from_ppm(case.cap_ppm), from_ppm(case.u_max_ppm));
        let mut punishment = Punishment::new(classes, case.weights.clone(), cap, u_max, PunishConfig::default());
        for (i, kind, es, ec, malicious, fork) in &case.script {
            let kind = if kind == "live" { Kind::Liveness } else { Kind::Safety };
            punishment.record(*i, kind, *es, *ec, *malicious, *fork);
        }
        for k in 1..=case.epochs.len() as EpochNumber {
            punishment.update(k);
            assert!(punishment.suspended_share(k) <= punishment.config.l_max, "{} epoch {}", case.name, k);
        }
    }
}

#[test]
fn evicted_share_counts_against_l_max() {
    // Paper §4.1: the share of an entity evicted without a fork stays counted against L_max until governance
    // recomputes CapNorm. Ten equal members (0.1 each, L_max 0.1): members 0-3 sign conflicting messages with
    // malicious intent in one window (c = 0.4 > 1/3, L4, evicted by governance at epoch 4 without a fork). An L2
    // offence of member 5 outside their chain window (so not correlated with them) then waits in the queue instead
    // of suspending a further 0.1 of the base weight.
    let (classes, weights) = (vec![Class::Licensed; 10], vec![1; 10]);
    let mut punishment = Punishment::new(classes, weights, from_ppm(100_000), ONE, PunishConfig::default());
    for i in 0..4 {
        punishment.record(i, Kind::Safety, 1, 1, true, false);
    }
    for k in 2..=4 {
        punishment.update(k);
    }
    assert!((0..4).all(|i| punishment.evicted[i] && punishment.base()[i] == 0));
    assert_eq!(punishment.held_share(), 4 * from_ppm(100_000));
    for k in 5..=40 {
        punishment.update(k);
    }
    punishment.record(5, Kind::Safety, 40, 40, false, false);
    let events = punishment.update(41).to_vec();
    assert!(events.contains(&G1Event::Level(2, 5, 41)), "{:?}", events);
    assert_eq!(punishment.queue(), vec![5]);
    assert!(punishment.z()[5]);
}

#[test]
fn repeats_count_only_within_the_lookback() {
    // 5.6: a repeat raises the level only if the earlier offence went on chain within the last `lookback` (64) epochs.
    // The vectors stop before that window is ever crossed. A second liveness offence 10 epochs after the first is
    // L2; one 70 epochs after it is L1 again.
    let levels = |gap: EpochNumber| -> Vec<u8> {
        let (classes, weights) = (vec![Class::Licensed; 4], vec![1; 4]);
        let (cap, u_max) = (from_ppm(1_000_000), from_ppm(1_000_000));
        let mut punishment = Punishment::new(classes, weights, cap, u_max, PunishConfig::default());
        punishment.record(0, Kind::Liveness, 1, 1, false, false);
        punishment.record(0, Kind::Liveness, 1 + gap, 1 + gap, false, false);
        let mut levels = Vec::new();
        for k in 1..=gap + 3 {
            for event in punishment.update(k) {
                if let G1Event::Level(level, 0, _) = event {
                    levels.push(*level);
                }
            }
        }
        levels
    };
    assert_eq!(levels(10), vec![1, 2]);
    assert_eq!(levels(70), vec![1, 1]);
}

#[test]
fn one_member_of_a_small_committee_is_not_correlated() {
    // 7 equal members need a cap of at least 1/7 (CapNorm rejects a smaller one, DESIGN.md §15.28). One member's
    // offence is then L2, not the L3 of a correlated fault; two members in one window still are.
    let levels = |culprits: &[usize]| -> Vec<u8> {
        let (classes, weights) = (vec![Class::Licensed; 7], vec![1; 7]);
        let mut punishment = Punishment::new(classes, weights, from_ppm(142_858), ONE, PunishConfig::default());
        for i in culprits {
            punishment.record(*i, Kind::Safety, 1, 1, false, false);
        }
        let events = punishment.update(2);
        events.iter().filter_map(|e| if let G1Event::Level(l, _, _) = e { Some(*l) } else { None }).collect()
    };
    assert_eq!(levels(&[0]), vec![2]);
    assert_eq!(levels(&[0, 1]).last(), Some(&3));
}

#[test]
fn evidence_older_than_the_lookback_does_not_punish() {
    // Signed in epoch 1. Put on the ledger within the 64 epochs of the look-back it counts, later it does not.
    let levels = |chain_epoch: EpochNumber| -> usize {
        let (classes, weights) = (vec![Class::Licensed; 4], vec![1; 4]);
        let mut punishment = Punishment::new(classes, weights, ONE, ONE, PunishConfig::default());
        punishment.record(0, Kind::Safety, 1, chain_epoch, false, false);
        let events = punishment.update(chain_epoch + 1);
        events.iter().filter(|e| matches!(e, G1Event::Level(..))).count()
    };
    assert_eq!(levels(65), 1);
    assert_eq!(levels(66), 0);
}

#[test]
fn evidence_within_one_sign_window_is_one_fault() {
    // DESIGN.md §15.11: at 25 rounds per epoch the sign window is 4 epochs (100 rounds, as one epoch was). Evidence
    // signed in epochs 4 and 6 is one fault (one L2, no repeat); in epochs 4 and 8 it is two windows, so the second is
    // a repeat. With a window of one epoch both pairs are two faults.
    let levels = |sign_window: u64, epochs: [EpochNumber; 2]| -> Vec<u8> {
        let (classes, weights) = (vec![Class::Licensed; 4], vec![1; 4]);
        let config = PunishConfig { sign_window, ..PunishConfig::default() };
        let mut punishment = Punishment::new(classes, weights, ONE, ONE, config);
        let mut levels = Vec::new();
        for (k, signed) in epochs.iter().enumerate() {
            punishment.record(0, Kind::Safety, *signed, *signed, false, false);
            for event in punishment.update(k as EpochNumber + 10) {
                if let G1Event::Level(l, _, _) = event {
                    levels.push(*l);
                }
            }
        }
        levels
    };
    assert_eq!(levels(4, [4, 6]), vec![2]);
    assert_eq!(levels(4, [4, 8]), vec![2, 3]);
    assert_eq!(levels(1, [4, 6]), vec![2, 3]);
}
