// Copyright(C) Facebook, Inc. and its affiliates.
use super::*;
use ed25519_dalek::Digest as _;
use ed25519_dalek::Sha512;
use rand::rngs::StdRng;
use rand::SeedableRng as _;

impl Hash for &[u8] {
    fn digest(&self) -> Digest {
        Digest(Sha512::digest(self).as_slice()[..32].try_into().unwrap())
    }
}

impl PartialEq for SecretKey {
    fn eq(&self, other: &Self) -> bool {
        self.0 == other.0
    }
}

impl fmt::Debug for SecretKey {
    fn fmt(&self, f: &mut fmt::Formatter) -> Result<(), fmt::Error> {
        write!(f, "{}", self.encode_base64())
    }
}

pub fn keys() -> Vec<(PublicKey, SecretKey)> {
    let mut rng = StdRng::from_seed([0; 32]);
    (0..4).map(|_| generate_keypair(&mut rng)).collect()
}

#[test]
fn import_export_public_key() {
    let (public_key, _) = keys().pop().unwrap();
    let export = public_key.encode_base64();
    let import = PublicKey::decode_base64(&export);
    assert!(import.is_ok());
    assert_eq!(import.unwrap(), public_key);
}

#[test]
fn import_export_secret_key() {
    let (_, secret_key) = keys().pop().unwrap();
    let export = secret_key.encode_base64();
    let import = SecretKey::decode_base64(&export);
    assert!(import.is_ok());
    assert_eq!(import.unwrap(), secret_key);
}

#[test]
fn verify_valid_signature() {
    // Get a keypair.
    let (public_key, secret_key) = keys().pop().unwrap();

    // Make signature.
    let message: &[u8] = b"Hello, world!";
    let digest = message.digest();
    let signature = Signature::new(&digest, &secret_key);

    // Verify the signature.
    assert!(signature.verify(&digest, &public_key).is_ok());
}

#[test]
fn verify_invalid_signature() {
    // Get a keypair.
    let (public_key, secret_key) = keys().pop().unwrap();

    // Make signature.
    let message: &[u8] = b"Hello, world!";
    let digest = message.digest();
    let signature = Signature::new(&digest, &secret_key);

    // Verify the signature.
    let bad_message: &[u8] = b"Bad message!";
    let digest = bad_message.digest();
    assert!(signature.verify(&digest, &public_key).is_err());
}

#[test]
fn verify_valid_batch() {
    // Make signatures.
    let message: &[u8] = b"Hello, world!";
    let digest = message.digest();
    let mut keys = keys();
    let signatures: Vec<_> = (0..3)
        .map(|_| {
            let (public_key, secret_key) = keys.pop().unwrap();
            (public_key, Signature::new(&digest, &secret_key))
        })
        .collect();

    // Verify the batch.
    assert!(Signature::verify_batch(&digest, &signatures).is_ok());
}

#[test]
fn remembered_checks_accept_the_same() {
    // Trial (DESIGN.md §15.60). The other tests of this file may run with the memory on meanwhile: they hold with
    // it as without it.
    remember_verified(true);
    let message: &[u8] = b"Remembered";
    let digest = message.digest();
    let other: &[u8] = b"Another message";
    let other = other.digest();
    let mut keys = keys();
    let (public_key, secret_key) = keys.pop().unwrap();
    let (stranger, _) = keys.pop().unwrap();
    let signature = Signature::new(&digest, &secret_key);

    // A check that passed is remembered, and passes again.
    assert!(!known(&fingerprint(1, &digest, std::iter::once((&public_key, &signature)))));
    assert!(signature.verify(&digest, &public_key).is_ok());
    assert!(known(&fingerprint(1, &digest, std::iter::once((&public_key, &signature)))));
    assert!(signature.verify(&digest, &public_key).is_ok());

    // The same signature over another digest, or by another key, is another check: it fails and is not remembered.
    assert!(signature.verify(&other, &public_key).is_err());
    assert!(signature.verify(&digest, &stranger).is_err());
    assert!(signature.verify(&other, &public_key).is_err());
    assert!(!known(&fingerprint(1, &other, std::iter::once((&public_key, &signature)))));

    // A batch: remembered as a whole, apart from the single check; a batch with one bad signature fails each time.
    let mut batch = vec![(public_key, signature.clone())];
    assert!(Signature::verify_batch(&digest, &batch).is_ok());
    assert!(Signature::verify_batch(&digest, &batch).is_ok());
    assert!(Signature::verify_batch(&other, &batch).is_err());
    batch.push((stranger, Signature::default()));
    assert!(Signature::verify_batch(&digest, &batch).is_err());
    assert!(Signature::verify_batch(&digest, &batch).is_err());

    // Only the last REMEMBERED checks are kept.
    for i in 0..REMEMBERED + 10 {
        let mut print = [0u8; 32];
        print[..8].copy_from_slice(&(i as u64).to_le_bytes());
        print[31] = 0xff;
        note(print);
    }
    let size = VERIFIED.lock().unwrap().as_ref().map_or(0, |verified| verified.known.len());
    assert!(size <= REMEMBERED);
    remember_verified(false);
}

#[test]
fn verify_invalid_batch() {
    // Make 2 valid signatures.
    let message: &[u8] = b"Hello, world!";
    let digest = message.digest();
    let mut keys = keys();
    let mut signatures: Vec<_> = (0..2)
        .map(|_| {
            let (public_key, secret_key) = keys.pop().unwrap();
            (public_key, Signature::new(&digest, &secret_key))
        })
        .collect();

    // Add an invalid signature.
    let (public_key, _) = keys.pop().unwrap();
    signatures.push((public_key, Signature::default()));

    // Verify the batch.
    assert!(Signature::verify_batch(&digest, &signatures).is_err());
}

#[tokio::test]
async fn signature_service() {
    // Get a keypair.
    let (public_key, secret_key) = keys().pop().unwrap();

    // Spawn the signature service.
    let mut service = SignatureService::new(secret_key);

    // Request signature from the service.
    let message: &[u8] = b"Hello, world!";
    let digest = message.digest();
    let signature = service.request_signature(digest.clone()).await;

    // Verify the signature we received.
    assert!(signature.verify(&digest, &public_key).is_ok());
}
