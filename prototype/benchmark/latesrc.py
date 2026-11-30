"""What is left of the end-to-end latency under late messages, by source (DESIGN.md 15.59): from kept run logs.

latediag.py splits the time of a batch into the wait before the block of its first commit and the time from that
block to the commit. This script attributes both parts:

wait      Every batch is put with the gap that ends at its block, that is, the time from the previous committed
          block with a payload to its own. A gap is of one of six kinds: with no stalled round inside, with one, or
          with several; and across a handover (the previous block is at or before a terminal block and its own after
          it) or not. A round is stalled when at least f + 1 nodes time out in it. The contributions of the kinds
          add up to the mean wait of the arm.
commit    A batch is clean when no round stalls between the creation of its block and its commit, and delayed
          otherwise. Clean batches are also split by where their block is in the epoch.
stalls    Stalled rounds per 1000 rounds: with a block and without, alone and in a row, by the distance to the
          nearest terminal block (without epochs: to the nearest multiple of 25), and by the number of nodes that
          were behind (in an earlier epoch than the most advanced node) when the round began.
entering  Per handover and node, the time from the first node's entry to its own; the share of the node-time spent
          behind.

Run from prototype/benchmark/:  python3 latesrc.py <label>=<glob of .tgz>[,<glob>...] ...
Standard library only."""
import glob
import os
import re
import shutil
import sys
import tarfile
import tempfile
from bisect import bisect_right
from collections import Counter, defaultdict
from datetime import datetime
from multiprocessing import Pool
from statistics import mean, median

CYCLE = 25
ENTERED = re.compile(r"\] Entered epoch (\d+) at round (\d+) \(terminal block B(\d+)\)")
KINDS = [(h, s) for h in (False, True) for s in (0, 1, 2)]


def ts(line):
    return datetime.fromisoformat(line[1:24]).timestamp()


def parse(path):
    d = tempfile.mkdtemp()
    with tarfile.open(path) as tar:
        tar.extractall(d)
    created, has_payload, born, done, commit = {}, set(), {}, {}, {}
    timeouts, entries = defaultdict(list), defaultdict(list)
    logs = glob.glob(d + "/logs/node-*.log")
    for log in logs:
        node = int(re.search(r"node-(\d+)", log).group(1))
        with open(log) as fh:
            for line in fh:
                if "] Created B" in line:
                    body = line[line.index("] Created B") + 11:].rstrip()
                    if " -> " in body:
                        has_payload.add(int(body.split(" -> ")[0]))
                    elif body.isdigit():
                        created[int(body)] = (ts(line), node)
                elif "] Committed B" in line:
                    body = line[line.index("] Committed B") + 13:].rstrip()
                    t = ts(line)
                    if " -> " in body:
                        r, x = body.split(" -> ")
                        if t < done.get(x, (1e18, 0))[0]:
                            done[x] = (t, int(r))
                    elif body.isdigit():
                        r = int(body)
                        if t < commit.get(r, 1e18):
                            commit[r] = t
                elif "] Batch " in line and " contains " in line:
                    born[line[line.index("] Batch ") + 8:].split(" ", 1)[0]] = ts(line)
                elif "] Timeout reached for round " in line:
                    timeouts[int(line.rsplit(" ", 1)[1])].append(ts(line))
                elif "] Entered epoch " in line:
                    m = ENTERED.search(line)
                    entries[node].append((ts(line), int(m.group(1)), int(m.group(3))))
    shutil.rmtree(d, ignore_errors=True)
    n = len(logs)
    return dict(path=os.path.basename(path), n=n, created=created, has_payload=has_payload, born=born, done=done,
                commit=commit, timeouts=timeouts, entries=entries)


def run(path):
    p = parse(path)
    n, created, done, born = p["n"], p["created"], p["done"], p["born"]
    f = (n - 1) // 3
    stalled = {r: median(ts_) for r, ts_ in p["timeouts"].items() if len(ts_) >= f + 1}   # round -> when it timed out
    partial = sum(1 for ts_ in p["timeouts"].values() if len(ts_) < f + 1)
    terminals = sorted({t for es in p["entries"].values() for _, _, t in es})
    first, top = min(created), max(created)

    def offset(r):
        """Distance to the nearest terminal block (without epochs, to the nearest multiple of 25)."""
        if not terminals:
            return (r + CYCLE // 2) % CYCLE - CYCLE // 2
        i = bisect_right(terminals, r)
        near = [t for t in terminals[max(0, i - 1):i + 1]]
        t = min(near, key=lambda t: abs(r - t))
        return r - t if abs(r - t) <= CYCLE // 2 else None

    # Who is behind: per node the times at which it entered each epoch.
    times = {node: sorted(es) for node, es in p["entries"].items()}
    marks = sorted((t, e) for es in times.values() for t, e, _ in es)
    front_t, front_e = [], []                                # the most advanced epoch over time
    for t, e in marks:
        if not front_e or e > front_e[-1]:
            front_t.append(t)
            front_e.append(e)

    def behind(t):
        if not front_t:
            return 0
        i = bisect_right(front_t, t)
        if i == 0:
            return 0
        e = front_e[i - 1]
        count = 0
        for node in range(n):
            es = times.get(node, [])
            j = bisect_right(es, (t, 10**9, 10**9))
            if (es[j - 1][1] if j else 1) < e:
                count += 1
        return count

    # Lags of entering, per handover: from the first node's entry into an epoch to each node's.
    # A node that has no entry of its own into an epoch (it entered a later one directly, or never) is behind
    # until its next entry, or the end of the run.
    lags = []
    end = created[top][0]
    for t0, e in zip(front_t, front_e):
        for node in range(n):
            later = [t for t, e2, _ in times.get(node, []) if e2 >= e]
            lags.append(max(0.0, (min(later) if later else end) - t0))

    # Rounds: began (the creation of its block, or one timeout before it timed out), stalled or not, nodes behind.
    rounds = []
    for r in range(first, top + 1):
        began = created[r][0] if r in created else (stalled[r] - 1.0 if r in stalled else None)
        if began is None:
            continue
        rounds.append((r, r in stalled, r in created, behind(began), offset(r)))
    runs = Counter()                                         # stalls in a row
    r = first
    while r <= top:
        if r in stalled:
            k = 1
            while r + k in stalled:
                k += 1
            runs[min(k, 3)] += 1
            r += k
        else:
            r += 1

    # The committed blocks with a payload, and the gap that ends at each.
    blocks = sorted({r for _, r in done.values() if r in created})
    kind = {}
    gaps = defaultdict(lambda: [0, 0.0])
    stall_rounds = sorted(stalled)
    for a, b in zip(blocks, blocks[1:]):
        s = bisect_right(stall_rounds, b - 1) - bisect_right(stall_rounds, a - 1)
        i = bisect_right(terminals, a - 1)
        handover = i < len(terminals) and terminals[i] < b
        kind[b] = (handover, min(s, 2))
        gaps[kind[b]][0] += 1
        gaps[kind[b]][1] += created[b][0] - created[a][0]

    def zone(r):
        if not terminals:
            return "mid"
        i = bisect_right(terminals, r - 1)                   # the first terminal block at or after r
        if i < len(terminals) and terminals[i] - r <= 1:
            return "last two"
        if i > 0 and r - terminals[i - 1] <= 3:
            return "first two"
        return "mid"

    wait = defaultdict(lambda: [0, 0.0])
    commit = defaultdict(lambda: [0, 0.0])
    clean = defaultdict(lambda: [0, 0.0])
    stall_times = sorted(stalled.values())
    per_block = {}
    for x, (t, r) in done.items():
        if x not in born or r not in created or r not in kind:
            continue
        c = created[r][0]
        wait[kind[r]][0] += 1
        wait[kind[r]][1] += c - born[x]
        if r not in per_block:
            per_block[r] = bisect_right(stall_times, t) - bisect_right(stall_times, c)
        s = min(per_block[r], 2)
        commit[s][0] += 1
        commit[s][1] += t - c
        if s == 0:
            clean[zone(r)][0] += 1
            clean[zone(r)][1] += t - c

    # Clean rounds: from the creation of a block to that of the next one, neither round stalled.
    steps = defaultdict(list)
    for r in range(first, top):
        if r in created and r + 1 in created and r not in stalled and r not in p["timeouts"]:
            steps[zone(r)].append(created[r + 1][0] - created[r][0])

    return dict(path=p["path"], n=n, seconds=created[top][0] - created[first][0], rounds=rounds, runs=dict(runs),
                partial=partial, handovers=len(terminals), gaps={k: v for k, v in gaps.items()},
                wait={k: v for k, v in wait.items()}, commit=dict(commit), clean=dict(clean),
                steps={k: v for k, v in steps.items()}, lags=lags)


def total(runs, key, k):
    return sum(r[key].get(k, [0, 0.0])[0] for r in runs), sum(r[key].get(k, [0, 0.0])[1] for r in runs)


def report(label, runs):
    seconds = sum(r["seconds"] for r in runs)
    rounds = [x for r in runs for x in r["rounds"]]
    stalls = [x for x in rounds if x[1]]
    batches = sum(total(runs, "wait", k)[0] for k in KINDS)
    wait = sum(total(runs, "wait", k)[1] for k in KINDS) / batches
    commit = sum(total(runs, "commit", s)[1] for s in (0, 1, 2)) / batches
    out = dict(label=label, wait=wait, commit=commit, kinds={}, commits={})
    print(f"\n## {label}: {len(runs)} runs, {seconds:.0f} s, {len(rounds)} rounds, {batches} batches\n")
    print(f"Per batch: wait before its block {1000 * wait:.0f} ms, block to commit {1000 * commit:.0f} ms, "
          f"sum {1000 * (wait + commit):.0f} ms. Rounds per second {len(rounds) / seconds:.2f}; "
          f"stalled rounds per 1000: {1000 * len(stalls) / len(rounds):.1f} "
          f"({1000 * sum(1 for x in stalls if not x[2]) / len(rounds):.1f} without a block); "
          f"per run {', '.join(str(sum(1 for x in r['rounds'] if x[1])) for r in runs)}; "
          f"rounds in which fewer than f + 1 nodes timed out, per 1000: {1000 * sum(r['partial'] for r in runs) / len(rounds):.1f}.")
    lone, two, more = (sum(r["runs"].get(k, 0) for r in runs) for k in (1, 2, 3))
    print(f"Stalls alone {lone}, two in a row {two}, three or more in a row {more} "
          f"(per 1000 rounds {1000 * lone / len(rounds):.1f}, {1000 * two / len(rounds):.1f}, {1000 * more / len(rounds):.1f}).")

    print("\n| the gap before the block | gaps per 1000 rounds | mean gap ms | batches % | mean wait ms | contribution to the mean wait ms |")
    print("|---|---|---|---|---|---|")
    for k in KINDS:
        g, glen = total(runs, "gaps", k)
        b, w = total(runs, "wait", k)
        out["kinds"][k] = w / batches
        if not g:
            continue
        name = ("across a handover, " if k[0] else "") + ("no stall", "one stall", "several stalls")[k[1]]
        print(f"| {name} | {1000 * g / len(rounds):.1f} | {1000 * glen / g:.0f} | {100 * b / batches:.1f} | "
              f"{1000 * w / b if b else 0:.0f} | {1000 * w / batches:.1f} |")

    print("\n| from the block to the commit | batches % | mean ms | contribution ms |")
    print("|---|---|---|---|")
    for s in (0, 1, 2):
        b, c = total(runs, "commit", s)
        out["commits"][s] = c / batches
        if b:
            print(f"| {('no stall', 'one stall', 'several stalls')[s]} in between | {100 * b / batches:.1f} | "
                  f"{1000 * c / b:.0f} | {1000 * c / batches:.1f} |")
    for z in ("mid", "first two", "last two"):
        b, c = total(runs, "clean", z)
        steps = [x for r in runs for x in r["steps"].get(z, [])]
        if b:
            print(f"| no stall, block in the {z} of the epoch | {100 * b / batches:.1f} | {1000 * c / b:.0f} | "
                  f"(clean rounds there: median {1000 * median(steps):.0f} ms, mean {1000 * mean(steps):.0f} ms, {len(steps)}) |")

    print("\nStalled rounds by the distance to the nearest terminal block (count; per 1000 rounds at that distance):\n")
    by, of = Counter(x[4] for x in stalls), Counter(x[4] for x in rounds)
    print("| " + " | ".join(str(o) for o in range(-6, 9)) + " | elsewhere |")
    print("|" + "---|" * 16)
    cells = [f"{by[o]}; {1000 * by[o] / of[o]:.0f}" if of[o] else "-" for o in range(-6, 9)]
    rest_s = sum(v for o, v in by.items() if o is None or not -6 <= o <= 8)
    rest_n = sum(v for o, v in of.items() if o is None or not -6 <= o <= 8)
    print("| " + " | ".join(cells) + f" | {rest_s}; {1000 * rest_s / rest_n:.0f} |")

    lags = [x for r in runs for x in r["lags"]]
    if lags:
        node_time = sum(r["seconds"] * r["n"] for r in runs)
        print(f"\nEntering an epoch: {sum(r['handovers'] for r in runs)} handovers. From the first node's entry to a node's own: "
              f"median {1000 * median(lags):.0f} ms; later than 0.2 s {100 * sum(1 for x in lags if x > 0.2) / len(lags):.1f}%, "
              f"than 1 s {100 * sum(1 for x in lags if x > 1) / len(lags):.1f}%, than 3 s {100 * sum(1 for x in lags if x > 3) / len(lags):.2f}%. "
              f"Share of the node-time spent behind: {100 * sum(lags) / node_time:.2f}% "
              f"(a mean of {sum(lags) / seconds:.2f} nodes behind at a time).")
        print("\n| nodes behind when the round began | rounds | stalled | per 1000 |")
        print("|---|---|---|---|")
        for k, name in ((0, "0"), (1, "1"), (2, "2"), (3, "3 or more")):
            rs = [x for x in rounds if (x[3] == k if k < 3 else x[3] >= 3)]
            if rs:
                print(f"| {name} | {len(rs)} | {sum(1 for x in rs if x[1])} | {1000 * sum(1 for x in rs if x[1]) / len(rs):.1f} |")
    return out


if __name__ == "__main__":
    arms = [a.split("=", 1) for a in sys.argv[1:]]
    print("# The latency under late messages by source: the gaps batches wait in, and what delays a commit")
    summary = []
    with Pool(8) as pool:
        for label, patterns in arms:
            paths = sorted(p for pattern in patterns.split(",") for p in glob.glob(pattern))
            summary.append(report(label, pool.map(run, paths)))
    print("\n## Summary: contributions to the latency of a batch, ms\n")
    print("| arm | wait: no stall | one stall | several stalls | handover, no stall | handover, one stall | "
          "handover, several | commit: no stall | one stall | several | sum |")
    print("|" + "---|" * 11)
    for s in summary:
        cells = [f"{1000 * s['kinds'][k]:.1f}" for k in KINDS] + [f"{1000 * s['commits'][c]:.1f}" for c in (0, 1, 2)]
        print(f"| {s['label']} | " + " | ".join(cells) + f" | {1000 * (s['wait'] + s['commit']):.0f} |")
