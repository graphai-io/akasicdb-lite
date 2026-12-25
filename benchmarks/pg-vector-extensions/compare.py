"""Fastest configuration of each product at each Recall@10 target, and how
many times faster the fastest AkasicDB configuration is.

    python compare.py results/sift1m [concurrency]
"""
import glob
import json
import os
import sys

d = sys.argv[1]
conc = sys.argv[2] if len(sys.argv) > 2 else "32"
LABEL = {"akasicdb": "AkasicDB Lite", "pgvector": "pgvector", "vectorchord": "VectorChord",
         "pgvectorscale": "pgvectorscale", "pg_vectorsearch": "pg_vectorsearch", "pg_pinecone": "pg_pinecone"}
rows = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(d, "*.json"))) if not f.endswith("meta.json")]
meta = json.load(open(os.path.join(d, "meta.json")))
for t in [str(x) for x in meta["args"]["targets"]]:
    best = {}
    for r in rows:
        e = r.get("targets", {}).get(t)
        if not e or e["status"] != "ok":
            best.setdefault(r["product"], None)
            continue
        q = e["runs"][conc]["qps_median"]
        cur = best.get(r["product"])
        if cur is None or q > cur[1]:
            best[r["product"]] = (r["config"], q, e["runs"][conc]["p99_ms_median"], e["recall"])
    ak = best["akasicdb"][1]
    print(f"\n### Recall@10 >= {t}, c={conc}")
    print("| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |")
    print("|---|---|---:|---:|---:|---:|")
    order = sorted(best, key=lambda p: -(best[p][1] if best[p] else 0))
    for p in order:
        b = best[p]
        if b is None:
            miss = max((r.get("targets", {}).get(t, {}).get("best_recall", 0) for r in rows if r["product"] == p), default=0)
            print(f"| {LABEL[p]} | target miss (best {miss:.4f}) | | | | |")
            continue
        ratio = "" if p == "akasicdb" else f"{ak / b[1]:.1f}x"
        print(f"| {LABEL[p]} | {b[0]} | {b[3]:.4f} | {b[1]:,.0f} | {b[2]:.2f} | {ratio} |")
