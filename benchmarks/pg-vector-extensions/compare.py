"""Fastest configuration of each product at each Recall@10 target, and how
many times faster the fastest AkasicDB configuration is.

    python compare.py results/sift1m [concurrency]

A product is reported as a target miss only when a run of it completed and
measured a highest recall below the target, and as failed when no run of it
completed. A ratio is printed only when both AkasicDB and the other product
reached the target.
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
products = sorted({r["product"] for r in rows})

for t in [str(x) for x in meta["args"]["targets"]]:
    best = {}   # product -> (config, qps, p99, recall) of its fastest run that reached t
    miss = {}   # product -> highest recall of its completed runs that missed t
    for r in rows:
        p = r["product"]
        e = r.get("targets", {}).get(t) if r.get("status") == "ok" else None
        if e is None:
            continue  # failed run: neither a result nor a miss
        if e["status"] == "target_miss":
            miss[p] = max(miss.get(p, 0.0), e["best_recall"])
            continue
        q = e["runs"][conc]["qps_median"]
        if p not in best or q > best[p][1]:
            best[p] = (r["config"], q, e["runs"][conc]["p99_ms_median"], e["recall"])
    ak = best.get("akasicdb")
    print(f"\n### Recall@10 >= {t}, c={conc}")
    print("| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |")
    print("|---|---|---:|---:|---:|---:|")
    for p in sorted(products, key=lambda p: -(best[p][1] if p in best else 0)):
        label = LABEL.get(p, p)
        if p in best:
            b = best[p]
            ratio = f"{ak[1] / b[1]:.1f}x" if ak and p != "akasicdb" else ""
            print(f"| {label} | {b[0]} | {b[3]:.4f} | {b[1]:,.0f} | {b[2]:.2f} | {ratio} |")
        elif p in miss:
            print(f"| {label} | target miss (best {miss[p]:.4f}) | | | | |")
        else:
            print(f"| {label} | failed (see the raw JSON) | | | | |")
