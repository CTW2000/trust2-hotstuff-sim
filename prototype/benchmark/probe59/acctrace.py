"""Timeline around every AT accusation of a run: who proposed, who timed out, who was in which epoch.

The runs of another batch: ACC_OUT=results-pilot60 ACC_LOGS=pilot_logs python3 probe59/acctrace.py <tag> ..."""
import glob, json, os, re, sys, tarfile, tempfile, shutil
from collections import defaultdict
from datetime import datetime

OUT, LOGS = os.environ.get("ACC_OUT", "results-trial"), os.environ.get("ACC_LOGS", "trial_logs")

def ts(line):
    return datetime.fromisoformat(line[1:24]).timestamp()

def trace(path, facts, span=4):
    f = json.load(open(facts))
    names = {v: int(k) for k, v in f["names"].items()}
    d = tempfile.mkdtemp()
    with tarfile.open(path) as tar:
        tar.extractall(d)
    proposed, timeouts, entered, acc_at, misc = defaultdict(list), defaultdict(list), defaultdict(list), {}, []
    t0 = None
    for log in glob.glob(d + "/logs/node-*.log"):
        node = int(re.search(r"node-(\d+)", log).group(1))
        with open(log) as fh:
            for line in fh:
                if "] Proposed B" in line:
                    m = re.search(r"Proposed B(\d+) at epoch (\d+)", line)
                    proposed[int(m.group(1))].append((ts(line), node, int(m.group(2))))
                elif "] Timeout reached for round " in line:
                    timeouts[int(line.rsplit(" ", 1)[1])].append((ts(line), node))
                elif "] Entered epoch " in line:
                    m = re.search(r"Entered epoch (\d+) at round (\d+) \(terminal block B(\d+)\)", line)
                    entered[int(m.group(1))].append((ts(line), node, int(m.group(2)), int(m.group(3))))
                elif node == 0 and "G2: accusation of round" in line:
                    m = re.search(r"accusation of round (\d+) led by (\S+)", line)
                    acc_at[int(m.group(1))] = (ts(line), m.group(2))
                elif "WARN" in line and "Timeout reached" not in line:
                    misc.append((ts(line), node, line.split("] ", 1)[1].strip()[:110]))
    shutil.rmtree(d, ignore_errors=True)
    base = min(t for v in proposed.values() for t, _, _ in v)
    led = {int(k): set(v) for k, v in f["led"].items()}
    for R, name in f["accusations"]:
        accused = names.get(name)
        # the epoch around R
        term = sorted({(e, v[0][3]) for e, v in entered.items()})
        before = [(e, t) for e, t in term if t <= R]
        after = [(e, t) for e, t in term if t > R]
        print(f"\n=== {path.split('/')[-1]}: accusation of round {R}, against node {accused} ({name}); "
              f"last terminal block before it: {before[-1] if before else None} (epoch entered, terminal round); next: {after[0] if after else None}")
        for r in range(R - span, R + span + 1):
            ps = "; ".join(f"node {n} at {t - base:.3f} (epoch {e})" for t, n, e in sorted(proposed.get(r, [])))
            to = sorted(timeouts.get(r, []))
            tos = f"{len(to)} nodes time out {to[0][0] - base:.3f}-{to[-1][0] - base:.3f}" if to else "no timeout"
            mark = "  <-- accused round" if r == R else ""
            print(f"  round {r}: proposed by [{ps or 'nobody'}]; {tos}{mark}")
        for e, v in sorted(entered.items()):
            v = sorted(v)
            if any(abs(t - (base + 0)) >= 0 for t, *_ in v) and before and e in (before[-1][0], before[-1][0] + 1, before[-1][0] - 0):
                first, last = v[0], v[-1]
                acc_t = [t for t, n, _, _ in v if n == accused]
                rounds = sorted({r for _, _, r, _ in v})
                print(f"  epoch {e} (terminal B{v[0][3]}): entered by {len(v)} nodes from {first[0] - base:.3f} (node {first[1]}) to {last[0] - base:.3f}; "
                      f"at rounds {rounds}; the accused entered at {acc_t[0] - base:.3f}" if acc_t else f"  epoch {e}: accused never entered")
        ws = [(t, n, m) for t, n, m in misc if abs(t - min(tt for tt, _ in timeouts.get(R, [(acc_at.get(R, (base,))[0], 0)]))) < 2.5]
        for t, n, m in sorted(ws)[:12]:
            print(f"    warn {t - base:.3f} node {n}: {m}")
        if R in acc_at:
            print(f"  the accusation reached the ledger of node 0 at {acc_at[R][0] - base:.3f}")
        print(f"  the accused node proposed in rounds near: {sorted(r for r in led.get(accused, ()) if abs(r - R) <= 30)}")

if __name__ == "__main__":
    for tag in sys.argv[1:]:
        trace(f"{OUT}/{LOGS}/{tag}.tgz", f"{OUT}/facts/{tag}.json")
