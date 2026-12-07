"""For a run logged at debug level (run_local.py --debug): what a node's ledger waited for in every stall of MIN
seconds or more, and how every fetch of a missing block went. A diagnosis for DESIGN.md 15.73.
    python3 dbgroot.py LOGDIR [MIN_SECONDS]
A fetch: a "Requesting sync for block D" of a node that had not processed D before. Its copies: the "Processing D"
lines of that node from the request on (the proposal itself when it is late, and the answers of the nodes asked)."""
import glob
import os
import re
import sys
from collections import Counter
from datetime import datetime, timezone

TS = re.compile(r"^\[(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3})Z ")


def ts(line):
    m = TS.match(line)
    return datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S.%f").replace(tzinfo=timezone.utc).timestamp() if m else None


def clock(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime("%H:%M:%S.%f")[:-3]


def load(path):
    commits, seen, asks, retries, rounds = [], {}, [], [], {}
    with open(path, errors="replace") as fh:
        for line in fh:
            if " -> " in line or "] " not in line:
                continue
            body = line.split("] ", 1)[1].rstrip("\n")
            head = body[:12]
            if head.startswith("Committed "):
                m = re.match(r"Committed (\S+): B\((\S+), (\d+),", body)
                if m:
                    commits.append((ts(line), m.group(1), int(m.group(3))))
            elif head.startswith("Processing "):
                m = re.match(r"Processing (\S+): B\((\S+), (\d+),", body)
                if m:
                    seen.setdefault(m.group(1), []).append(ts(line))
                    rounds[m.group(1)] = int(m.group(3))
            elif head.startswith("Requesting s"):
                m = re.match(r"Requesting sync for block (\S+?)( \(retry\))?$", body)
                if m:
                    (retries if m.group(2) else asks).append((ts(line), m.group(1)))
    return commits, seen, asks, retries, rounds


def main():
    logs = sys.argv[1]
    least = float(sys.argv[2]) if len(sys.argv) > 2 else 4.5
    created = {}
    data = {}
    for path in glob.glob(os.path.join(logs, "node-*.log")):
        i = int(re.findall(r"\d+", os.path.basename(path))[0])
        data[i] = load(path)
        with open(path, errors="replace") as fh:
            for line in fh:
                if "] Created " in line and ": B(" in line and " -> " not in line:
                    m = re.search(r"\] Created (\S+): B\((\S+), (\d+),", line)
                    if m:
                        created[m.group(1)] = (ts(line), i, int(m.group(3)))
    # Every fetch of a block the node did not have.
    fetches = []            # (node, digest, asked at, time to the first copy, created at, copies)
    for i, (commits, seen, asks, retries, rounds) in data.items():
        done = set()
        for t, d in asks:
            if d in done:
                continue
            done.add(d)
            times = seen.get(d, [])
            if any(x < t for x in times):
                continue            # it was here already, held back by an older gap
            copies = [x - t for x in times if x >= t]
            born = created.get(d, (None,))[0]
            fetches.append((i, d, t, copies[0] if copies else None, born, copies,
                            sum(1 for tr, dr in retries if dr == d)))
    quick = [f for f in fetches if f[3] is not None and f[3] < 1.0]
    slow = [f for f in fetches if f[3] is None or f[3] >= 1.0]
    print(f"fetches of a block the node did not have: {len(fetches)}; first copy within 1 s: {len(quick)}; "
          f"later or never: {len(slow)} ({100 * len(slow) / max(1, len(fetches)):.2f}%)")
    late = [f for f in fetches if f[4] is not None and f[3] is not None and f[2] + f[3] - f[4] > 4.0]
    print(f"   of the slow ones, first copy 5 s after the block was created (the late proposal itself): "
          f"{sum(1 for f in slow if f in late)}")
    hist = Counter(round(f[3], 0) if f[3] is not None else "never" for f in slow)
    print(f"   slow ones by time to the first copy (s): {dict(hist)}")
    hist = Counter(min(len(f[5]), 5) for f in quick)
    print(f"   quick ones by number of copies in all: {dict(sorted(hist.items()))}")
    print()
    # The stalls.
    for i in sorted(data):
        commits, seen, asks, retries, rounds = data[i]
        for (t0, d0, r0), (t1, d1, r1) in zip(commits, commits[1:]):
            if t1 - t0 < least:
                continue
            mine = [f for f in fetches if f[0] == i and t0 - 0.5 <= f[2] <= t1 and (f[3] is None or f[3] >= 1.0)]
            print(f"node {i:2d}  B{r0} -> B{r1}  {clock(t0)} .. {clock(t1)}  stall {t1 - t0:5.2f} s  "
                  f"slow fetches in it: {len(mine)}")
            for _, d, t, first, born, copies, n in mine:
                rnd = created.get(d, (None, None, "?"))[2]
                print(f"      B{rnd} {d[:8]}: created {clock(born) if born else '?'} by node "
                      f"{created.get(d, (None, '?'))[1]}, asked {clock(t)} "
                      f"(+{t - born if born else 0:.2f} s), copies after the request at "
                      f"{', '.join('%.2f' % c for c in copies) or 'none'} s; retries {n}"
                      f"{'; ledger moves %.2f s after the first copy' % (t1 - t - first) if first is not None else ''}")


if __name__ == "__main__":
    main()
