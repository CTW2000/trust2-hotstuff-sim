"""Short runs before the remaining batches (DESIGN.md 15.71): one cell of every kind of rmain.py that the last batch
did not exercise, 30 s each, into results-rmain-smoke. Run from prototype/benchmark/:  python3 rest_smoke.py"""
import os
import shutil

os.environ["TTRU_OUT"] = "results-rmain-smoke"
import p5
import rmain

if __name__ == "__main__":
    os.environ["TTRU_OUT"] = rmain.OUT = p5.OUT = "results-rmain-smoke"   # importing rmain set it for its batch
    shutil.rmtree(rmain.OUT, ignore_errors=True)
    for only in ("A-Q1-trust2", "A-S10-none", "A-P10-aptos", "A-B10-failed", "B-silent-all-trust2",
                 "B-framers-next-failed", "C-P10-aptos5", "D-silent-trust2-1e2"):
        rmain.main(blocks=(1,), duration=30, only=only)
