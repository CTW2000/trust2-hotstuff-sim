"""CPU used by the 12-core scope under protected (observed) transactions (DESIGN.md §15.64): where does the
load of the attestations reach the quota?

Each cell is one Trust 2.0 run of run_local.py as in `p5.py r4` (31 nodes, base network, epochs of 25 rounds,
10,000 tx/s, attestation guard 136 ms), 30 s after a 10 s warm-up, with protected transactions at the given rate.
The reading is that of cpustat.py: the cgroup v2 `cpu.stat` of the nodes' systemd scope 5 s into the measured part
and again 20 s later: cores = usage / 20 s, throttled = share of the scheduler periods in which the quota ran out.
Linux only. Run from prototype/benchmark/:  python3 otxcpu.py [rates...]
"""
import csv
import os
import subprocess
import sys
import time

from cpustat import DURATION, SKIP, WARMUP, WINDOW, cpu_stat, node_pids

OUT = os.path.join(os.environ.get("TTRU_OUT", "results-p5"), "r4_cpu.csv")
NODES = 31
RATES = [int(a) for a in sys.argv[1:]] or [200, 500, 1000, 2000]


def measure(otx_rate):
    args = ["python3", "run_local.py", "--build", "trust2", "--nodes", str(NODES), "--net", "base",
            "--epoch-length", "25", "--rate", "10000", "--warmup", str(WARMUP), "--duration", str(DURATION),
            "--otx-rate", str(otx_rate), "--attest-guard", "136"]
    run = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        start = time.time()
        while len(node_pids()) < NODES:
            if run.poll() is not None or time.time() - start > 300:
                raise RuntimeError("the nodes did not start")
            time.sleep(0.2)
        time.sleep(WARMUP + SKIP)
        _, before = cpu_stat(node_pids()[0])
        time.sleep(WINDOW)
        _, after = cpu_stat(node_pids()[0])
    finally:
        out, _ = run.communicate(timeout=DURATION + WARMUP + 600)
    periods = after["nr_periods"] - before["nr_periods"]
    timeouts = [int(w.replace(",", "")) for line in out.splitlines() if "timed out" in line
                for w in line.split() if w.replace(",", "").isdigit()]
    latency = [line.split(":")[1].strip() for line in out.splitlines() if "End-to-end latency" in line]
    return dict(nodes=NODES, otx_rate=otx_rate,
                cores=round((after["usage_usec"] - before["usage_usec"]) / (WINDOW * 1e6), 2),
                throttled_pct=round(100 * (after["nr_throttled"] - before["nr_throttled"]) / periods, 1) if periods else "",
                timeouts=timeouts[0] if timeouts else 0, e2e_latency=latency[0] if latency else "")


def main():
    rows = []
    for rate in RATES:
        rows.append(measure(rate))
        print(rows[-1], flush=True)
        with open(OUT, "w", newline="") as fh:      # after every cell, so that a failure keeps what was measured
            writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
