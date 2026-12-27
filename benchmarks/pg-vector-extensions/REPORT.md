# Report: AkasicDB Lite and PostgreSQL vector extensions

- **Measured:** December 24-25, 2026 (Cohere 1M 22:35-02:45, SIFT1M 02:46-05:24, KST)
- **Method and how to reproduce:** [README.md](README.md)
- **Raw results:** `results/sift1m/`, `results/cohere1m/` (full tables in `summary.md`, per-product comparison in `compare.md` of each directory)

> **Pending re-measurement.** A review found two issues in the script that produced these results: the recall tolerance also accepted some neighbors that are not tied (up to recall 0.0051 on Cohere 1M and 0.0001 on SIFT1M), and the client processes did not share one measurement window. Both are fixed in `bench.py`, but the numbers below were measured before the fixes. See "Changes after the published runs" in [README.md](README.md).

## Summary

- **Search throughput:** On both datasets, at all three Recall targets and all three concurrency levels, the fastest AkasicDB Lite configuration had the highest QPS.
  - At Recall@10 0.95 and concurrency 32, it is 1.8 times the QPS of pg_vectorsearch, the fastest of the other extensions, on both SIFT1M and Cohere 1M. It is 4.1 times pgvector on SIFT1M and 3.4 times on Cohere 1M.
  - At Recall@10 0.99 the gap grows: 2.0 and 2.2 times pg_vectorsearch, 6.0 and 4.0 times pgvector.
- **Index build:** AkasicDB Lite HNSW built 15.7 times faster than pgvector HNSW on SIFT1M and 9.0 times faster on Cohere 1M. Against the IVF-based extensions (VectorChord, pg_vectorsearch, pg_pinecone) it is similar or slower; pg_pinecone is the fastest.
- **Index size:** pg_vectorsearch and pg_pinecone keep only compressed codes in the index and rerank with the original vectors from the table, so their indexes are much smaller than those of AkasicDB Lite (pg_pinecone: 1/13 to 1/32). VectorChord also stores vectors in the index, and its size is close to that of AkasicDB Lite.
- **Open question:** On Cohere 1M (768 dimensions), AkasicDB Lite HNSW and Vamana without quantization did not gain QPS from concurrency 8 to 32. The quantized configurations, and all configurations on SIFT1M, scaled as expected.

## Environment

| Item | Value |
| --- | --- |
| CPU | AMD Ryzen 7 9700X (8 cores, 16 threads), CPU boost off, governor `performance` |
| Memory | 60 GiB (server container limit 40 GiB) |
| Storage | NVMe SSD for PGDATA; Docker images and data files on a separate HDD |
| OS | AlmaLinux 10, kernel 6.12, Docker 29.10.1 (cgroup v2) |
| PostgreSQL | 18.7 in the official image of each product, except 18.3 in the VectorChord image (`server_version` in the raw JSON) |
| CPU placement | Server on 12 logical CPUs (0-5, 8-13), clients on 4 (6, 7, 14, 15) |
| Build threads | A budget of 12 (`max_parallel_workers = 12`, `max_parallel_maintenance_workers = 11`). Each product decides how many it uses: pgvectorscale started 4 parallel workers on SIFT1M and 6 on Cohere 1M (its build notices in the raw JSON) |

Other containers ran on the same host at a low load: 14 containers using 3% to 15% of one CPU in total (median 4.6%) when sampled before and after each run. The host state before and after each run is in `env_before` and `env_after` of the raw JSON files. Client CPU use stayed at or below 37% in every measurement at a Recall target, so the clients were not the bottleneck there. The single-run curve points reached at most 46.8% (pg_vectorsearch at width 1 on SIFT1M). The QPS spread of the 3 measurements (maximum / minimum - 1) was at most 2.6% at every point.

## Search throughput

QPS is the median of 3 measurements at the smallest search width that reaches the Recall target. Each row shows the fastest configuration of a product, and the value in parentheses is how many times faster the fastest AkasicDB Lite configuration is. Concurrency 8 and all configurations are in `results/<dataset>/compare.md` and `summary.md`.

### SIFT1M (128 dimensions), concurrency 32

| Product | Recall 0.90 | Recall 0.95 | Recall 0.99 |
| --- | ---: | ---: | ---: |
| AkasicDB Lite (`akasicdb-hnsw-sq`) | **57,362** | **50,294** | **34,492** |
| pg_vectorsearch | 36,428 (1.6x) | 28,088 (1.8x) | 16,891 (2.0x) |
| pg_pinecone | 26,357 (2.2x) | 20,969 (2.4x) | 11,577 (3.0x) |
| pgvector (`halfvec`) | 17,155 (3.3x) | 12,174 (4.1x) | 5,735 (6.0x) |
| VectorChord | 17,472 (3.3x) | 11,553 (4.4x) | 5,182 (6.7x) |
| pgvectorscale | Target miss | Target miss | Target miss |

### SIFT1M (128 dimensions), concurrency 1

| Product | Recall 0.90 | Recall 0.95 | Recall 0.99 |
| --- | ---: | ---: | ---: |
| AkasicDB Lite (`akasicdb-hnsw-sq`) | **9,284** | **7,872** | **5,115** |
| pg_vectorsearch | 4,089 (2.3x) | 3,271 (2.4x) | 2,241 (2.3x) |
| pg_pinecone | 3,365 (2.8x) | 2,754 (2.9x) | 1,498 (3.4x) |
| VectorChord | 2,454 (3.8x) | 1,754 (4.5x) | 857 (6.0x) |
| pgvector (`halfvec`) | 2,250 (4.1x) | 1,635 (4.8x) | 795 (6.4x) |
| pgvectorscale | Target miss | Target miss | Target miss |

### Cohere 1M (768 dimensions), concurrency 32

| Product | Recall 0.90 | Recall 0.95 | Recall 0.99 |
| --- | ---: | ---: | ---: |
| AkasicDB Lite (`akasicdb-vamana-sq`) | **29,992** | **23,941** | **10,977** |
| pg_vectorsearch | 23,414 (1.3x) | 13,081 (1.8x) | 5,030 (2.2x) |
| pgvector (`halfvec`) | 10,457 (2.9x) | 7,094 (3.4x) | 2,770 (4.0x) |
| pg_pinecone | 7,908 (3.8x) | 5,582 (4.3x) | 2,671 (4.1x) |
| VectorChord | 8,308 (3.6x) | 4,394 (5.4x) | 1,154 (9.5x) |
| pgvectorscale | 4,408 (6.8x) | 2,063 (11.6x) | 199 (55.2x) |

### Cohere 1M (768 dimensions), concurrency 1

| Product | Recall 0.90 | Recall 0.95 | Recall 0.99 |
| --- | ---: | ---: | ---: |
| AkasicDB Lite (`akasicdb-vamana-sq`) | **5,008** | **4,046** | **1,983** |
| pg_vectorsearch | 3,059 (1.6x) | 1,835 (2.2x) | 757 (2.6x) |
| pg_pinecone | 1,606 (3.1x) | 1,070 (3.8x) | 464 (4.3x) |
| pgvector | 1,365 (3.7x) | 955 (4.2x) | 375 (5.3x) |
| VectorChord | 1,246 (4.0x) | 683 (5.9x) | 182 (10.9x) |
| pgvectorscale | 527 (9.5x) | 255 (15.8x) | 29 (69.3x) |

For pgvector, the `halfvec` configuration was faster in most cases; the `vector` configuration was faster only at 0.90 and 0.95 on Cohere 1M at concurrency 1. For pg_pinecone, the faster of the default and the `target_recall = 0.99` configuration is shown.

### Latency (P99, concurrency 32, Recall 0.95)

| Product | SIFT1M | Cohere 1M |
| --- | ---: | ---: |
| AkasicDB Lite | 1.24 ms | 2.69 ms |
| pg_vectorsearch | 2.68 ms | 5.50 ms |
| pg_pinecone | 3.26 ms | 12.09 ms |
| pgvector (`halfvec`) | 6.57 ms | 11.21 ms |
| VectorChord | 6.71 ms | 14.16 ms |
| pgvectorscale | Target miss | 28.31 ms |

These were measured in the same runs, for the fastest configuration of each product.

## Index build

| Config | SIFT1M build | SIFT1M index | Cohere 1M build | Cohere 1M index |
| --- | ---: | ---: | ---: | ---: |
| `akasicdb-hnsw` | 8.6 s | 1,000 MiB | 38.3 s | 3,441 MiB |
| `akasicdb-hnsw-sq` | 9.6 s | 1,122 MiB | 41.1 s | 4,173 MiB |
| `akasicdb-hnsw-pq` | 18.6 s | 1,031 MiB | 97.0 s | 3,629 MiB |
| `akasicdb-vamana` | 8.5 s | 748 MiB | 38.1 s | 3,189 MiB |
| `akasicdb-vamana-sq` | 8.7 s | 870 MiB | 40.9 s | 3,358 MiB |
| `akasicdb-vamana-pq` | 16.5 s | 769 MiB | 81.0 s | 3,316 MiB |
| `pgvector-hnsw` | 134.6 s | 966 MiB | 343.3 s | 3,906 MiB |
| `pgvector-hnsw-halfvec` | 120.3 s | 720 MiB | 281.2 s | 2,025 MiB |
| `vectorchord-vchordrq` | 11.8 s | 643 MiB | 28.3 s | 4,114 MiB |
| `pgvectorscale-diskann` | 855.3 s | 558 MiB | 778.1 s | 710 MiB |
| `pg_vectorsearch-prism` | 6.7 s | 70 MiB | 48.4 s | 241 MiB |
| `pg_pinecone-native` | 4.3 s | 56 MiB | 16.8 s | 130 MiB |
| `pg_pinecone-native-r99` | 4.1 s | 57 MiB | 17.7 s | 130 MiB |

The AkasicDB Lite build times include the wait in `fence_vector_index()` until indexing completes. The index size is the growth of the data directory during the build (WAL excluded). The table takes about 0.6 GB for SIFT1M and 4.1 GB for Cohere 1M.

The memory gained during the build is in the raw JSON (`build.peak_mem_bytes`) and in `summary.md`, but it is not used to compare products.
- pgvector's parallel HNSW build reserves shared memory equal to `maintenance_work_mem` (16 GB), so the measurement shows that setting rather than what the build needs.
- For the other products, the value includes `shared_buffers` filled while the build reads the table.

## Caveats

1. **pgvectorscale misses every target on SIFT1M.** With the default storage layout (SBQ), Recall@10 stayed at 0.8197 even with the search width and `diskann.query_rescore` at their maximum (1,000). The same settings reached 0.99 on Cohere 1M, so the problem appears only on the 128-dimension data; its cause was not investigated. The uncompressed `storage_layout = plain` is left out because pgvectorscale 0.9.1 builds it serially (7,109 seconds in a pilot run).
2. **Concurrency scaling of AkasicDB Lite without quantization.** On Cohere 1M, the Recall 0.95 QPS of `akasicdb-hnsw` and `akasicdb-vamana` was 10,917 and 10,955 at concurrency 8, and 10,467 and 10,665 at concurrency 32. Under the same conditions pgvector went from 5,625 to 6,444, and the SQ and PQ configurations of AkasicDB Lite went from 16,000-21,000 to 19,000-24,000. As a result, at Recall 0.99 and concurrency 32 these two configurations (3,968 and 3,569) are slower than pg_vectorsearch (5,030). The cause has not been found yet. On 768-dimension data, "faster" therefore applies only to the quantized configurations.
3. **Search width means different things per product.** For graph indexes it is the candidate list size (`ef_search`, `l_search` and so on); for IVF indexes it is the number or fraction of lists probed. Products are compared at the same Recall, not at the same width.
4. **Index size of pg_vectorsearch and pg_pinecone.** Both keep only compressed codes in the index and rerank with the original vectors in the table. A smaller index does not by itself mean less memory in use, so these results support no claim about index size or memory savings.
5. **One host, one node.** Clients and server ran on the same host with separate CPUs. No network round trip is included.
6. **QPS ratios compare throughput.** They are not to be restated as latency or cost reductions. For latency, use the measured values above.

## Cross-check with pg_pinecone's harness

AkasicDB Lite, pg_pinecone and pgvector were also measured with the benchmark harness in the pg_pinecone repository, on its wiki_dpr 1M dataset (768 dimensions) and with its settings for pg_pinecone and pgvector. The AkasicDB Lite Vamana SQ configuration again had the highest QPS at every Recall target and connection count: at Recall 0.95, 2.5 to 2.8 times pg_pinecone and 6.6 to 7.5 times pgvector. The method and results are in [../pg-pinecone-harness/](../pg-pinecone-harness/REPORT.md).

## Earlier measurement

A SIFT1M pilot run was made first on the same host with PGDATA on a spinning disk (HDD). After moving to NVMe and measuring again, search QPS was the same within 1%, and only the build times changed a lot (AkasicDB Lite HNSW from 91.1 seconds to 8.6 seconds). The pilot results are not part of this report.
