# Report: cross-check with pg_pinecone's benchmark harness

- **Measured:** December 25, 2026 (pg_pinecone and pgvector 23:05-23:16, AkasicDB Lite 23:31-23:43, KST); repeated on December 26, 12:01-12:24 KST
- **Method and how to reproduce:** [README.md](README.md)
- **Raw results:** `results/` (the harness's own JSON and Markdown reports), `results/repeat/` (the repeated run)

## Summary

- **Same direction as our own benchmark.** With pg_pinecone's harness, its dataset (wiki_dpr 1M, 768 dimensions) and its settings for pg_pinecone and pgvector, the fastest AkasicDB Lite configuration (`akasicdb_vamana_sq`) had the highest QPS at every Recall target and connection count.
  - At Recall@10 0.95: 2.5 to 2.8 times pg_pinecone and 6.6 to 7.5 times pgvector.
  - At Recall@10 0.99: 2.2 to 2.4 times pg_pinecone. pgvector is at the edge of this target with these settings: its highest Recall was between 0.987 and 0.991, depending on the index build.
- **The gap to pg_pinecone is smaller than in our benchmark,** where it was 3.8 to 4.3 times at Recall 0.95 on Cohere 1M. The dataset, the settings and the measurement method all differ, so the two numbers are not expected to match.
- **Index build:** pg_pinecone built fastest (18.4 seconds), AkasicDB Lite took 32 to 36 seconds and pgvector 47.7 seconds.
- **Repeatable:** A second run on the next day, from a fresh clone of the harness with the patches applied and with `run.sh` as published here, matched the first within 1.8% at every point in the tables below, with the same Recall.
- **Open question, seen again:** AkasicDB Lite HNSW without quantization gained less QPS from 4 to 16 connections than the quantized configurations.

## Search throughput

Best wall-clock QPS (`qps_wall`) among the measured search widths whose Recall@10 reaches the target. The ratio in parentheses is `akasicdb_vamana_sq` divided by that system. All points passed the harness's plan-shape check (an index scan on the index under test).

### Recall@10 0.95

| System | 1 connection | 4 connections | 16 connections |
| --- | ---: | ---: | ---: |
| AkasicDB Lite `akasicdb_vamana_sq` | **4,150** | **13,685** | **24,865** |
| AkasicDB Lite `akasicdb_hnsw_sq` | 2,514 | 8,783 | 16,878 |
| AkasicDB Lite `akasicdb_hnsw` | 2,694 | 7,958 | 11,071 |
| pg_pinecone `pg_pinecone_native` | 1,548 (2.7x) | 5,512 (2.5x) | 9,024 (2.8x) |
| pgvector `pgvector_hnsw` | 553 (7.5x) | 2,007 (6.8x) | 3,773 (6.6x) |

### Recall@10 0.99

| System | 1 connection | 4 connections | 16 connections |
| --- | ---: | ---: | ---: |
| AkasicDB Lite `akasicdb_vamana_sq` | **2,383** | **8,025** | **14,425** |
| AkasicDB Lite `akasicdb_hnsw_sq` | 1,714 | 5,955 | 11,519 |
| AkasicDB Lite `akasicdb_hnsw` | 1,867 | 5,313 | 6,750 |
| pg_pinecone `pg_pinecone_native` | 1,007 (2.4x) | 3,575 (2.2x) | 5,998 (2.4x) |
| pgvector `pgvector_hnsw` | Not reached | Not reached | Not reached |

pgvector's highest Recall@10 in this run was 0.9896, at `hnsw.ef_search = 320`, the widest value in the harness's config. "Not reached" therefore means not reached within this sweep; wider values were not measured. In a later run it reached 0.9908 (see [Repeatability](#repeatability)).

### Recall at the measured points

The sweep is coarse, so the recall of the selected point can be well above the target:

| System | Recall 0.95 target | Recall 0.99 target |
| --- | --- | --- |
| `akasicdb_vamana_sq` | 0.953 (`l_search` 40) | 0.995 (`l_search` 160) |
| `akasicdb_hnsw_sq`, `akasicdb_hnsw` | 0.978 and 0.977 (`ef_search` 80) | 0.994 and 0.993 (`ef_search` 160) |
| `pg_pinecone_native` | 0.953 (`scan_fraction` 0.0116) | 0.990 (`scan_fraction` 0.0366) |
| `pgvector_hnsw` | 0.973 (`ef_search` 160) | - |

The latency of each point (P50, P95, P99) and the Recall 0.90 results are in `results/*.md`, and `python3 compare.py results` prints them as tables.

## Index build

| System | Build time (s) | Index size |
| --- | ---: | --- |
| AkasicDB Lite `akasicdb_hnsw` | 32.3 | Not measured |
| AkasicDB Lite `akasicdb_hnsw_sq` | 35.7 | Not measured |
| AkasicDB Lite `akasicdb_vamana_sq` | 33.2 | Not measured |
| pg_pinecone `pg_pinecone_native` | 18.4 | 130 MiB |
| pgvector `pgvector_hnsw` | 47.7 | 3,905 MiB |

The AkasicDB Lite build times include the wait in `fence_vector_index()` until indexing completes. The harness reads the index size with `pg_relation_size()`, which returns 0 for a `vectoron` index, so the raw results record 0 and the size is not reported here. pg_pinecone keeps only compressed codes in the index and reranks with the original vectors in the table, so its index size is not comparable with that of a graph index.

## Repeatability

The whole measurement was run again on December 26 with `run.sh` from this directory, on a fresh clone of pg_pinecone at `34b06e3` with the four patches applied by `git am`. The harness fingerprint of that run is `29c896f2b580dc17` for both configs.

| System | QPS change at Recall 0.95 (1 / 4 / 16 connections) | QPS change at Recall 0.99 (1 / 4 / 16 connections) | Build time (s) |
| --- | --- | --- | --- |
| `akasicdb_vamana_sq` | +0.5% / +0.9% / +1.0% | -0.4% / -1.3% / -0.7% | 33.2, 33.2 |
| `akasicdb_hnsw_sq` | +0.7% / -1.1% / +0.5% | -1.2% / +0.6% / -0.0% | 35.7, 35.7 |
| `akasicdb_hnsw` | -0.3% / +1.0% / -0.7% | +0.6% / +0.1% / +0.1% | 32.3, 32.1 |
| `pg_pinecone_native` | -0.0% / -0.0% / +0.4% | +0.5% / +0.9% / +0.5% | 18.4, 17.7 |
| `pgvector_hnsw` | +1.8% / +1.2% / +1.1% | Not reached in either run | 47.7, 47.0 |

The selected search widths and their Recall were the same in both runs, except pgvector at Recall 0.95 (0.973 and 0.972, both at `ef_search` 160). pgvector's highest Recall was 0.9896 in the first run and 0.9874 in the second; its parallel HNSW build does not produce the same graph every time. In another run on December 30, on `v2026.12.1-pg18` for AkasicDB Lite, it was 0.9908, which reaches the 0.99 target: 315, 1,134 and 2,160 QPS at 1, 4 and 16 connections. The result files of that run are not in this directory.

## Caveats

1. **Different wire formats.** AkasicDB Lite receives query vectors as text, and pgvector and pg_pinecone receive them in pgvector's binary form (see patch `0002`). Parsing text costs the AkasicDB Lite server more than reading the binary form, so this difference works against AkasicDB Lite.
2. **The first AkasicDB Lite run was not valid.** Without patch `0004`, the client spent 174 µs per query converting the vector to text, and AkasicDB Lite stopped at about 7,400 QPS at 16 connections. Those results were discarded and the AkasicDB Lite side was measured again; the pg_pinecone and pgvector side was not affected and was not measured again.
3. **Client CPU was not recorded.** The harness runs on 4 CPUs. At 16 connections the fastest systems may be limited by the client rather than the server.
4. **pg_pinecone settings.** pg_pinecone uses its default build (calibrated for Recall 0.95) and the `scan_fraction` by `rescore_multiplier` grid of the harness's `local_1m_0.10` config. A build with `target_recall = 0.99` was not measured, so the Recall 0.99 numbers come from the default build with a larger `scan_fraction`.
5. **pgvector settings.** pgvector uses `m = 16`, `ef_construction = 64` from the harness's config, not the `m = 32`, `ef_construction = 128` of our benchmark. This is the likely reason its Recall stays around 0.99 even at the widest `ef_search` here.
6. **Concurrency scaling of AkasicDB Lite HNSW without quantization.** At Recall 0.95, `akasicdb_hnsw` went from 7,958 QPS at 4 connections to 11,071 at 16, while `akasicdb_hnsw_sq` went from 8,783 to 16,878. Our benchmark shows the same pattern on Cohere 1M; its cause has not been found yet.
7. **One host.** Clients and server ran on the same host with separate CPUs, and other containers ran on the host, as in our benchmark; their load was not sampled for this run. No network round trip is included.
8. **QPS ratios compare throughput.** They are not to be restated as latency or cost reductions.
