"""Local benchmark of the prototype on one machine, within the limits of the shared lab server.

Replaces upstream `fab local` (tmux sessions, one client per node, no resource limits):
- at most 31 nodes; clients run only on the first --clients nodes (default 4), each sending
  rate / clients transactions per second;
- the whole testbed (this script, the nodes and the clients) runs in one systemd user scope with a
  CPU quota and a memory cap, so a runaway run cannot take the server down;
- one experiment at a time: a lock file refuses a second concurrent run.
Results are parsed with the upstream LogParser and appended to results/.

Run from prototype/benchmark/ (after `cargo build --release --features benchmark` in prototype/node):
    python3 run_local.py --nodes 4 --rate 50000 --duration 30 --warmup 10
"""
import argparse
import fcntl
import json
import os
import random
import shlex
import shutil
import signal
import subprocess
import sys
import time
from glob import glob
from math import ceil
from os.path import join

from benchmark.config import Key, LocalCommittee, NodeParameters
from benchmark.logs import LogParser
from benchmark.utils import PathMaker

MAX_NODES = int(os.environ.get("TTRU_MAX_NODES", 31))   # 31 by default; larger committees are opt-in (DESIGN.md §15.39)
BASE_PORT = 9000
LOCK = f"/tmp/{os.environ.get('USER', 'user')}_ttru_bench.lock"


def node_parameters(args):
    consensus = {"timeout_delay": args.timeout_delay, "sync_retry_delay": getattr(args, "sync_retry_delay", 10_000),
                 "epoch_length": args.epoch_length, "entity_cap_ppm": args.entity_cap_ppm,
                 "class_cap_ppm": args.class_cap_ppm, "attest_guard": args.attest_guard,
                 "l_max_ppm": args.l_max_ppm, "governance_malicious": args.governance_malicious}
    if args.leader_rule != "trust2":                         # the comparison of leader rules (DESIGN.md §15.12)
        consensus["leader_rule"] = args.leader_rule
    if args.g2_threshold:                                    # another G2 threshold, for comparisons (§15.13)
        consensus["g2_threshold"] = args.g2_threshold
    if getattr(args, "g2_window", 0):                        # facts within a window are one episode (§15.49)
        consensus["g2_window"] = args.g2_window
    if args.g2_no_reputation:                                # ablation: convictions only exclude (§15.18)
        consensus["g2_no_reputation"] = True
    if args.aptos_failure_percent:                           # LeaderRule::Aptos threshold sweep (§15.20)
        consensus["aptos_failure_percent"] = args.aptos_failure_percent
    if getattr(args, "no_sync", False):                      # ablation: safety state written without a sync (§15.33)
        consensus["no_sync"] = True
    if getattr(args, "lossy_store", False):                  # a killed node loses what it had not synced (§15.33)
        consensus["lossy_store"] = True
    if getattr(args, "no_h5", False):                        # ablation: certificates under one table only (§15.34)
        consensus["no_h5"] = True
    if getattr(args, "broadcast_votes", False):              # votes to all members (§15.42)
        consensus["broadcast_votes"] = True
    if getattr(args, "forward_qc", False):                   # with them, the QC goes to the next leader (§15.44)
        consensus["forward_qc"] = True
    if getattr(args, "no_verified_cache", False):            # every signature check is computed, as before §15.61
        consensus["verified_cache"] = False
    if getattr(args, "no_proof_holder", False):              # the old leader only at terminal + 2, as before §15.62
        consensus["no_proof_holder"] = True
    if getattr(args, "refetch", False):                      # trial: ask again while standing still (§15.73)
        consensus["refetch"] = True
    if getattr(args, "ask_once", False):                     # trial: a held-back proposal asks once per second
        consensus["ask_once"] = True
    if getattr(args, "drawn_leaders", False):                # the baseline draws its leaders by hash (§15.63)
        consensus["drawn_leaders"] = True
    if getattr(args, "target_names", None):                  # targeted framing: whom the colluders frame (§15.27)
        consensus["frame_targets"] = args.target_names
    return {
        "consensus": consensus,
        "mempool": {"gc_depth": 50, "sync_retry_delay": 5_000, "sync_retry_nodes": 3,
                    "batch_size": 15_000, "max_batch_delay": 10},
    }


def base_weights(args):
    """The committee's base weights w_i and certification (DESIGN.md §9). By default equal and all certified, written
    to the committee file exactly as before. `lognormal:<sigma>` draws the weights with a fixed seed, so every run
    has the same committee; the uncertified members are spread through it (node indices 2, 5, 8, ... first)."""
    stakes = None
    if args.stakes != "equal":
        kind, sigma = args.stakes.split(":")
        if kind != "lognormal":
            sys.exit(f"unknown --stakes {args.stakes}")
        rng = random.Random(0)
        stakes = [max(1, round(1000 * rng.lognormvariate(0, float(sigma)))) for _ in range(args.nodes)]
    certified = None
    if args.uncertified:
        order = sorted(range(args.nodes), key=lambda i: (i % 3 != 2, i))
        uncertified = set(order[:args.uncertified])
        certified = [i not in uncertified for i in range(args.nodes)]
    entities = None
    if args.entity_size:                                     # the last booted nodes, where the switches start
        up = args.nodes - args.faults
        entities = [0 if i >= up - args.entity_size and i < up else None for i in range(args.nodes)]
    return stakes, certified, entities


def feasible_caps(args):
    """CapNorm rejects a roster on which the caps cannot hold (DESIGN.md §15.28), so a small committee needs a larger
    entity cap: raise it to the smallest value the licensed entities can hold, (1 - U) / n_L, and L_max with it (at
    least the cap, Parameters::check). Without uncertified members the class cap does nothing and is lifted, so that
    the check on 3 u_max < 1 - B_rep - L_max still passes; with them, an infeasible setting is an error."""
    stakes, certified, entities = base_weights(args)
    n = args.nodes
    stakes = stakes or [1] * n
    certified = certified or [True] * n
    groups = {}
    for i in range(n):
        key = ("entity", entities[i]) if entities and entities[i] is not None else ("node", i)
        cls, w = groups.get(key, (True, 0))
        groups[key] = (cls and certified[i], w + stakes[i])
    licensed = [w for c, w in groups.values() if c and w > 0]
    uncertified = [w for c, w in groups.values() if not c and w > 0]
    total = sum(licensed) + sum(uncertified)
    cap = args.entity_cap_ppm
    u = min(sum(uncertified) * 1_000_000 // total, args.class_cap_ppm, len(uncertified) * cap)
    if not licensed or len(licensed) * cap >= 1_000_000 - u:
        return
    need = -(-(1_000_000 - u) // len(licensed))
    print(f"CapNorm rejects the roster under a {cap} ppm entity cap ({len(licensed)} licensed entities hold "
          f"{1_000_000 - u} ppm): entity cap raised to {need} ppm, L_max to {max(args.l_max_ppm, need)} ppm",
          flush=True)
    args.entity_cap_ppm = need
    args.l_max_ppm = max(args.l_max_ppm, need)
    if not uncertified:
        args.class_cap_ppm = 1_000_000
    elif 3 * args.class_cap_ppm >= 1_000_000 - 100_000 - args.l_max_ppm:
        sys.exit("no feasible caps for this committee: lower --class-cap-ppm or add licensed members")


def in_scope(args):
    """Re-run this script inside a systemd user scope with CPU and memory limits (Linux only)."""
    if os.environ.get("TTRU_SCOPE") == "1" or not shutil.which("systemd-run"):
        return None
    cmd = ["systemd-run", "--user", "--scope", "--quiet", "-p", f"CPUQuota={args.cpu_quota}%",
           "-p", f"MemoryMax={args.mem_max}", sys.executable, *sys.argv]
    return subprocess.run(cmd, env=dict(os.environ, TTRU_SCOPE="1")).returncode


# Binaries of the two builds: Trust 2.0 (this workspace) and the baseline, upstream plus the same fixes (baseline/).
# TTRU_TRUST2_DIR points the Trust 2.0 build at other binaries (the bisection of DESIGN.md §15.30).
BUILDS = {"trust2": os.environ.get("TTRU_TRUST2_DIR", join("..", "target", "release")),
          "baseline": join("..", "baseline", "target", "release")}


def binary(name, build="trust2"):
    path = join(BUILDS[build], name)
    if not os.path.exists(path):
        sys.exit(f"missing {path}: run `cargo build --release --features benchmark` in the {build} node crate first")
    return os.path.abspath(path)


def delays_file(args, committee):
    """The link-delay table of the run for network/src/delay.rs (DESIGN.md §14.1), or None for no delays."""
    if args.net == "none":
        return None
    with open(join("nets", f"{args.net}-n{args.nodes}-s0.json")) as fh:
        net = json.load(fh)
    addresses = {}
    for i in range(args.nodes):
        for address in (committee.consensus[i], committee.front[i], committee.mempool[i]):
            addresses[address] = i
    path = os.path.abspath(".delays.json")
    with open(path, "w") as fh:
        table = dict(addresses=addresses, base_ms=net["base_ms"], jitter_ms=net["jitter_ms"],
                     bandwidth_mbps=net["bandwidth_mbps"], late_p=args.late_p, late_ms=args.late_ms,
                     late_to=committee.consensus[:args.nodes])
        if args.late_slot > 0:                               # lateness by sender and time slot (DESIGN.md §15.45)
            table.update(late_slot_ms=int(args.late_slot * 1000))
        if args.late_fifo:                                   # queueing: late messages hold back a link (§15.53)
            table.update(late_fifo=True)
        if args.fault == "outage":                           # region outage (DESIGN.md §15.22)
            start = int((args.start + args.fault_at) * 1000)
            table.update(outage=fault_nodes(args), outage_from_ms=start,
                         outage_until_ms=start + int(args.fault_for * 1000),
                         outage_period_ms=int(args.fault_every * 1000))  # recurring (DESIGN.md §15.25)
        if args.fault == "target":                           # targeted framing (DESIGN.md §15.27)
            table.update(slow_from=fault_nodes(args), slow_to=victims(args), slow_ms=args.target_delay)
        if args.burst_period > 0:                            # bursts of congestion (DESIGN.md §15.25)
            table.update(burst_period_ms=int(args.burst_period * 1000), burst_ms=int(args.burst_len * 1000),
                         burst_late_p=args.burst_late_p, schedule_from_ms=int(args.start * 1000))
        json.dump(table, fh)
    return path


def honest_nodes(args):
    """The booted nodes without an experiment switch (the switches take the last booted nodes)."""
    switches = sum((args.censor, args.equivocate, args.lie_nr, args.invalid_block, args.regress, args.frame,
                    args.silent, args.fill_suffix, args.withhold_proof))
    return list(range(args.nodes - args.faults - switches))


def victims(args):
    """Targeted framing (DESIGN.md §15.27): the honest nodes, other than the targets, that get the targets'
    consensus messages late -- the first --target-victims of them (0: all)."""
    targets = set(fault_nodes(args))
    others = [i for i in honest_nodes(args) if i not in targets]
    return others[:args.target_victims] if args.target_victims else others


def fault_nodes(args):
    """The honest nodes a crash, restart or region outage hits (DESIGN.md §15.22): right after the client nodes, so
    that the clients, node 0's ledger and the experiment switches (taken from the last nodes) are not affected."""
    if args.fault == "none":
        return []
    first = min(args.clients, args.nodes - args.faults)
    return list(range(first, first + args.fault_nodes))


def run(args):
    node, client = binary("node", args.build), binary("client", args.build)
    observer = binary("observer") if args.otx_rate > 0 else None
    for f in glob(".db-*"):
        shutil.rmtree(f, ignore_errors=True)
    for f in glob(".*.json"):
        os.remove(f)
    shutil.rmtree(PathMaker.logs_path(), ignore_errors=True)
    os.makedirs(PathMaker.logs_path())
    os.makedirs(PathMaker.results_path(), exist_ok=True)

    key_files = [PathMaker.key_file(i) for i in range(args.nodes)]
    for i, f in enumerate(key_files):
        # --keys-dir (DESIGN.md §15.53): the runs of a block share their keys, and with them the leader sequence of a
        # table; the keys are made by the first run that names the directory.
        kept = join(args.keys_dir, f"node-{i}.json") if args.keys_dir else None
        if kept and os.path.exists(kept):
            shutil.copyfile(kept, f)
            continue
        subprocess.run([node, "keys", "--filename", f], check=True)
        if kept:
            os.makedirs(args.keys_dir, exist_ok=True)
            shutil.copyfile(f, kept)
    names = [Key.from_file(f).name for f in key_files]
    args.target_names = [names[i] for i in fault_nodes(args)] if args.fault == "target" else []
    committee = LocalCommittee(names, BASE_PORT, *base_weights(args))
    committee.print(PathMaker.committee_file())
    feasible_caps(args)
    params = NodeParameters(node_parameters(args))
    params.print(PathMaker.parameters_file())
    args.start = time.time()
    delays = delays_file(args, committee)
    hit = fault_nodes(args)
    if hit and (hit[-1] >= args.nodes - args.faults - sum((args.censor, args.equivocate, args.lie_nr,
                                                            args.invalid_block, args.regress, args.frame,
                                                            args.silent, args.fill_suffix, args.withhold_proof))):
        sys.exit("the fault nodes overlap the experiment switches")
    if args.fault in ("outage", "target") and not delays:
        sys.exit("a region outage or targeted framing needs a network (--net base or wide)")
    with open(join(PathMaker.logs_path(), "faulted.txt"), "w") as fh:
        fh.write(f"{args.fault} at {args.fault_at} s for {args.fault_for} s\n")
        fh.writelines(f"{names[i]}\n" for i in hit)

    procs, node_procs = [], {}
    up = args.nodes - args.faults                            # faulty nodes are not booted
    clients = min(args.clients, up)
    rate_share = ceil(args.rate / clients)
    for i, addr in enumerate(committee.front[:clients]):
        cmd = f"{client} {addr} --size {args.tx_size} --rate {rate_share} --timeout {args.timeout_delay}"
        if args.workload != "none":                          # database workloads (DESIGN.md §15.38)
            cmd += f" --workload {args.workload} --records {args.records}"
        procs.append(launch(cmd, PathMaker.client_log_file(i)))
    # Experiment switches, from the last booted node backwards: censors, equivocators, NR liars, invalid-block
    # leaders, then high-QC regressors.
    switches = {}
    tail = list(range(up - 1, -1, -1))
    roles = (("--censor", args.censor), ("--equivocate", args.equivocate), ("--lie-nr", args.lie_nr),
             ("--invalid-block", args.invalid_block), ("--regress", args.regress), ("--frame", args.frame),
             ("--silent", args.silent), ("--fill-suffix", args.fill_suffix),
             ("--withhold-proof", args.withhold_proof))
    for flag, count in roles:
        for i in tail[:count]:
            switches.setdefault(i, []).append(flag)
        tail = tail[count:]
    for i in range(up):
        censor = "".join(" " + f for f in switches.get(i, []))
        if args.workload != "none":                          # every node executes its ledger
            censor += " --execute"
        cmd = (f"{node} {'-vvv' if args.debug else '-vv'} run --keys {key_files[i]} "
               f"--committee {PathMaker.committee_file()} --store {PathMaker.db_path(i)} "
               f"--parameters {PathMaker.parameters_file()}{censor}")
        env = dict(os.environ, TTRU_DELAYS=delays, TTRU_NODE=str(i)) if delays else None
        procs.append(launch(cmd, PathMaker.node_log_file(i), env))
        node_procs[i] = (cmd, env, len(procs) - 1)
    if observer:
        targets = " ".join(committee.consensus[:up])
        cmd = (f"{observer} --rate {args.otx_rate} --burst-size {args.otx_burst_size} "
               f"--burst-every {args.otx_burst_every} --fanout {args.otx_fanout} {targets}")
        procs.append(launch(cmd, join(PathMaker.logs_path(), "observer.log")))

    try:
        end = time.time() + 2 * args.timeout_delay / 1000 + args.warmup + args.duration   # synchronize, then run
        if args.fault in ("crash", "restart"):               # crash or maintenance restart (DESIGN.md §15.22)
            time.sleep(max(0.0, args.start + args.fault_at - time.time()))
            for n, i in enumerate(hit):
                if args.fault == "crash" and args.fault_step:    # one node after another (DESIGN.md §15.65)
                    time.sleep(max(0.0, args.start + args.fault_at + n * args.fault_step - time.time()))
                try:
                    os.killpg(procs[node_procs[i][2]].pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            if args.fault == "restart":
                time.sleep(args.fault_for)
                for i in hit:
                    cmd, env, k = node_procs[i]
                    procs[k] = launch(cmd, PathMaker.node_log_file(i), env, append=True)
        time.sleep(max(0.0, end - time.time()))
    finally:
        stop(procs)
    parser = LogParser.process(PathMaker.logs_path(), faults=args.faults, warmup=args.warmup)
    summary = parser.result()
    print(summary)
    with open(PathMaker.result_file(args.faults, args.nodes, args.rate, args.tx_size), "a") as fh:
        fh.write(summary)


def launch(cmd, log_file, env=None, append=False):
    return subprocess.Popen(shlex.split(cmd), stdout=subprocess.DEVNULL, stderr=open(log_file, "a" if append else "w"),
                            start_new_session=True, env=env)


def stop(procs):
    for p in procs:
        if p.poll() is None:
            os.killpg(p.pid, signal.SIGTERM)
    deadline = time.time() + 5
    for p in procs:
        try:
            p.wait(max(0.1, deadline - time.time()))
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--nodes", type=int, default=4)
    ap.add_argument("--build", choices=sorted(BUILDS), default="trust2", help="Trust 2.0 or the upstream baseline")
    ap.add_argument("--net", choices=["none", "base", "wide"], default="none", help="synthetic link delays")
    ap.add_argument("--late-p", type=float, default=0.0, help="probability that a message is late (model P)")
    ap.add_argument("--late-ms", type=float, default=5000.0, help="extra delay of a late message")
    ap.add_argument("--late-slot", type=float, default=0.0,
                    help="seconds: lateness is drawn once per sender and slot of this length, not per message, so "
                         "all receivers miss the same messages (DESIGN.md §15.45; 0: per message)")
    ap.add_argument("--late-fifo", action="store_true",
                    help="queueing: the consensus messages of a link leave in the order they were queued, so a late "
                         "message holds back the ones behind it (DESIGN.md §15.53)")
    ap.add_argument("--keys-dir", default="",
                    help="keep the node keys in this directory and reuse them: the runs of a block share their keys "
                         "and so the leader sequence of a table (DESIGN.md §15.53)")
    ap.add_argument("--faults", type=int, default=0)
    ap.add_argument("--clients", type=int, default=4)
    ap.add_argument("--rate", type=int, default=50_000)
    ap.add_argument("--tx-size", type=int, default=512)
    ap.add_argument("--duration", type=int, default=30, help="measured seconds, after the warm-up")
    ap.add_argument("--warmup", type=int, default=0, help="seconds left out of the measurement at the start")
    ap.add_argument("--timeout-delay", type=int, default=1_000)
    ap.add_argument("--epoch-length", type=int, default=25, help="rounds per epoch (0: a single epoch)")
    ap.add_argument("--otx-rate", type=int, default=0, help="observed transactions per second (0: no observer)")
    ap.add_argument("--otx-burst-size", type=int, default=0, help="observed transactions per burst (0: none)")
    ap.add_argument("--otx-burst-every", type=int, default=20, help="seconds between bursts")
    ap.add_argument("--otx-fanout", type=int, default=0, help="nodes each observed transaction goes to (0: f + 1)")
    ap.add_argument("--burst-period", type=float, default=0.0, help="seconds between bursts of congestion (0: none)")
    ap.add_argument("--burst-len", type=float, default=5.0, help="seconds each burst of congestion lasts")
    ap.add_argument("--burst-late-p", type=float, default=0.4, help="late probability inside a burst")
    ap.add_argument("--fill-suffix", type=int, default=0, help="booted nodes that fill blocks after a terminal block")
    ap.add_argument("--withhold-proof", type=int, default=0,
                    help="booted nodes that send the first block of an epoch to half the nodes")
    ap.add_argument("--attest-guard", type=int, default=500, help="attestation guard in ms")
    ap.add_argument("--censor", type=int, default=0, help="number of booted nodes that censor victim accounts")
    ap.add_argument("--equivocate", type=int, default=0, help="number of booted nodes that vote twice (E1)")
    ap.add_argument("--lie-nr", type=int, default=0, help="number of booted nodes that lie about NR")
    ap.add_argument("--invalid-block", type=int, default=0, help="number of booted nodes that propose invalid blocks (E2)")
    ap.add_argument("--regress", type=int, default=0, help="number of booted nodes that regress their high QC (E3)")
    ap.add_argument("--frame", type=int, default=0, help="number of booted nodes that withhold votes and claim NR = 1")
    ap.add_argument("--silent", type=int, default=0, help="number of booted nodes that never propose (Byzantine)")
    ap.add_argument("--leader-rule", choices=["trust2", "none", "aptos", "failed"], default="trust2",
                    help="leader rule of the Trust 2.0 build, for comparisons (DESIGN.md §15.12)")
    ap.add_argument("--aptos-failure-percent", type=int, default=0,
                    help="failure threshold of the Aptos-style leader rule in percent (0: aptos-core's 10)")
    ap.add_argument("--no-sync", action="store_true",
                    help="ablation: write the safety state without syncing it to disk (DESIGN.md §15.33)")
    ap.add_argument("--workload", choices=["none", "ycsb-a", "ycsb-b", "ycsb-c", "smallbank"], default="none",
                    help="operations in the transactions; the nodes then execute their ledgers (DESIGN.md §15.38)")
    ap.add_argument("--records", type=int, default=100_000, help="records (YCSB) or customers (SmallBank)")
    ap.add_argument("--no-h5", action="store_true",
                    help="ablation (DESIGN.md §15.34): certificates past the end of an epoch need no quorum of the "
                         "next table")
    ap.add_argument("--drawn-leaders", action="store_true",
                    help="comparison (DESIGN.md §15.63), baseline only: the leader of a round is drawn by a hash of "
                         "the round, as Trust 2.0 draws it at equal weights, instead of taken in turn")
    ap.add_argument("--refetch", action="store_true",
                    help="trial (DESIGN.md §15.73): a node that stands still asks again for the block its high QC "
                         "certifies, and handles what it kept for the next epoch again once a further table is known")
    ap.add_argument("--ask-once", action="store_true",
                    help="trial (DESIGN.md §15.73): a held-back proposal asks for the block it waits for at most once "
                         "per second, instead of once per block that arrives")
    ap.add_argument("--sync-retry-delay", type=int, default=10_000,
                    help="ms before a block asked for and not received is asked of all nodes (trial, §15.60, §15.73)")
    ap.add_argument("--no-proof-holder", action="store_true",
                    help="comparison (DESIGN.md §15.58, §15.62): the table of the epoch before names the leader only at "
                         "the round terminal + 2, not until a block of the new epoch is certified")
    ap.add_argument("--broadcast-votes", action="store_true",
                    help="send every vote to all members, as aptos-core does by default (DESIGN.md §15.42)")
    ap.add_argument("--forward-qc", action="store_true",
                    help="with --broadcast-votes: a member that assembles a QC sends it to the next leader "
                         "(DESIGN.md §15.44)")
    ap.add_argument("--no-verified-cache", action="store_true",
                    help="compute every signature check, as before DESIGN.md §15.61 (by default a check that passed "
                         "is remembered and not computed again); both builds")
    ap.add_argument("--lossy-store", action="store_true",
                    help="a killed node loses what it had not synced, as after a loss of power (DESIGN.md §15.33)")
    ap.add_argument("--g2-no-reputation", action="store_true",
                    help="ablation: G2 convictions only exclude from leading, reputation stays 1 (B_rep = 0)")
    ap.add_argument("--g2-threshold", type=int, default=0,
                    help="G2 CUSUM threshold ln(gamma) in millionths (0: the protocol's), for comparisons")
    ap.add_argument("--g2-window", type=int, default=0,
                    help="rounds within which further adverse facts against one leader are the same episode "
                         "(DESIGN.md §15.49; 0: off, the protocol)")
    ap.add_argument("--fault", choices=["none", "crash", "restart", "outage", "target"], default="none",
                    help="fault of honest nodes (DESIGN.md §15.22): crash, maintenance restart, region outage, or "
                         "targeted framing (§15.27: their consensus messages to --target-victims honest nodes late)")
    ap.add_argument("--target-victims", type=int, default=0,
                    help="targeted framing: how many other honest nodes get the targets' messages late (0: all)")
    ap.add_argument("--target-delay", type=float, default=3000.0,
                    help="targeted framing: how late the targets' consensus messages are, in ms")
    ap.add_argument("--fault-nodes", type=int, default=3, help="number of honest nodes the fault hits")
    ap.add_argument("--fault-at", type=float, default=40.0, help="seconds after the launch the fault starts")
    ap.add_argument("--fault-every", type=float, default=0.0, help="the outage recurs every this many seconds (0: once)")
    ap.add_argument("--fault-step", type=float, default=0.0,
                    help="crash: seconds between the crashes of the fault nodes (0: all at --fault-at)")
    ap.add_argument("--fault-for", type=float, default=20.0,
                    help="seconds a restarted node is down, or a region outage lasts")
    ap.add_argument("--l-max-ppm", type=int, default=100_000, help="G1 suspension cap L_max in ppm")
    ap.add_argument("--governance-malicious", action="store_true", help="G1: an L4 without a fork evicts")
    ap.add_argument("--entity-cap-ppm", type=int, default=50_000, help="CapNorm entity cap in ppm, at most L_max")
    ap.add_argument("--class-cap-ppm", type=int, default=250_000,
                    help="class cap u_max of the uncertified members in ppm (1_000_000: none)")
    ap.add_argument("--stakes", default="equal", help="base weights: equal, or lognormal:<sigma> (fixed seed)")
    ap.add_argument("--uncertified", type=int, default=0, help="number of uncertified members (class cap applies)")
    ap.add_argument("--entity-size", type=int, default=0, help="the last booted nodes that belong to one entity")
    ap.add_argument("--cpu-quota", type=int, default=1200, help="percent of one core (1200 = 12 cores)")
    ap.add_argument("--mem-max", default="12G")
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args()
    if not 1 <= args.nodes <= MAX_NODES:
        sys.exit(f"--nodes must be between 1 and {MAX_NODES} (lab server limit)")
    rc = in_scope(args)
    if rc is not None:
        sys.exit(rc)
    with open(LOCK, "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            sys.exit("another benchmark is running (one experiment at a time)")
        run(args)


if __name__ == "__main__":
    main()
