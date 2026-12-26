"""Best QPS at each Recall target from pg_pinecone harness results.

Usage: python3 compare.py <results-dir>

Reads every JSON result file in the directory and prints, per system and per
connection count, the highest wall-clock QPS (`qps_wall`) among the valid
unfiltered sweep points whose Recall@k reaches the target.
"""
import glob
import json
import os
import sys

TARGETS = (0.90, 0.95, 0.99)
ORDER = ["akasicdb_vamana_sq", "akasicdb_hnsw_sq", "akasicdb_hnsw", "pg_pinecone_native", "pgvector_hnsw"]


def load(results_dir):
    systems = {}
    for path in sorted(glob.glob(os.path.join(results_dir, "*.json"))):
        with open(path) as f:
            run = json.load(f)
        systems.update(run["systems"])
    return systems


def width(point):
    sf = point.get("scan_fraction")
    if sf is None:
        return str(point["sweep_value"])
    return f"rescore {point['sweep_value']}, scan_fraction {sf}"


def main():
    systems = load(sys.argv[1])
    names = [n for n in ORDER if n in systems] + sorted(set(systems) - set(ORDER))
    conns = sorted({p["n_conns"] for s in systems.values() for p in s["unfiltered"]["sweep"]})

    print("| System | Build (s) | Max recall |")
    print("| --- | ---: | ---: |")
    for name in names:
        s = systems[name]
        valid = [p for p in s["unfiltered"]["sweep"] if p["valid"]]
        print(f"| {name} | {s['build']['build_seconds']:.1f} | {max(p['recall'] for p in valid):.4f} |")

    for target in TARGETS:
        print(f"\n### Recall@10 >= {target:.2f}\n")
        print("| System | Connections | QPS | Recall | P50 ms | P99 ms | Search width |")
        print("| --- | ---: | ---: | ---: | ---: | ---: | --- |")
        for name in names:
            valid = [p for p in systems[name]["unfiltered"]["sweep"] if p["valid"]]
            for c in conns:
                ok = [p for p in valid if p["n_conns"] == c and p["recall"] >= target]
                if not ok:
                    print(f"| {name} | {c} | not reached | | | | |")
                    continue
                p = max(ok, key=lambda p: p["qps_wall"])
                print(f"| {name} | {c} | {p['qps_wall']:,.0f} | {p['recall']:.3f} | "
                      f"{p['p50_ms']:.2f} | {p['p99_ms']:.2f} | {width(p)} |")


if __name__ == "__main__":
    main()
