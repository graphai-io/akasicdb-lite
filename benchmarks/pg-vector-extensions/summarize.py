"""Prints the result tables of one bench.py output directory as Markdown.

    python summarize.py results/sift1m
"""
import glob
import json
import os
import sys

d = sys.argv[1]
rows = []
for f in sorted(glob.glob(os.path.join(d, "*.json"))):
    if not f.endswith("meta.json"):
        rows.append(json.load(open(f)))
meta = json.load(open(os.path.join(d, "meta.json")))
print(f"Dataset {meta['dataset']}: {meta['n']:,} x {meta['dim']}, {meta['queries']:,} queries, "
      f"{meta['args']['repeats']} runs of {meta['args']['duration']:g} s per point\n")

print("## Build")
print("| config | status | extension | build s | index MiB | added memory GiB | avg cores | load s |")
print("|---|---|---|---:|---:|---:|---:|---:|")
for r in rows:
    b = r.get("build", {})
    mem = b.get("peak_mem_bytes", {}).get("added_anon_shmem", 0)
    print(f"| {r['config']} | {r['status']} | {', '.join(r.get('ext_version', []))} | {b.get('build_s', 0):.1f} | "
          f"{b.get('index_bytes_du', 0) / 2**20:,.0f} | {mem / 2**30:.2f} | {b.get('avg_cpu_cores', 0):.1f} | "
          f"{r.get('load_s', 0):.0f} |")

targets = [str(t) for t in meta["args"]["targets"]]
for t in targets:
    print(f"\n## Recall@10 >= {t}")
    print("| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        e = r.get("targets", {}).get(t)
        if not e:
            print(f"| {r['config']} | {r['status']} | | | | | | | |")
            continue
        if e["status"] != "ok":
            print(f"| {r['config']} | target miss (best {e['best_recall']:.4f}) | | | | | | | |")
            continue
        ru = e["runs"]
        q = lambda c: f"{ru[c]['qps_median']:,.0f}"
        print(f"| {r['config']} | {e['width']} | {e['recall']:.4f} | {q('1')} | {q('8')} | "
              f"{q('32')} [{ru['32']['qps_min']:,.0f}-{ru['32']['qps_max']:,.0f}] | {ru['1']['p95_ms_median']:.2f} | "
              f"{ru['32']['p95_ms_median']:.2f} | {ru['32']['p99_ms_median']:.2f} |")

print("\n## Highest recall with c=32 QPS above 4,500 (curve, one run per width)")
for r in rows:
    c = [p for p in r.get("curve_c32", []) if p["qps"] > 4500]
    if c:
        b = max(c, key=lambda p: p["recall"])
        print(f"- {r['config']}: recall {b['recall']:.4f} at width {b['width']} ({b['qps']:,.0f} QPS)")
    else:
        print(f"- {r['config']}: none")

print("\n## Spread of the runs (max/min - 1), c=1 and c=32")
for r in rows:
    s = []
    for t, e in r.get("targets", {}).items():
        if e.get("status") == "ok":
            a, b = e["runs"]["1"], e["runs"]["32"]
            s.append(f"{t}: {a['qps_max'] / a['qps_min'] - 1:.1%} / {b['qps_max'] / b['qps_min'] - 1:.1%}")
    print(f"- {r['config']}: {'; '.join(s) or 'n/a'}")
