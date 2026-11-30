"""For an accused node: when its ledger moved around the accused round (holes), and its epoch entries.

The runs of another batch: ACC_OUT=results-pilot60 ACC_LOGS=pilot_logs python3 probe59/accnode.py <tag> <node> <round>"""
import os, re, sys, tarfile, tempfile, shutil, glob
from datetime import datetime
def ts(line): return datetime.fromisoformat(line[1:24]).timestamp()
tag, node, R = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
d = tempfile.mkdtemp()
with tarfile.open(f"{os.environ.get('ACC_OUT', 'results-trial')}/{os.environ.get('ACC_LOGS', 'trial_logs')}/{tag}.tgz") as tar:
    tar.extractall(d)
base = min(ts(l) for log in glob.glob(d + "/logs/node-*.log") for l in open(log) if "] Proposed B" in l)
led, events = [], []
for line in open(f"{d}/logs/node-{node}.log"):
    if "] Ledger: B" in line:
        led.append((ts(line) - base, int(re.search(r"Ledger: B(\d+)", line).group(1))))
    elif "] Entered epoch" in line or "WARN" in line or "] Proposed B" in line:
        m = line.split("] ", 1)[1].strip()
        r = re.search(r"(?:round |B)(\d+)", m)
        if r and abs(int(r.group(1)) - R) <= 40 or "No weight" in m:
            events.append((ts(line) - base, m[:100]))
shutil.rmtree(d, ignore_errors=True)
print(f"== {tag} node {node}, accused round {R}")
# ledger jumps: times at which several blocks commit at once after a pause
prev_t, prev_r = None, None
for t, r in led:
    if abs(r - R) <= 60 and prev_t is not None and t - prev_t > 0.7:
        print(f"  ledger pause: B{prev_r} at {prev_t:.3f}, then B{r} at {t:.3f} (pause {t - prev_t:.2f} s)")
    prev_t, prev_r = t, r
for t, m in events:
    if any(k in m for k in ("Entered", "No weight", "Proposed")) or f"round {R}" in m or f"round {R-1}" in m:
        print(f"  {t:.3f} {m}")
