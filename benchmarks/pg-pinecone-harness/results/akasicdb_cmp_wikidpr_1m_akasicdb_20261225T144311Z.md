# Bench run: akasicdb_cmp_wikidpr_1m_akasicdb

- started: 2026-12-25T14:31:17.180989+00:00
- wall time: 713.7s
- machine: {'platform': 'Linux-6.12.0-264.22.1.el10_3.x86_64-x86_64-with-glibc2.39', 'processor': '', 'cpu_model': 'AMD Ryzen 7 9700X 8-Core Processor', 'memory_gb': 60.2, 'cpu_count': 16}
- git SHA: 8dedd5deea472929bbada5dcdf84d7fd7a2af11f, dirty: False, bench content hash: 29c896f2b580dc17, config hash: bcd866d11f0c7aa6, pgvector: vectoron 2.1.2
- dataset: real_fd937e5862449934 (n=1000000, dim=768), meta={'kind': 'real', 'artifact': 'wikidpr_768d_1m.npz', 'content': 'dd93ee85811b7494', 'n': 1000000, 'dim': 768, 'n_centers': 1000, 'n_queries': 500, 'n_warmup_pool': 160, 'seed': 42, 'kmeans_sample': 100000, 'kmeans_iters': 15, 'source_meta': {'source': 'facebook/wiki_dpr (DPR-encoded English Wikipedia passages, single-nq encoder)', 'shard_urls': ['https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_0', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_1', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_2', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_3'], 'n_source_vectors': 1681224, 'dim': 768, 'dtype': 'float32', 'n_base': 1000000, 'n_queries': 500, 'n_warmup': 160, 'n_bank': 100000, 'holdout_seed': 42, 'base_content_sha': 'dd93ee85811b7494'}}
- geometry: mean inter-center dist=8.4, mean intra-cluster radius=6.5, ratio=0.775, cluster_impurity=0.0000
- hardness check (cheapest-point unfiltered recall, must be <= 1.0): {'akasicdb_hnsw': 0.772, 'akasicdb_hnsw_sq': 0.7574000000000001, 'akasicdb_vamana_sq': 0.7242000000000001}

## akasicdb_hnsw (akasicdb, build_params={'algorithm': 'hnsw', 'm': 16, 'ef_construction': 64, 'optimizing_threads': 12})
- build time: 32.34s, index size: 0.0 MB, peak backend RSS: 0.0 MB, dropped other indexes first: []

### Unfiltered: latency at target recall
| iter_scan | scan_budget | plan_shape | n_conns | recall@0.90 | recall@0.95 | recall@0.99 |
|---|---|---|---|---|---|---|
| default | default | index_scan:items_akasicdb_hnsw_idx | 1 | 0.51 | 0.57 | 0.60 |
| default | default | index_scan:items_akasicdb_hnsw_idx | 4 | 0.66 | 0.65 | 0.91 |
| default | default | index_scan:items_akasicdb_hnsw_idx | 16 | 1.31 | 1.23 | 2.06 |

### Unfiltered: raw sweep
| sweep_value | iter_scan | scan_budget | scan_frac | n_conns | plan_shape | valid | recall | rows | rescored | budget_capped | p50 ms | p95 ms | p99 ms | QPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.772 | 10.0 | - | - | 0.49 | 0.55 | 0.60 | 5018.3 |
| 10 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.772 | 10.0 | - | - | 0.58 | 0.77 | 0.87 | 15690.1 |
| 10 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.772 | 10.0 | - | - | 1.25 | 3.30 | 4.14 | 27306.5 |
| 20 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.872 | 10.0 | - | - | 0.50 | 0.58 | 0.63 | 4342.8 |
| 20 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.872 | 10.0 | - | - | 0.71 | 0.84 | 0.90 | 13526.3 |
| 20 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.872 | 10.0 | - | - | 1.43 | 2.74 | 3.54 | 22260.3 |
| 40 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.937 | 10.0 | - | - | 0.53 | 0.65 | 0.72 | 3539.4 |
| 40 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.937 | 10.0 | - | - | 0.60 | 0.86 | 0.91 | 10937.1 |
| 40 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.937 | 10.0 | - | - | 1.16 | 2.78 | 3.65 | 16902.7 |
| 80 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.977 | 10.0 | - | - | 0.65 | 0.79 | 0.82 | 2694.2 |
| 80 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.977 | 10.0 | - | - | 0.74 | 1.01 | 1.06 | 7958.1 |
| 80 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.977 | 10.0 | - | - | 1.38 | 2.38 | 2.89 | 11071.1 |
| 160 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.993 | 10.0 | - | - | 0.59 | 0.97 | 1.05 | 1866.5 |
| 160 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.993 | 10.0 | - | - | 0.94 | 1.34 | 1.50 | 5313.4 |
| 160 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.993 | 10.0 | - | - | 2.21 | 3.87 | 4.43 | 6750.4 |
| 320 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.998 | 10.0 | - | - | 1.02 | 1.41 | 1.64 | 1207.9 |
| 320 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.998 | 10.0 | - | - | 1.31 | 1.96 | 2.26 | 3325.1 |
| 320 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.998 | 10.0 | - | - | 3.59 | 6.08 | 7.64 | 4071.3 |
| 640 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.999 | 10.0 | - | - | 1.50 | 2.10 | 2.41 | 747.4 |
| 640 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.999 | 10.0 | - | - | 1.98 | 2.97 | 3.38 | 1996.0 |
| 640 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.999 | 10.0 | - | - | 5.90 | 10.28 | 13.26 | 2425.5 |

## akasicdb_hnsw_sq (akasicdb, build_params={'algorithm': 'hnsw', 'm': 16, 'ef_construction': 64, 'quantization': 'scalar', 'optimizing_threads': 12})
- build time: 35.75s, index size: 0.0 MB, peak backend RSS: 0.0 MB, dropped other indexes first: ['items_akasicdb_hnsw_idx']

### Unfiltered: latency at target recall
| iter_scan | scan_budget | plan_shape | n_conns | recall@0.90 | recall@0.95 | recall@0.99 |
|---|---|---|---|---|---|---|
| default | default | index_scan:items_akasicdb_hnsw_sq_idx | 1 | 0.53 | 0.51 | 0.71 |
| default | default | index_scan:items_akasicdb_hnsw_sq_idx | 4 | 0.68 | 0.64 | 0.80 |
| default | default | index_scan:items_akasicdb_hnsw_sq_idx | 16 | 1.14 | 0.84 | 1.31 |

### Unfiltered: raw sweep
| sweep_value | iter_scan | scan_budget | scan_frac | n_conns | plan_shape | valid | recall | rows | rescored | budget_capped | p50 ms | p95 ms | p99 ms | QPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.757 | 10.0 | - | - | 0.49 | 0.57 | 0.60 | 4844.5 |
| 10 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.757 | 10.0 | - | - | 0.57 | 0.75 | 0.82 | 16496.7 |
| 10 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.757 | 10.0 | - | - | 1.31 | 3.83 | 7.12 | 30675.0 |
| 20 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.871 | 10.0 | - | - | 0.52 | 0.60 | 0.64 | 4243.9 |
| 20 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.871 | 10.0 | - | - | 0.67 | 0.80 | 0.84 | 14347.2 |
| 20 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.871 | 10.0 | - | - | 1.41 | 2.89 | 3.87 | 26819.9 |
| 40 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.941 | 10.0 | - | - | 0.55 | 0.68 | 0.71 | 3390.2 |
| 40 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.941 | 10.0 | - | - | 0.70 | 0.87 | 0.94 | 11620.7 |
| 40 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.941 | 10.0 | - | - | 0.76 | 1.62 | 2.16 | 22530.3 |
| 80 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.978 | 10.0 | - | - | 0.39 | 0.52 | 0.58 | 2514.5 |
| 80 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.978 | 10.0 | - | - | 0.47 | 0.87 | 0.98 | 8783.3 |
| 80 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.978 | 10.0 | - | - | 1.11 | 2.02 | 2.90 | 16878.4 |
| 160 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.994 | 10.0 | - | - | 0.81 | 1.07 | 1.16 | 1714.2 |
| 160 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.994 | 10.0 | - | - | 0.91 | 1.29 | 1.47 | 5955.4 |
| 160 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.994 | 10.0 | - | - | 1.38 | 2.60 | 3.29 | 11518.7 |
| 320 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.998 | 10.0 | - | - | 1.08 | 1.56 | 1.70 | 1074.9 |
| 320 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.998 | 10.0 | - | - | 1.06 | 1.55 | 1.77 | 3805.6 |
| 320 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.998 | 10.0 | - | - | 1.97 | 3.95 | 4.62 | 7199.7 |
| 640 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.999 | 10.0 | - | - | 1.50 | 2.18 | 2.55 | 642.9 |
| 640 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.999 | 10.0 | - | - | 1.83 | 2.65 | 3.21 | 2366.8 |
| 640 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.999 | 10.0 | - | - | 3.29 | 6.02 | 7.87 | 4339.2 |

## akasicdb_vamana_sq (akasicdb, build_params={'algorithm': 'vamana', 'r': 64, 'l_search': 128, 'quantization': 'projected_minmax8', 'optimizing_threads': 12})
- build time: 33.20s, index size: 0.0 MB, peak backend RSS: 0.0 MB, dropped other indexes first: ['items_akasicdb_hnsw_sq_idx']

### Unfiltered: latency at target recall
| iter_scan | scan_budget | plan_shape | n_conns | recall@0.90 | recall@0.95 | recall@0.99 |
|---|---|---|---|---|---|---|
| default | default | index_scan:items_akasicdb_vamana_sq_idx | 1 | 0.48 | 0.45 | 0.48 |
| default | default | index_scan:items_akasicdb_vamana_sq_idx | 4 | 0.68 | 0.67 | 0.72 |
| default | default | index_scan:items_akasicdb_vamana_sq_idx | 16 | 1.23 | 0.92 | 1.06 |

### Unfiltered: raw sweep
| sweep_value | iter_scan | scan_budget | scan_frac | n_conns | plan_shape | valid | recall | rows | rescored | budget_capped | p50 ms | p95 ms | p99 ms | QPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.724 | 10.0 | - | - | 0.53 | 0.61 | 0.65 | 4344.0 |
| 10 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.724 | 10.0 | - | - | 0.62 | 0.83 | 0.91 | 14129.9 |
| 10 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.724 | 10.0 | - | - | 1.63 | 3.22 | 4.03 | 25164.9 |
| 20 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.885 | 10.0 | - | - | 0.49 | 0.57 | 0.64 | 4835.5 |
| 20 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.885 | 10.0 | - | - | 0.68 | 0.78 | 0.83 | 15922.6 |
| 20 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.885 | 10.0 | - | - | 1.32 | 2.56 | 3.54 | 29285.8 |
| 40 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.953 | 10.0 | - | - | 0.44 | 0.59 | 0.63 | 4150.4 |
| 40 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.953 | 10.0 | - | - | 0.67 | 0.82 | 0.89 | 13684.9 |
| 40 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.953 | 10.0 | - | - | 0.90 | 1.96 | 2.78 | 24864.9 |
| 80 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.983 | 10.0 | - | - | 0.57 | 0.74 | 0.92 | 3220.9 |
| 80 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.983 | 10.0 | - | - | 0.64 | 0.89 | 0.97 | 10829.9 |
| 80 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.983 | 10.0 | - | - | 0.95 | 1.92 | 2.19 | 19942.5 |
| 160 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.995 | 10.0 | - | - | 0.41 | 0.59 | 0.66 | 2382.8 |
| 160 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.995 | 10.0 | - | - | 0.78 | 1.07 | 1.23 | 8025.1 |
| 160 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.995 | 10.0 | - | - | 1.14 | 2.09 | 2.46 | 14425.4 |
| 320 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.999 | 10.0 | - | - | 0.59 | 0.91 | 1.02 | 1588.7 |
| 320 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.999 | 10.0 | - | - | 0.85 | 1.29 | 1.47 | 5483.7 |
| 320 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.999 | 10.0 | - | - | 1.59 | 2.85 | 3.28 | 9345.7 |
| 640 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 1.000 | 10.0 | - | - | 1.20 | 1.74 | 2.00 | 991.9 |
| 640 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 1.000 | 10.0 | - | - | 1.18 | 1.83 | 2.06 | 3438.2 |
| 640 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 1.000 | 10.0 | - | - | 2.59 | 5.10 | 5.79 | 5804.0 |
