"""For a run with the nodes logging at debug level (DESIGN.md 15.73): the held-back proposals (core.rs, propose) and
how often each was tried, and the most copies of one block that reached one node. Without --ask-once every try sends a
request for the block to three signers, and every answer is a try.
    python3 storms.py LOGDIR [MIN_TRIES]"""
import os
import re
import sys

logs = sys.argv[1]
least = int(sys.argv[2]) if len(sys.argv) > 2 else 20
held, copies = {}, {}
for name in sorted(os.listdir(logs)):
    if not name.startswith("node-"):
        continue
    with open(f"{logs}/{name}", errors="replace") as fh:
        for line in fh:
            m = re.search(r"T(\d\d:\d\d:\d\d\.\d+)Z.*Proposal for round (\d+) waits for (\S+)", line)
            if m:
                first, last, n = held.get((name, m.group(2), m.group(3)), (m.group(1), m.group(1), 0))
                held[(name, m.group(2), m.group(3))] = (first, m.group(1), n + 1)
                continue
            m = re.search(r"Processing (\S+): B\(", line)
            if m:
                copies[(name, m.group(1))] = copies.get((name, m.group(1)), 0) + 1
tries = sorted(n for _, _, n in held.values())
print(f"held-back proposals {len(held)}, tries: median {tries[len(tries) // 2] if tries else 0}, most "
      f"{tries[-1] if tries else 0}, with {least} tries or more: {sum(1 for n in tries if n >= least)}; most copies of "
      f"one block at one node {max(copies.values(), default=0)}, blocks with 50 copies or more at one node "
      f"{sum(1 for n in copies.values() if n >= 50)}")
for (name, round_, digest), (first, last, n) in sorted(held.items(), key=lambda kv: -kv[1][2]):
    if n >= least:
        print(f"  {name} round {round_}: {n} tries from {first} to {last}, waits for {digest} "
              f"({copies.get((name, digest), 0)} copies)")
