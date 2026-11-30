"""Where the clean block-to-commit time goes: created(r) -> created(r+1) -> created(r+2) -> first commit of r."""
import glob, sys, re, tarfile, tempfile, shutil
from collections import Counter, defaultdict
from statistics import mean, median
from multiprocessing import Pool
import latesrc as L

def one(path):
    d = tempfile.mkdtemp()
    with tarfile.open(path) as tar:
        tar.extractall(d)
    created, commit_by = {}, defaultdict(dict)
    timeouts = defaultdict(int)
    for log in glob.glob(d + "/logs/node-*.log"):
        node = int(re.search(r"node-(\d+)", log).group(1))
        with open(log) as fh:
            for line in fh:
                if "] Created B" in line:
                    body = line[line.index("] Created B") + 11:].rstrip()
                    if body.isdigit():
                        created[int(body)] = (L.ts(line), node)
                elif "] Committed B" in line:
                    body = line[line.index("] Committed B") + 13:].rstrip()
                    if body.isdigit():
                        commit_by[int(body)][node] = L.ts(line)
                elif "] Timeout reached for round " in line:
                    timeouts[int(line.rsplit(" ", 1)[1])] += 1
    shutil.rmtree(d, ignore_errors=True)
    rows = []
    for r in sorted(created):
        if not (r + 1 in created and r + 2 in created and r in commit_by):
            continue
        if any(timeouts.get(x, 0) for x in (r, r + 1, r + 2)):
            continue
        c0, c1, c2 = created[r][0], created[r + 1][0], created[r + 2][0]
        first_node, first = min(commit_by[r].items(), key=lambda kv: kv[1])
        ts = sorted(commit_by[r].values())
        own = commit_by[r].get(created[r + 2][1])
        rows.append((c1 - c0, c2 - c1, first - c2, first_node == created[r + 2][1], (own - c2) if own else None,
                     ts[len(ts) // 2] - c2, ts[20] - c2 if len(ts) > 20 else None))
    return rows

if __name__ == "__main__":
    with Pool(8) as pool:
        for a in sys.argv[1:]:
            label, patterns = a.split("=", 1)
            paths = sorted(p for pat in patterns.split(",") for p in glob.glob(pat))
            rows = [x for rs in pool.map(one, paths) for x in rs]
            d3 = [x[2] for x in rows]
            own = [x[4] for x in rows if x[4] is not None]
            hist = Counter(min(int(1000 * x // 10) * 10, 200) for x in d3)
            print(f"{label}: {len(rows)} clean blocks. created r->r+1 mean {1000*mean(x[0] for x in rows):.1f} ms, r+1->r+2 {1000*mean(x[1] for x in rows):.1f}, "
                  f"created(r+2)->first commit of r: mean {1000*mean(d3):.1f} median {1000*median(d3):.1f}; first committer is the author of r+2 in {100*mean(x[3] for x in rows):.0f}%; "
                  f"author of r+2 commits r after {1000*mean(own):.1f} ms (median {1000*median(own):.1f}); median node after {1000*mean(x[5] for x in rows):.1f} ms; 21st node after {1000*mean(x[6] for x in rows if x[6] is not None):.1f} ms")
            print("   first commit after created(r+2), by 10 ms bins:", ", ".join(f"{k}:{100*v/len(d3):.0f}%" for k, v in sorted(hist.items())))
