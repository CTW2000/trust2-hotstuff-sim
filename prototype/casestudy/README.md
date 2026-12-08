# Case study: a fork through a timeout certificate on Aptos (DESIGN.md §15.37)

On the safety-rules module of aptos-core, a fork through a timeout certificate (TC) is built, and two cases are compared: which validators can be identified from the two ledgers alone, and which once the TC is kept. The test builds blocks and certificates in memory only and does not touch any deployed network. The fork requires more than one third of the validators to misbehave, so it is not a safety vulnerability; it shows what on-chain records allow to be attributed afterwards.

## Files

- `aptos_safety_rules_timeout_fork.rs`: the test itself. Place it at `consensus/safety-rules/src/tests/twins_timeout_fork.rs` in aptos-core and add the line `mod twins_timeout_fork;` at the end of `mod.rs` in the same directory.
- `aptos_env.sh`: the build environment of the lab server. The server has no administrator rights and lacks lld, protoc, pkg-config and development headers such as OpenSSL, so:
  - the development headers and pkg-config are taken from the official packages with `apt download`, unpacked with `dpkg-deb -x` into `~/opt/sysroot`, and passed to the build scripts through environment variables;
  - protoc is the officially released binary, placed in `~/opt/protoc`;
  - the lld linker flags of the repository configuration are not used;
  - crates are downloaded through a crates.io mirror, with checksums still verified against the repository's `Cargo.lock`; git dependencies are fetched with the system git. The mirror setting is appended to `.cargo/config.toml` in the checkout, so that cargo invoked inside build scripts also uses it.

## Steps

```bash
git clone --depth 1 https://github.com/aptos-labs/aptos-core.git   # commit used: 8c2ed9702bb6b7849473bb5239db6dcf0c6bc0f8
cp aptos_safety_rules_timeout_fork.rs aptos-core/consensus/safety-rules/src/tests/twins_timeout_fork.rs
echo "mod twins_timeout_fork;" >> aptos-core/consensus/safety-rules/src/tests/mod.rs
source aptos_env.sh
cd aptos-core
cargo test --locked -p aptos-safety-rules twins_timeout_fork -- --nocapture
```

## Why its twins test framework was not used

The first plan was to use the full-node test framework under `consensus/src/twins/`. At this commit it no longer starts:
- the on-chain configuration that the framework gives the nodes has no feature flags, and the epoch manager fails at start-up; once that is added,
- the epoch manager asks the execution client for an execution pipeline builder, which the mock execution client used in tests does not implement.

Upstream marks the tests in that directory as ignored. Repairing it would require a complete execution pipeline for the mock components, so the test drives the safety-rules module directly instead: votes and timeouts are signed through the public interface of unmodified `SafetyRules` instances, and a twin is a second instance with the same key and its own safety state.

# Check: the Aptos-style leader rule of the prototype against the original code of aptos-core (DESIGN.md §15.42)

The Aptos-style rule in the comparison of leader rules is a rewrite on the prototype. This test hands the ledger record of one prototype run to the reputation module of aptos-core and compares the weights the two give, member by member.

- File: `aptos_leader_reputation_check.rs`. Place it at `consensus/src/liveness/trust2_trace_check.rs` in aptos-core and add `#[cfg(test)] mod trust2_trace_check;` to `mod.rs` in the same directory.
- Input: the log of any node of a prototype run with `--leader-rule aptos` (its `AptosEvent` and `AptosWeights` lines).
- Running:

```bash
source aptos_env.sh
cd aptos-core
TRUST2_TRACE=/path/to/node-0.log cargo test --locked -p aptos-consensus trust2_trace_check -- --nocapture
```

- Output: the number of blocks and weight tables in the log, the number of tables whose weights agree exactly, and the number of member weights that differ; the test fails on any difference.
- Scope: only the step "from a stretch of history to the weight of each member" is checked; how often the weights are recomputed is not.
