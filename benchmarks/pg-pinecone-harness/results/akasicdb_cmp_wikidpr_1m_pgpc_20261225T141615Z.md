# Bench run: akasicdb_cmp_wikidpr_1m_pgpc

- started: 2026-12-25T14:05:50.352810+00:00
- wall time: 623.3s
- machine: {'platform': 'Linux-6.12.0-264.22.1.el10_3.x86_64-x86_64-with-glibc2.39', 'processor': '', 'cpu_model': 'AMD Ryzen 7 9700X 8-Core Processor', 'memory_gb': 60.2, 'cpu_count': 16}
- git SHA: a5b9c0d7bc3f028271d605df8a159a6b185574d6, dirty: False, bench content hash: 40c6174d285a6202, config hash: 30c12e92244454f1, pgvector: 1.0.0
- dataset: real_fd937e5862449934 (n=1000000, dim=768), meta={'kind': 'real', 'artifact': 'wikidpr_768d_1m.npz', 'content': 'dd93ee85811b7494', 'n': 1000000, 'dim': 768, 'n_centers': 1000, 'n_queries': 500, 'n_warmup_pool': 160, 'seed': 42, 'kmeans_sample': 100000, 'kmeans_iters': 15, 'source_meta': {'source': 'facebook/wiki_dpr (DPR-encoded English Wikipedia passages, single-nq encoder)', 'shard_urls': ['https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_0', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_1', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_2', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_3'], 'n_source_vectors': 1681224, 'dim': 768, 'dtype': 'float32', 'n_base': 1000000, 'n_queries': 500, 'n_warmup': 160, 'n_bank': 100000, 'holdout_seed': 42, 'base_content_sha': 'dd93ee85811b7494'}}
- geometry: mean inter-center dist=8.4, mean intra-cluster radius=6.5, ratio=0.775, cluster_impurity=0.0000
- hardness check (cheapest-point unfiltered recall, must be <= 1.0): {'pgvector_hnsw': 0.6974, 'pg_pinecone_native': 0.9584000000000001}

## pgvector_hnsw (hnsw, build_params={'m': 16, 'ef_construction': 64})
- build time: 47.68s, index size: 4094.2 MB, peak backend RSS: 0.0 MB, dropped other indexes first: []

### Unfiltered: latency at target recall
| iter_scan | scan_budget | plan_shape | n_conns | recall@0.90 | recall@0.95 | recall@0.99 |
|---|---|---|---|---|---|---|
| default | default | index_scan:items_pgvector_hnsw_idx | 1 | 0.80 | 1.29 | n/a |
| default | default | index_scan:items_pgvector_hnsw_idx | 4 | 0.96 | 1.45 | n/a |
| default | default | index_scan:items_pgvector_hnsw_idx | 16 | 1.68 | 2.68 | n/a |

### Unfiltered: raw sweep
| sweep_value | iter_scan | scan_budget | scan_frac | n_conns | plan_shape | valid | recall | rows | rescored | budget_capped | p50 ms | p95 ms | p99 ms | QPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.697 | 10.0 | - | - | 0.46 | 0.89 | 1.13 | 2841.0 |
| 10 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.697 | 10.0 | - | - | 0.54 | 1.08 | 1.32 | 9983.0 |
| 10 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.697 | 10.0 | - | - | 1.08 | 2.67 | 3.49 | 20544.2 |
| 20 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.807 | 10.0 | - | - | 0.57 | 1.03 | 1.34 | 2074.5 |
| 20 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.807 | 10.0 | - | - | 0.69 | 1.23 | 1.59 | 7486.0 |
| 20 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.807 | 10.0 | - | - | 1.20 | 3.04 | 4.10 | 14971.9 |
| 40 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.892 | 10.0 | - | - | 0.74 | 1.18 | 1.45 | 1477.2 |
| 40 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.892 | 10.0 | - | - | 0.90 | 1.58 | 1.90 | 5278.6 |
| 40 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.892 | 10.0 | - | - | 1.56 | 3.41 | 4.64 | 10030.9 |
| 80 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.943 | 10.0 | - | - | 1.12 | 1.80 | 2.02 | 934.2 |
| 80 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.943 | 10.0 | - | - | 1.28 | 2.24 | 2.63 | 3377.5 |
| 80 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.943 | 10.0 | - | - | 2.30 | 4.93 | 6.18 | 6393.4 |
| 160 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.973 | 10.0 | - | - | 1.83 | 2.86 | 3.14 | 552.9 |
| 160 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.973 | 10.0 | - | - | 2.01 | 3.27 | 3.64 | 2006.7 |
| 160 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.973 | 10.0 | - | - | 3.92 | 7.95 | 9.66 | 3773.0 |
| 320 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.990 | 10.0 | - | - | 3.06 | 4.84 | 5.29 | 315.1 |
| 320 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.990 | 10.0 | - | - | 3.36 | 5.32 | 5.80 | 1130.8 |
| 320 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.990 | 10.0 | - | - | 6.94 | 12.73 | 16.04 | 2135.0 |

## pg_pinecone_native (pg_pinecone_native, build_params={'seed': 42})
- build time: 18.36s, index size: 136.2 MB, peak backend RSS: 0.0 MB, dropped other indexes first: ['items_pgvector_hnsw_idx']
- calibration (`pinecone.index_calibration`): nprobe=13, pool=100, calib_nprobe=13, calib_pool=100, calib_recall=0.976, calib_samples=200, target_recall=0.950, calib_reached=True, queries_source=rows, queries_count=0
- build phases: scan 2.70 s (RssAnon 3.10 GB), kmeans 6.72 s (3.11 GB), assign 7.05 s (3.24 GB), calibrate 1.64 s (3.25 GB), write 0.23 s (3.25 GB)

### Unfiltered: latency at target recall
| iter_scan | scan_budget | plan_shape | n_conns | recall@0.90 | recall@0.95 | recall@0.99 |
|---|---|---|---|---|---|---|
| default | default sf=0.0 | index_scan:items_pg_pinecone_native_idx | 1 | n/a | n/a | n/a |
| default | default sf=0.0 | index_scan:items_pg_pinecone_native_idx | 4 | n/a | n/a | n/a |
| default | default sf=0.0 | index_scan:items_pg_pinecone_native_idx | 16 | n/a | n/a | n/a |
| default | default sf=0.0076 | index_scan:items_pg_pinecone_native_idx | 1 | n/a | n/a | n/a |
| default | default sf=0.0076 | index_scan:items_pg_pinecone_native_idx | 4 | n/a | n/a | n/a |
| default | default sf=0.0076 | index_scan:items_pg_pinecone_native_idx | 16 | n/a | n/a | n/a |
| default | default sf=0.0116 | index_scan:items_pg_pinecone_native_idx | 1 | n/a | n/a | n/a |
| default | default sf=0.0116 | index_scan:items_pg_pinecone_native_idx | 4 | n/a | n/a | n/a |
| default | default sf=0.0116 | index_scan:items_pg_pinecone_native_idx | 16 | n/a | n/a | n/a |
| default | default sf=0.0156 | index_scan:items_pg_pinecone_native_idx | 1 | n/a | n/a | n/a |
| default | default sf=0.0156 | index_scan:items_pg_pinecone_native_idx | 4 | n/a | n/a | n/a |
| default | default sf=0.0156 | index_scan:items_pg_pinecone_native_idx | 16 | n/a | n/a | n/a |
| default | default sf=0.0246 | index_scan:items_pg_pinecone_native_idx | 1 | n/a | n/a | n/a |
| default | default sf=0.0246 | index_scan:items_pg_pinecone_native_idx | 4 | n/a | n/a | n/a |
| default | default sf=0.0246 | index_scan:items_pg_pinecone_native_idx | 16 | n/a | n/a | n/a |
| default | default sf=0.0366 | index_scan:items_pg_pinecone_native_idx | 1 | n/a | n/a | n/a |
| default | default sf=0.0366 | index_scan:items_pg_pinecone_native_idx | 4 | n/a | n/a | n/a |
| default | default sf=0.0366 | index_scan:items_pg_pinecone_native_idx | 16 | n/a | n/a | n/a |
| default | default sf=0.0496 | index_scan:items_pg_pinecone_native_idx | 1 | n/a | n/a | n/a |
| default | default sf=0.0496 | index_scan:items_pg_pinecone_native_idx | 4 | n/a | n/a | n/a |
| default | default sf=0.0496 | index_scan:items_pg_pinecone_native_idx | 16 | n/a | n/a | n/a |
| default | default sf=0.0746 | index_scan:items_pg_pinecone_native_idx | 1 | n/a | n/a | n/a |
| default | default sf=0.0746 | index_scan:items_pg_pinecone_native_idx | 4 | n/a | n/a | n/a |
| default | default sf=0.0746 | index_scan:items_pg_pinecone_native_idx | 16 | n/a | n/a | n/a |
| default | default sf=0.0996 | index_scan:items_pg_pinecone_native_idx | 1 | n/a | n/a | n/a |
| default | default sf=0.0996 | index_scan:items_pg_pinecone_native_idx | 4 | n/a | n/a | n/a |
| default | default sf=0.0996 | index_scan:items_pg_pinecone_native_idx | 16 | n/a | n/a | n/a |

### Unfiltered: raw sweep
| sweep_value | iter_scan | scan_budget | scan_frac | n_conns | plan_shape | valid | recall | rows | rescored | budget_capped | p50 ms | p95 ms | p99 ms | QPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | None | - | 0.0 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.958 | 10.0 | 100 | - | 0.77 | 0.95 | 1.07 | 1413.9 |
| 0 | None | - | 0.0 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.958 | 10.0 | 100 | - | 0.83 | 1.08 | 1.22 | 4925.7 |
| 0 | None | - | 0.0 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.958 | 10.0 | 100 | - | 2.14 | 4.77 | 5.63 | 5391.3 |
| 3 | None | - | 0.0 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 211 | - | 1.69 | 2.39 | 2.56 | 615.7 |
| 3 | None | - | 0.0 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 211 | - | 1.81 | 2.67 | 2.88 | 2296.3 |
| 3 | None | - | 0.0 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 211 | - | 2.55 | 5.78 | 7.14 | 4311.2 |
| 10 | None | - | 0.0 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 559 | - | 3.25 | 5.39 | 6.04 | 297.4 |
| 10 | None | - | 0.0 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 559 | - | 3.55 | 6.52 | 9.13 | 1088.2 |
| 10 | None | - | 0.0 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 559 | - | 6.58 | 12.69 | 17.35 | 2394.0 |
| 0 | None | - | 0.0076 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 100 | - | 1.04 | 1.27 | 1.43 | 1122.0 |
| 0 | None | - | 0.0076 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 100 | - | 1.02 | 1.25 | 1.58 | 3865.9 |
| 0 | None | - | 0.0076 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 100 | - | 1.41 | 3.40 | 4.33 | 7959.5 |
| 3 | None | - | 0.0076 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 204 | - | 1.06 | 1.53 | 1.67 | 1029.8 |
| 3 | None | - | 0.0076 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 204 | - | 1.04 | 1.51 | 1.62 | 3498.4 |
| 3 | None | - | 0.0076 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 204 | - | 1.88 | 3.59 | 4.39 | 6979.7 |
| 10 | None | - | 0.0076 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 519 | - | 1.89 | 3.08 | 3.37 | 513.3 |
| 10 | None | - | 0.0076 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 519 | - | 2.17 | 3.66 | 4.07 | 1930.3 |
| 10 | None | - | 0.0076 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 519 | - | 3.31 | 6.60 | 9.00 | 3836.8 |
| 0 | None | - | 0.0116 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 100 | - | 0.67 | 0.81 | 0.85 | 1547.6 |
| 0 | None | - | 0.0116 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 100 | - | 0.75 | 0.99 | 1.11 | 5511.8 |
| 0 | None | - | 0.0116 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 100 | - | 1.40 | 2.50 | 2.82 | 9024.3 |
| 3 | None | - | 0.0116 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 210 | - | 1.00 | 1.41 | 1.50 | 983.4 |
| 3 | None | - | 0.0116 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 210 | - | 1.13 | 1.59 | 1.66 | 3608.9 |
| 3 | None | - | 0.0116 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 210 | - | 2.05 | 3.76 | 4.84 | 6592.9 |
| 10 | None | - | 0.0116 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 553 | - | 2.07 | 3.36 | 3.72 | 471.4 |
| 10 | None | - | 0.0116 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 553 | - | 2.23 | 3.73 | 4.07 | 1757.2 |
| 10 | None | - | 0.0116 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 553 | - | 3.72 | 6.45 | 7.86 | 3533.1 |
| 0 | None | - | 0.0156 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 100 | - | 0.72 | 0.85 | 0.90 | 1409.5 |
| 0 | None | - | 0.0156 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 100 | - | 0.80 | 0.97 | 1.16 | 5012.8 |
| 0 | None | - | 0.0156 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 100 | - | 1.50 | 2.74 | 2.93 | 8277.7 |
| 3 | None | - | 0.0156 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 213 | - | 1.11 | 1.56 | 1.63 | 923.3 |
| 3 | None | - | 0.0156 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 213 | - | 1.20 | 1.65 | 1.76 | 3359.8 |
| 3 | None | - | 0.0156 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 213 | - | 2.10 | 3.60 | 4.34 | 6148.8 |
| 10 | None | - | 0.0156 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 572 | - | 2.20 | 3.56 | 3.85 | 447.4 |
| 10 | None | - | 0.0156 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 572 | - | 2.51 | 4.06 | 4.56 | 1650.9 |
| 10 | None | - | 0.0156 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 572 | - | 3.90 | 7.47 | 9.29 | 3329.1 |
| 0 | None | - | 0.0246 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 100 | - | 0.84 | 0.98 | 1.03 | 1197.4 |
| 0 | None | - | 0.0246 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 100 | - | 0.94 | 1.10 | 1.16 | 4270.3 |
| 0 | None | - | 0.0246 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 100 | - | 1.79 | 3.18 | 3.61 | 7099.4 |
| 3 | None | - | 0.0246 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 216 | - | 1.23 | 1.66 | 1.77 | 818.1 |
| 3 | None | - | 0.0246 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 216 | - | 1.39 | 1.89 | 2.04 | 2958.0 |
| 3 | None | - | 0.0246 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 216 | - | 2.37 | 4.13 | 4.86 | 5451.3 |
| 10 | None | - | 0.0246 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 593 | - | 2.42 | 3.84 | 4.11 | 407.2 |
| 10 | None | - | 0.0246 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 593 | - | 2.64 | 4.19 | 4.52 | 1510.6 |
| 10 | None | - | 0.0246 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 593 | - | 4.34 | 7.47 | 9.58 | 3042.3 |
| 0 | None | - | 0.0366 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.990 | 10.0 | 100 | - | 1.01 | 1.18 | 1.27 | 1007.1 |
| 0 | None | - | 0.0366 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.990 | 10.0 | 100 | - | 1.13 | 1.40 | 1.62 | 3575.3 |
| 0 | None | - | 0.0366 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.990 | 10.0 | 100 | - | 2.14 | 3.80 | 4.31 | 5997.7 |
| 3 | None | - | 0.0366 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 218 | - | 1.40 | 1.85 | 1.94 | 715.4 |
| 3 | None | - | 0.0366 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 218 | - | 1.57 | 2.05 | 2.35 | 2580.0 |
| 3 | None | - | 0.0366 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 218 | - | 2.76 | 4.87 | 5.75 | 4748.5 |
| 10 | None | - | 0.0366 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 607 | - | 2.63 | 4.16 | 4.39 | 372.5 |
| 10 | None | - | 0.0366 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 607 | - | 2.86 | 4.49 | 4.70 | 1374.8 |
| 10 | None | - | 0.0366 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 607 | - | 4.67 | 8.29 | 10.29 | 2770.1 |
| 0 | None | - | 0.0496 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.993 | 10.0 | 100 | - | 1.21 | 1.39 | 1.47 | 841.7 |
| 0 | None | - | 0.0496 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.993 | 10.0 | 100 | - | 1.32 | 1.53 | 1.60 | 3053.9 |
| 0 | None | - | 0.0496 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.993 | 10.0 | 100 | - | 2.47 | 4.37 | 4.76 | 5172.8 |
| 3 | None | - | 0.0496 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 219 | - | 1.58 | 2.07 | 2.14 | 630.9 |
| 3 | None | - | 0.0496 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 219 | - | 1.76 | 2.33 | 2.84 | 2282.3 |
| 3 | None | - | 0.0496 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 219 | - | 3.08 | 5.34 | 5.99 | 4202.7 |
| 10 | None | - | 0.0496 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 614 | - | 2.83 | 4.38 | 4.62 | 344.4 |
| 10 | None | - | 0.0496 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 614 | - | 3.08 | 4.73 | 4.99 | 1269.9 |
| 10 | None | - | 0.0496 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 614 | - | 5.26 | 9.42 | 11.12 | 2545.1 |
| 0 | None | - | 0.0746 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 100 | - | 1.53 | 1.74 | 1.83 | 659.1 |
| 0 | None | - | 0.0746 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 100 | - | 1.71 | 1.96 | 2.05 | 2348.3 |
| 0 | None | - | 0.0746 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 100 | - | 3.15 | 5.60 | 6.15 | 4100.8 |
| 3 | None | - | 0.0746 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 220 | - | 1.95 | 2.44 | 2.60 | 515.2 |
| 3 | None | - | 0.0746 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 220 | - | 2.13 | 2.68 | 2.84 | 1869.0 |
| 3 | None | - | 0.0746 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 220 | - | 3.78 | 6.44 | 7.70 | 3443.9 |
| 10 | None | - | 0.0746 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 619 | - | 3.25 | 4.82 | 5.06 | 303.9 |
| 10 | None | - | 0.0746 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 619 | - | 3.47 | 5.23 | 5.54 | 1124.0 |
| 10 | None | - | 0.0746 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 619 | - | 6.23 | 10.19 | 12.33 | 2234.2 |
| 0 | None | - | 0.0996 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.997 | 10.0 | 100 | - | 1.89 | 2.14 | 2.27 | 533.6 |
| 0 | None | - | 0.0996 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.997 | 10.0 | 100 | - | 2.10 | 2.40 | 2.59 | 1925.0 |
| 0 | None | - | 0.0996 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.997 | 10.0 | 100 | - | 3.82 | 6.54 | 7.05 | 3382.8 |
| 3 | None | - | 0.0996 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 220 | - | 2.31 | 2.80 | 2.93 | 433.9 |
| 3 | None | - | 0.0996 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 220 | - | 2.53 | 3.18 | 3.87 | 1580.6 |
| 3 | None | - | 0.0996 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 220 | - | 4.51 | 7.43 | 8.82 | 2917.5 |
| 10 | None | - | 0.0996 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 621 | - | 3.63 | 5.17 | 5.37 | 273.6 |
| 10 | None | - | 0.0996 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 621 | - | 3.89 | 5.60 | 5.97 | 1001.9 |
| 10 | None | - | 0.0996 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 621 | - | 6.88 | 11.28 | 13.64 | 1991.3 |
