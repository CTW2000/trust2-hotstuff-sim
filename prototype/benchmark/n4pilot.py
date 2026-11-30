"""DESIGN.md 15.63, a pilot: the normal case at n = 4 with the baseline drawing its leaders by hash.

At n = 4 on three regions the baseline's end-to-end latency falls into two groups by the order of its rotation
(DESIGN.md 15.55), and Trust 2.0, which draws its leaders by hash, is 14%-22% above the faster one. The question: with
the same way of choosing leaders in both builds (--drawn-leaders, baseline only), what is left of the difference?

The settings of r7_x2: 10,000 tx/s, 30 s after a warm-up of 10 s, epochs of 25 rounds; n = 4; the base and the wide
network. The runs of a block share their node keys, so the two baseline arms of a block have the same members in the
same regions and differ only in the leader of each round:

baseline          leaders in turn, by sorted key (upstream)
baseline-drawn    leaders drawn by a hash of the round
trust2            Trust 2.0

    mkdir -p results-n4 && (setsid nohup python3 n4pilot.py 1-3 > results-n4/run.log 2>&1 < /dev/null &)

The other two groups with n = 4 (DESIGN.md 15.63, "the other two groups"): the three input rates of the
throughput-latency curve at which neither build times out (r7_xt: 50,000, 100,000 and 200,000 tx/s) and the three
database workloads (wl: YCSB A and B, SmallBank, every node executing its ledger), base network, the same three arms
on the key sets of the blocks named (the blocks 1-9 have the slow order of the rotation, 10-12 the fast one):
    (setsid nohup python3 n4pilot.py more 10 > results-n4/run-more-10.log 2>&1 < /dev/null &)"""
import os
import sys

os.environ["TTRU_OUT"] = "results-n4"
import p5

OUT = "results-n4"
p5.OUT = OUT
ARMS = [("baseline", dict(build="baseline")),
        ("baseline-drawn", dict(build="baseline", drawn_leaders=True)),
        ("trust2", dict(build="trust2"))]


def main(blocks, nodes=4, duration=30):
    for block in blocks:
        keys = os.path.abspath(f"{OUT}/keys/n{nodes}-block-{block}")
        shift = (block - 1) % len(ARMS)
        for net in ("base", "wide"):
            for tag, arm in ARMS[shift:] + ARMS[:shift]:
                config = dict(rep=block, keys_dir=keys, nodes=nodes, net=net, epoch_length=25, **arm)
                if p5.run("n4", config, duration) is None:
                    print(f"FAILED {tag} {net} block {block}", flush=True)
    print("n4pilot done", flush=True)


def more(blocks, nodes=4, duration=30):
    """The rates of r7_xt without timeouts and the workloads of wl, with the keys of the blocks."""
    from execstat import stats as exec_stats
    for block in blocks:
        keys = os.path.abspath(f"{OUT}/keys/n{nodes}-block-{block}")
        assert os.path.isdir(keys), f"no keys of block {block}"
        shift = (block - 1) % len(ARMS)
        arms = ARMS[shift:] + ARMS[:shift]
        for rate in (50_000, 100_000, 200_000):
            for tag, arm in arms:
                config = dict(rep=block, keys_dir=keys, nodes=nodes, net="base", rate=rate, epoch_length=25, **arm)
                if p5.run("n4xt", config, duration) is None:
                    print(f"FAILED {tag} rate {rate} block {block}", flush=True)
        for workload in ("ycsb-a", "ycsb-b", "smallbank"):
            for tag, arm in arms:
                config = dict(rep=block, keys_dir=keys, nodes=nodes, net="base", epoch_length=25, workload=workload,
                              **arm)
                if p5.run("n4wl", config, duration, extra=exec_stats) is None:
                    print(f"FAILED {tag} {workload} block {block}", flush=True)
    print("n4pilot more done", flush=True)


def blocks_of(arg):
    if "," in arg:
        return [int(x) for x in arg.split(",")]
    if "-" in arg:
        first, last = arg.split("-")
        return range(int(first), int(last) + 1)
    return [int(arg)]


if __name__ == "__main__":      # the pool of the log parser starts a fork server that imports this file again
    if len(sys.argv) > 2 and sys.argv[1] == "more":
        more(blocks_of(sys.argv[2]))
    else:
        main(blocks_of(sys.argv[1]) if len(sys.argv) > 1 else [1], nodes=int(sys.argv[2]) if len(sys.argv) > 2 else 4)
