# Bench run: akasicdb_cmp_wikidpr_1m_akasicdb

- started: 2026-12-26T03:12:06.926459+00:00
- wall time: 709.9s
- machine: {'platform': 'Linux-6.12.0-264.22.1.el10_3.x86_64-x86_64-with-glibc2.39', 'processor': '', 'cpu_model': 'AMD Ryzen 7 9700X 8-Core Processor', 'memory_gb': 60.2, 'cpu_count': 16}
- git SHA: f6f6d7109172962fd785bbdd61d952b423ccb4e1, dirty: False, bench content hash: 29c896f2b580dc17, config hash: bcd866d11f0c7aa6, pgvector: vectoron 2.1.2
- dataset: real_fd937e5862449934 (n=1000000, dim=768), meta={'kind': 'real', 'artifact': 'wikidpr_768d_1m.npz', 'content': 'dd93ee85811b7494', 'n': 1000000, 'dim': 768, 'n_centers': 1000, 'n_queries': 500, 'n_warmup_pool': 160, 'seed': 42, 'kmeans_sample': 100000, 'kmeans_iters': 15, 'source_meta': {'source': 'facebook/wiki_dpr (DPR-encoded English Wikipedia passages, single-nq encoder)', 'shard_urls': ['https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_0', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_1', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_2', 'https://dl.fbaipublicfiles.com/dpr/data/wiki_encoded/single/nq/wiki_passages_3'], 'n_source_vectors': 1681224, 'dim': 768, 'dtype': 'float32', 'n_base': 1000000, 'n_queries': 500, 'n_warmup': 160, 'n_bank': 100000, 'holdout_seed': 42, 'base_content_sha': 'dd93ee85811b7494'}}
- geometry: mean inter-center dist=8.4, mean intra-cluster radius=6.5, ratio=0.775, cluster_impurity=0.0000
- hardness check (cheapest-point unfiltered recall, must be <= 1.0): {'akasicdb_hnsw': 0.7727999999999999, 'akasicdb_hnsw_sq': 0.7554, 'akasicdb_vamana_sq': 0.7242000000000001}

## akasicdb_hnsw (akasicdb, build_params={'algorithm': 'hnsw', 'm': 16, 'ef_construction': 64, 'optimizing_threads': 12})
- build time: 32.14s, index size: 0.0 MB, peak backend RSS: 0.0 MB, dropped other indexes first: []

### Unfiltered: latency at target recall
| iter_scan | scan_budget | plan_shape | n_conns | recall@0.90 | recall@0.95 | recall@0.99 |
|---|---|---|---|---|---|---|
| default | default | index_scan:items_akasicdb_hnsw_idx | 1 | 0.51 | 0.51 | 0.70 |
| default | default | index_scan:items_akasicdb_hnsw_idx | 4 | 0.63 | 0.57 | 0.94 |
| default | default | index_scan:items_akasicdb_hnsw_idx | 16 | 0.92 | 1.08 | 1.97 |

### Unfiltered: raw sweep
| sweep_value | iter_scan | scan_budget | scan_frac | n_conns | plan_shape | valid | recall | rows | rescored | budget_capped | p50 ms | p95 ms | p99 ms | QPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.773 | 10.0 | - | - | 0.49 | 0.57 | 0.61 | 5080.8 |
| 10 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.773 | 10.0 | - | - | 0.55 | 0.77 | 0.83 | 15978.2 |
| 10 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.773 | 10.0 | - | - | 1.55 | 3.72 | 5.84 | 27327.6 |
| 20 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.873 | 10.0 | - | - | 0.49 | 0.58 | 0.62 | 4397.4 |
| 20 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.873 | 10.0 | - | - | 0.65 | 0.81 | 0.87 | 13579.3 |
| 20 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.873 | 10.0 | - | - | 0.93 | 3.15 | 4.18 | 22360.8 |
| 40 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.936 | 10.0 | - | - | 0.53 | 0.64 | 0.70 | 3603.3 |
| 40 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.936 | 10.0 | - | - | 0.59 | 0.86 | 0.92 | 10812.6 |
| 40 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.936 | 10.0 | - | - | 0.92 | 2.37 | 2.98 | 16967.0 |
| 80 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.977 | 10.0 | - | - | 0.47 | 0.75 | 0.79 | 2685.7 |
| 80 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.977 | 10.0 | - | - | 0.54 | 0.94 | 1.08 | 8034.8 |
| 80 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.977 | 10.0 | - | - | 1.40 | 2.45 | 2.93 | 10997.2 |
| 160 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.993 | 10.0 | - | - | 0.75 | 1.00 | 1.07 | 1877.3 |
| 160 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.993 | 10.0 | - | - | 1.02 | 1.38 | 1.49 | 5317.0 |
| 160 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.993 | 10.0 | - | - | 2.10 | 3.76 | 4.75 | 6760.1 |
| 320 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.998 | 10.0 | - | - | 0.98 | 1.41 | 1.59 | 1208.1 |
| 320 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.998 | 10.0 | - | - | 1.22 | 1.90 | 2.11 | 3316.4 |
| 320 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.998 | 10.0 | - | - | 3.65 | 6.64 | 8.04 | 4069.1 |
| 640 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_idx | ok | 0.999 | 10.0 | - | - | 1.32 | 2.01 | 2.26 | 747.5 |
| 640 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_idx | ok | 0.999 | 10.0 | - | - | 1.90 | 2.93 | 3.46 | 1992.3 |
| 640 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_idx | ok | 0.999 | 10.0 | - | - | 6.17 | 10.43 | 12.03 | 2422.6 |

## akasicdb_hnsw_sq (akasicdb, build_params={'algorithm': 'hnsw', 'm': 16, 'ef_construction': 64, 'quantization': 'scalar', 'optimizing_threads': 12})
- build time: 35.65s, index size: 0.0 MB, peak backend RSS: 0.0 MB, dropped other indexes first: ['items_akasicdb_hnsw_idx']

### Unfiltered: latency at target recall
| iter_scan | scan_budget | plan_shape | n_conns | recall@0.90 | recall@0.95 | recall@0.99 |
|---|---|---|---|---|---|---|
| default | default | index_scan:items_akasicdb_hnsw_sq_idx | 1 | 0.53 | 0.58 | 0.72 |
| default | default | index_scan:items_akasicdb_hnsw_sq_idx | 4 | 0.65 | 0.61 | 0.74 |
| default | default | index_scan:items_akasicdb_hnsw_sq_idx | 16 | 1.09 | 0.95 | 1.28 |

### Unfiltered: raw sweep
| sweep_value | iter_scan | scan_budget | scan_frac | n_conns | plan_shape | valid | recall | rows | rescored | budget_capped | p50 ms | p95 ms | p99 ms | QPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.755 | 10.0 | - | - | 0.49 | 0.57 | 0.65 | 4923.5 |
| 10 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.755 | 10.0 | - | - | 0.55 | 0.76 | 0.84 | 16767.1 |
| 10 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.755 | 10.0 | - | - | 1.62 | 3.22 | 4.57 | 30703.3 |
| 20 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.874 | 10.0 | - | - | 0.52 | 0.60 | 0.66 | 4149.9 |
| 20 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.874 | 10.0 | - | - | 0.69 | 0.83 | 0.92 | 14265.8 |
| 20 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.874 | 10.0 | - | - | 1.17 | 2.21 | 2.94 | 27226.5 |
| 40 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.940 | 10.0 | - | - | 0.55 | 0.67 | 0.71 | 3427.1 |
| 40 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.940 | 10.0 | - | - | 0.59 | 0.82 | 0.90 | 11667.7 |
| 40 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.940 | 10.0 | - | - | 0.96 | 2.14 | 2.86 | 22607.4 |
| 80 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.978 | 10.0 | - | - | 0.66 | 0.82 | 0.87 | 2531.2 |
| 80 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.978 | 10.0 | - | - | 0.67 | 0.95 | 1.06 | 8687.7 |
| 80 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.978 | 10.0 | - | - | 0.91 | 1.53 | 1.79 | 16970.6 |
| 160 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.994 | 10.0 | - | - | 0.74 | 1.05 | 1.18 | 1693.7 |
| 160 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.994 | 10.0 | - | - | 0.76 | 1.12 | 1.26 | 5992.5 |
| 160 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.994 | 10.0 | - | - | 1.39 | 2.32 | 2.80 | 11516.8 |
| 320 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.998 | 10.0 | - | - | 1.14 | 1.61 | 1.73 | 1060.6 |
| 320 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.998 | 10.0 | - | - | 1.32 | 1.82 | 2.08 | 3870.3 |
| 320 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.998 | 10.0 | - | - | 2.08 | 3.57 | 4.23 | 7197.0 |
| 640 | None | - | - | 1 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.999 | 10.0 | - | - | 1.49 | 2.19 | 2.46 | 647.7 |
| 640 | None | - | - | 4 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.999 | 10.0 | - | - | 1.76 | 2.59 | 2.98 | 2345.7 |
| 640 | None | - | - | 16 | index_scan:items_akasicdb_hnsw_sq_idx | ok | 0.999 | 10.0 | - | - | 3.36 | 6.18 | 7.36 | 4351.8 |

## akasicdb_vamana_sq (akasicdb, build_params={'algorithm': 'vamana', 'r': 64, 'l_search': 128, 'quantization': 'projected_minmax8', 'optimizing_threads': 12})
- build time: 33.21s, index size: 0.0 MB, peak backend RSS: 0.0 MB, dropped other indexes first: ['items_akasicdb_hnsw_sq_idx']

### Unfiltered: latency at target recall
| iter_scan | scan_budget | plan_shape | n_conns | recall@0.90 | recall@0.95 | recall@0.99 |
|---|---|---|---|---|---|---|
| default | default | index_scan:items_akasicdb_vamana_sq_idx | 1 | 0.51 | 0.52 | 0.46 |
| default | default | index_scan:items_akasicdb_vamana_sq_idx | 4 | 0.53 | 0.61 | 0.61 |
| default | default | index_scan:items_akasicdb_vamana_sq_idx | 16 | 1.37 | 1.10 | 1.01 |

### Unfiltered: raw sweep
| sweep_value | iter_scan | scan_budget | scan_frac | n_conns | plan_shape | valid | recall | rows | rescored | budget_capped | p50 ms | p95 ms | p99 ms | QPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.724 | 10.0 | - | - | 0.53 | 0.62 | 0.71 | 4326.3 |
| 10 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.724 | 10.0 | - | - | 0.59 | 0.80 | 0.87 | 14161.7 |
| 10 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.724 | 10.0 | - | - | 1.63 | 3.26 | 4.65 | 25498.5 |
| 20 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.885 | 10.0 | - | - | 0.51 | 0.62 | 0.72 | 4932.9 |
| 20 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.885 | 10.0 | - | - | 0.50 | 0.73 | 0.78 | 16138.2 |
| 20 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.885 | 10.0 | - | - | 1.45 | 2.81 | 3.84 | 29125.6 |
| 40 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.953 | 10.0 | - | - | 0.52 | 0.62 | 0.68 | 4171.8 |
| 40 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.953 | 10.0 | - | - | 0.61 | 0.80 | 0.86 | 13814.0 |
| 40 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.953 | 10.0 | - | - | 1.09 | 2.33 | 3.08 | 25111.2 |
| 80 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.983 | 10.0 | - | - | 0.53 | 0.69 | 0.73 | 3241.7 |
| 80 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.983 | 10.0 | - | - | 0.47 | 0.78 | 0.85 | 10807.1 |
| 80 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.983 | 10.0 | - | - | 0.95 | 2.01 | 2.45 | 19843.0 |
| 160 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.995 | 10.0 | - | - | 0.41 | 0.59 | 0.66 | 2373.3 |
| 160 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.995 | 10.0 | - | - | 0.72 | 1.03 | 1.21 | 7921.3 |
| 160 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.995 | 10.0 | - | - | 1.05 | 1.86 | 2.43 | 14323.6 |
| 320 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.999 | 10.0 | - | - | 0.60 | 0.92 | 1.03 | 1591.3 |
| 320 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.999 | 10.0 | - | - | 0.79 | 1.32 | 1.62 | 5417.1 |
| 320 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 0.999 | 10.0 | - | - | 1.64 | 2.91 | 3.67 | 9302.8 |
| 640 | None | - | - | 1 | index_scan:items_akasicdb_vamana_sq_idx | ok | 1.000 | 10.0 | - | - | 0.95 | 1.51 | 1.71 | 986.4 |
| 640 | None | - | - | 4 | index_scan:items_akasicdb_vamana_sq_idx | ok | 1.000 | 10.0 | - | - | 1.29 | 2.07 | 2.54 | 3474.7 |
| 640 | None | - | - | 16 | index_scan:items_akasicdb_vamana_sq_idx | ok | 1.000 | 10.0 | - | - | 2.51 | 4.66 | 5.44 | 5765.1 |
