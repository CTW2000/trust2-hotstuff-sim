"""Statistics of the batch p5.py tgtwide (DESIGN.md §15.74): framing that reaches the reputation budget.

For each kept run, replays the reputation changes on node 0's ledger in order and reports, for the T silent nodes
(the framed honest leaders) and the other nodes: the convictions, the time the raw cut sum(b_i (1 - r_i)) first
exceeds the budget, its maximum, the cut after scaling to the budget (D), and the largest voting share that 6 of the
other nodes reach, against the bound (6/31) / (1 - B_rep) of Theorem 1 (0.2151 at B_rep = 0.1).
Run from prototype/benchmark/:
    python3 widestat.py results-p5/tgt_wide_logs/*.tgz
"""
import os
import re
import sys
import tarfile
import tempfile
from datetime import datetime

BUDGET = 0.1
TIME = re.compile(r"^\[(\S+Z)")


def stamp(line):
    m = TIME.match(line)
    return datetime.fromisoformat(m.group(1).replace("Z", "+00:00")).timestamp() if m else None


def one(tgz):
    with tempfile.TemporaryDirectory() as tmp:
        with tarfile.open(tgz) as tar:
            try:
                tar.extractall(tmp, filter="data")
            except TypeError:                                # Python before 3.12: the archive is our own
                tar.extractall(tmp)
        logs = os.path.join(tmp, "logs")
        silent = set()
        for name in os.listdir(logs):
            if not re.match(r"node-\d+\.log$", name):
                continue
            with open(os.path.join(logs, name)) as fh:
                text = fh.read()
            who = re.search(r"Node (\S+) successfully booted", text)
            if who and "Silent leader:" in text:
                silent.add(who.group(1))
        with open(os.path.join(logs, "node-0.log")) as fh:
            lines = fh.read().splitlines()
    base = {}
    for line in lines:
        m = re.search(r"T_tru base weight of (\S+) is (\d+) ppm", line)
        if m:
            base[m.group(1)] = int(m.group(2)) / 1e6
    others = [w for w in base if w not in silent]
    r = {w: 1.0 for w in base}
    start = next((stamp(l) for l in lines if stamp(l) is not None), 0)
    convictions = {"silent": 0, "other": 0}
    first_over, raw_max, share_max = None, 0.0, 0.0
    for line in lines:
        m = re.search(r"G2: reputation of (\S+) is (\d+) ppm", line)
        if m:
            who, new = m.group(1), int(m.group(2)) / 1e6
            if new < r.get(who, 1.0):
                convictions["silent" if who in silent else "other"] += 1
            r[who] = new
            raw = sum(base[w] * (1 - r[w]) for w in base)
            scale = min(1.0, BUDGET / raw) if raw > 0 else 1.0
            left = {w: base[w] - base[w] * (1 - r[w]) * scale for w in base}
            total = sum(left.values())
            top6 = sum(sorted((left[w] for w in others), reverse=True)[:6]) / total
            raw_max = max(raw_max, raw)
            share_max = max(share_max, top6)
            if raw > BUDGET and first_over is None:
                first_over = stamp(line) - start
    floor = sum(1 for w in silent if r[w] <= 0.7 + 1e-9)
    raw = sum(base[w] * (1 - r[w]) for w in base)
    return dict(run=os.path.basename(tgz), silent=len(silent), nodes=len(base), convictions=convictions,
                silent_at_floor_end=floor, raw_cut_max=round(raw_max, 4), raw_cut_end=round(raw, 4),
                scaled_cut_end=round(min(raw, BUDGET), 4), first_over_budget_s=None if first_over is None
                else round(first_over, 1), top6_other_share_max=round(share_max, 4),
                bound=round(6 / len(base) / (1 - BUDGET), 4) if base else None)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(one(path))
