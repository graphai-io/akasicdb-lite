# Bench run: akasicdb_cmp_wikidpr_1m_pgpc

- started: 2026-12-26T03:01:43.510524+00:00
- wall time: 618.6s
- machine: {'platform': 'Linux-6.12.0-264.22.1.el10_3.x86_64-x86_64-with-glibc2.39', 'processor': '', 'cpu_model': 'AMD Ryzen 7 9700X 8-Core Processor', 'memory_gb': 60.2, 'cpu_count': 16}
- git SHA: f6f6d7109172962fd785bbdd61d952b423ccb4e1, dirty: False, bench content hash: 29c896f2b580dc17, config hash: 30c12e92244454f1, pgvector: 1.0.0
- dataset: real_fd937e5862449934 (n=1000000, dim=768), meta={'kind': 'real', 'artifact': 'wikidpr_768d_1m.npz', 'content': 'dd93ee85811b7494', 'n': 1000000, 'dim': 768, 'n_centers': 1000, 'n_queries': 500, 'n_warmup_pool': 160, 'seed': 42, 'kmeans_sample': 100000, 'kmeans_iters': 15, 'source_meta': {'source': 'facebook/wiki_dpr (DPR-encoded English Wikipedia passages, single-nq encoder)', 'shard_urls': ['https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_0', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_1', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_2', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_3'], 'n_source_vectors': 1681224, 'dim': 768, 'dtype': 'float32', 'n_base': 1000000, 'n_queries': 500, 'n_warmup': 160, 'n_bank': 100000, 'holdout_seed': 42, 'base_content_sha': 'dd93ee85811b7494'}}
- geometry: mean inter-center dist=8.4, mean intra-cluster radius=6.5, ratio=0.775, cluster_impurity=0.0000
- hardness check (cheapest-point unfiltered recall, must be <= 1.0): {'pgvector_hnsw': 0.6946000000000001, 'pg_pinecone_native': 0.9584000000000001}

## pgvector_hnsw (hnsw, build_params={'m': 16, 'ef_construction': 64})
- build time: 46.98s, index size: 4094.2 MB, peak backend RSS: 0.0 MB, dropped other indexes first: []

### Unfiltered: latency at target recall
| iter_scan | scan_budget | plan_shape | n_conns | recall@0.90 | recall@0.95 | recall@0.99 |
|---|---|---|---|---|---|---|
| default | default | index_scan:items_pgvector_hnsw_idx | 1 | 0.79 | 1.21 | n/a |
| default | default | index_scan:items_pgvector_hnsw_idx | 4 | 0.93 | 1.42 | n/a |
| default | default | index_scan:items_pgvector_hnsw_idx | 16 | 1.72 | 2.56 | n/a |

### Unfiltered: raw sweep
| sweep_value | iter_scan | scan_budget | scan_frac | n_conns | plan_shape | valid | recall | rows | rescored | budget_capped | p50 ms | p95 ms | p99 ms | QPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.695 | 10.0 | - | - | 0.46 | 0.86 | 1.13 | 2895.6 |
| 10 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.695 | 10.0 | - | - | 0.51 | 1.02 | 1.24 | 10337.2 |
| 10 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.695 | 10.0 | - | - | 1.00 | 2.22 | 3.12 | 20780.9 |
| 20 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.813 | 10.0 | - | - | 0.56 | 1.01 | 1.22 | 2093.7 |
| 20 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.813 | 10.0 | - | - | 0.67 | 1.23 | 1.56 | 7508.5 |
| 20 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.813 | 10.0 | - | - | 1.16 | 2.83 | 3.74 | 14917.6 |
| 40 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.890 | 10.0 | - | - | 0.72 | 1.17 | 1.41 | 1487.3 |
| 40 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.890 | 10.0 | - | - | 0.84 | 1.51 | 1.94 | 5422.9 |
| 40 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.890 | 10.0 | - | - | 1.59 | 3.56 | 4.50 | 10210.9 |
| 80 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.946 | 10.0 | - | - | 1.10 | 1.72 | 2.05 | 935.0 |
| 80 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.946 | 10.0 | - | - | 1.30 | 2.29 | 2.65 | 3406.8 |
| 80 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.946 | 10.0 | - | - | 2.31 | 4.91 | 6.20 | 6408.7 |
| 160 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.972 | 10.0 | - | - | 1.79 | 2.79 | 3.10 | 562.5 |
| 160 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.972 | 10.0 | - | - | 2.03 | 3.36 | 3.98 | 2030.3 |
| 160 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.972 | 10.0 | - | - | 3.84 | 7.91 | 11.15 | 3813.4 |
| 320 | None | - | - | 1 | index_scan:items_pgvector_hnsw_idx | ok | 0.987 | 10.0 | - | - | 3.03 | 4.76 | 5.24 | 318.6 |
| 320 | None | - | - | 4 | index_scan:items_pgvector_hnsw_idx | ok | 0.987 | 10.0 | - | - | 3.37 | 5.27 | 6.05 | 1142.5 |
| 320 | None | - | - | 16 | index_scan:items_pgvector_hnsw_idx | ok | 0.987 | 10.0 | - | - | 6.83 | 12.81 | 14.57 | 2149.5 |

## pg_pinecone_native (pg_pinecone_native, build_params={'seed': 42})
- build time: 17.72s, index size: 136.2 MB, peak backend RSS: 0.0 MB, dropped other indexes first: ['items_pgvector_hnsw_idx']
- calibration (`pinecone.index_calibration`): nprobe=13, pool=100, calib_nprobe=13, calib_pool=100, calib_recall=0.976, calib_samples=200, target_recall=0.950, calib_reached=True, queries_source=rows, queries_count=0
- build phases: scan 2.78 s (RssAnon 3.10 GB), kmeans 6.58 s (3.11 GB), assign 6.63 s (3.24 GB), calibrate 1.48 s (3.25 GB), write 0.23 s (3.25 GB)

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
| 0 | None | - | 0.0 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.958 | 10.0 | 100 | - | 0.75 | 0.94 | 1.06 | 1514.6 |
| 0 | None | - | 0.0 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.958 | 10.0 | 100 | - | 0.94 | 1.30 | 1.40 | 5434.4 |
| 0 | None | - | 0.0 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.958 | 10.0 | 100 | - | 1.63 | 2.93 | 3.55 | 8852.3 |
| 3 | None | - | 0.0 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 211 | - | 1.10 | 1.65 | 1.79 | 976.6 |
| 3 | None | - | 0.0 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 211 | - | 1.24 | 1.87 | 2.00 | 3548.4 |
| 3 | None | - | 0.0 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 211 | - | 2.14 | 3.87 | 4.95 | 6505.1 |
| 10 | None | - | 0.0 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 559 | - | 2.15 | 3.54 | 3.81 | 468.2 |
| 10 | None | - | 0.0 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 559 | - | 2.41 | 4.08 | 4.38 | 1740.1 |
| 10 | None | - | 0.0 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.959 | 10.0 | 559 | - | 3.91 | 7.18 | 8.73 | 3471.1 |
| 0 | None | - | 0.0076 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 100 | - | 0.64 | 0.77 | 0.80 | 1697.7 |
| 0 | None | - | 0.0076 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 100 | - | 0.66 | 0.79 | 0.83 | 6060.4 |
| 0 | None | - | 0.0076 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 100 | - | 1.27 | 2.24 | 2.58 | 9902.7 |
| 3 | None | - | 0.0076 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 204 | - | 0.98 | 1.45 | 1.59 | 1072.9 |
| 3 | None | - | 0.0076 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 204 | - | 1.01 | 1.51 | 1.70 | 3947.8 |
| 3 | None | - | 0.0076 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 204 | - | 1.79 | 3.22 | 4.06 | 7198.4 |
| 10 | None | - | 0.0076 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 519 | - | 1.91 | 3.08 | 3.45 | 518.0 |
| 10 | None | - | 0.0076 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 519 | - | 2.09 | 3.34 | 3.87 | 1925.6 |
| 10 | None | - | 0.0076 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.921 | 10.0 | 519 | - | 3.43 | 6.28 | 7.93 | 3853.1 |
| 0 | None | - | 0.0116 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 100 | - | 0.68 | 0.80 | 0.85 | 1547.1 |
| 0 | None | - | 0.0116 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 100 | - | 0.72 | 0.86 | 0.91 | 5510.5 |
| 0 | None | - | 0.0116 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 100 | - | 1.36 | 2.34 | 2.71 | 9056.8 |
| 3 | None | - | 0.0116 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 210 | - | 1.03 | 1.45 | 1.53 | 988.6 |
| 3 | None | - | 0.0116 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 210 | - | 1.16 | 1.69 | 2.14 | 3622.5 |
| 3 | None | - | 0.0116 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 210 | - | 1.93 | 3.39 | 4.05 | 6607.6 |
| 10 | None | - | 0.0116 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 553 | - | 2.10 | 3.41 | 3.73 | 478.0 |
| 10 | None | - | 0.0116 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 553 | - | 2.31 | 3.84 | 4.34 | 1770.6 |
| 10 | None | - | 0.0116 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.953 | 10.0 | 553 | - | 3.66 | 7.02 | 8.61 | 3540.2 |
| 0 | None | - | 0.0156 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 100 | - | 0.72 | 0.85 | 0.93 | 1413.2 |
| 0 | None | - | 0.0156 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 100 | - | 0.79 | 0.94 | 0.98 | 5075.1 |
| 0 | None | - | 0.0156 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 100 | - | 1.51 | 2.63 | 2.88 | 8299.8 |
| 3 | None | - | 0.0156 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 213 | - | 1.09 | 1.53 | 1.60 | 927.3 |
| 3 | None | - | 0.0156 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 213 | - | 1.20 | 1.68 | 1.94 | 3375.6 |
| 3 | None | - | 0.0156 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 213 | - | 2.07 | 3.60 | 4.32 | 6202.7 |
| 10 | None | - | 0.0156 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 572 | - | 2.22 | 3.59 | 3.90 | 449.7 |
| 10 | None | - | 0.0156 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 572 | - | 2.38 | 3.88 | 4.29 | 1657.3 |
| 10 | None | - | 0.0156 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.970 | 10.0 | 572 | - | 3.94 | 6.69 | 8.05 | 3345.3 |
| 0 | None | - | 0.0246 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 100 | - | 0.82 | 0.97 | 1.01 | 1210.8 |
| 0 | None | - | 0.0246 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 100 | - | 0.93 | 1.22 | 1.34 | 4333.9 |
| 0 | None | - | 0.0246 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 100 | - | 1.74 | 3.02 | 3.42 | 7096.8 |
| 3 | None | - | 0.0246 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 216 | - | 1.23 | 1.65 | 1.71 | 823.5 |
| 3 | None | - | 0.0246 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 216 | - | 1.37 | 1.89 | 2.33 | 2969.6 |
| 3 | None | - | 0.0246 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 216 | - | 2.42 | 4.09 | 4.83 | 5471.9 |
| 10 | None | - | 0.0246 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 593 | - | 2.40 | 3.86 | 4.04 | 406.7 |
| 10 | None | - | 0.0246 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 593 | - | 2.59 | 4.16 | 4.44 | 1505.1 |
| 10 | None | - | 0.0246 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.983 | 10.0 | 593 | - | 4.34 | 7.83 | 9.87 | 3056.2 |
| 0 | None | - | 0.0366 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.990 | 10.0 | 100 | - | 1.00 | 1.15 | 1.20 | 1012.5 |
| 0 | None | - | 0.0366 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.990 | 10.0 | 100 | - | 1.12 | 1.33 | 1.56 | 3606.3 |
| 0 | None | - | 0.0366 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.990 | 10.0 | 100 | - | 2.10 | 3.74 | 4.22 | 6026.8 |
| 3 | None | - | 0.0366 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 218 | - | 1.39 | 1.85 | 1.95 | 722.2 |
| 3 | None | - | 0.0366 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 218 | - | 1.54 | 2.04 | 2.13 | 2584.8 |
| 3 | None | - | 0.0366 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 218 | - | 2.75 | 4.59 | 5.65 | 4797.0 |
| 10 | None | - | 0.0366 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 607 | - | 2.62 | 4.10 | 4.34 | 376.6 |
| 10 | None | - | 0.0366 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 607 | - | 2.81 | 4.44 | 4.69 | 1383.6 |
| 10 | None | - | 0.0366 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.991 | 10.0 | 607 | - | 4.81 | 7.88 | 9.36 | 2787.8 |
| 0 | None | - | 0.0496 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.993 | 10.0 | 100 | - | 1.15 | 1.32 | 1.39 | 866.2 |
| 0 | None | - | 0.0496 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.993 | 10.0 | 100 | - | 1.32 | 1.52 | 1.60 | 3065.4 |
| 0 | None | - | 0.0496 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.993 | 10.0 | 100 | - | 2.44 | 4.04 | 4.50 | 5238.0 |
| 3 | None | - | 0.0496 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 219 | - | 1.59 | 2.09 | 2.19 | 644.7 |
| 3 | None | - | 0.0496 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 219 | - | 1.72 | 2.23 | 2.31 | 2291.3 |
| 3 | None | - | 0.0496 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 219 | - | 2.98 | 5.48 | 6.19 | 4253.9 |
| 10 | None | - | 0.0496 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 614 | - | 2.82 | 4.38 | 4.57 | 346.9 |
| 10 | None | - | 0.0496 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 614 | - | 3.06 | 4.74 | 5.00 | 1286.5 |
| 10 | None | - | 0.0496 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.994 | 10.0 | 614 | - | 5.18 | 8.73 | 10.48 | 2567.7 |
| 0 | None | - | 0.0746 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 100 | - | 1.49 | 1.70 | 1.79 | 672.0 |
| 0 | None | - | 0.0746 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 100 | - | 1.68 | 1.91 | 1.97 | 2389.6 |
| 0 | None | - | 0.0746 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 100 | - | 3.13 | 5.43 | 6.16 | 4092.5 |
| 3 | None | - | 0.0746 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 220 | - | 1.92 | 2.42 | 2.55 | 524.6 |
| 3 | None | - | 0.0746 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 220 | - | 2.10 | 2.65 | 2.77 | 1880.0 |
| 3 | None | - | 0.0746 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 220 | - | 3.66 | 6.69 | 7.66 | 3492.0 |
| 10 | None | - | 0.0746 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 619 | - | 3.24 | 4.77 | 4.96 | 306.3 |
| 10 | None | - | 0.0746 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 619 | - | 3.49 | 5.27 | 6.00 | 1127.2 |
| 10 | None | - | 0.0746 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.996 | 10.0 | 619 | - | 6.06 | 9.85 | 11.53 | 2250.5 |
| 0 | None | - | 0.0996 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.997 | 10.0 | 100 | - | 1.86 | 2.11 | 2.23 | 546.4 |
| 0 | None | - | 0.0996 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.997 | 10.0 | 100 | - | 2.07 | 2.37 | 2.43 | 1950.7 |
| 0 | None | - | 0.0996 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.997 | 10.0 | 100 | - | 3.75 | 6.51 | 7.20 | 3398.5 |
| 3 | None | - | 0.0996 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 220 | - | 2.26 | 2.77 | 2.89 | 443.6 |
| 3 | None | - | 0.0996 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 220 | - | 2.63 | 3.57 | 4.06 | 1585.9 |
| 3 | None | - | 0.0996 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 220 | - | 4.33 | 7.29 | 9.58 | 2952.5 |
| 10 | None | - | 0.0996 | 1 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 621 | - | 3.59 | 5.15 | 5.34 | 277.1 |
| 10 | None | - | 0.0996 | 4 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 621 | - | 3.84 | 5.60 | 5.95 | 1012.3 |
| 10 | None | - | 0.0996 | 16 | index_scan:items_pg_pinecone_native_idx | ok | 0.998 | 10.0 | 621 | - | 6.87 | 11.44 | 13.42 | 2008.7 |
