# Cross-check with pg_pinecone's benchmark harness

The [pg-vector-extensions](../pg-vector-extensions/) benchmark uses our own scripts. As a cross-check, this directory measures AkasicDB Lite, pg_pinecone and pgvector again with the benchmark harness that ships in the pg_pinecone repository ([`bench/vector`](https://github.com/pinecone-io/pg_pinecone/tree/34b06e3/bench/vector), commit `34b06e3`).

The results measured on December 25, 2026, a repeated run on December 26, and how to read them, are in [REPORT.md](REPORT.md).

## What was changed in the harness

The harness supports pgvector and pg_pinecone only. The four patches in [`patches/`](patches/) add AkasicDB Lite and change nothing about how the harness measures:

| Patch | Change |
| --- | --- |
| `0001` | Adds the system kind `akasicdb`. It builds a `vectoron` index (`CREATE INDEX ... USING vectoron ... WITH (options = ...)`), waits with `fence_vector_index()` until indexing completes, and sets the search width with `vectoron.hnsw_ef_search` or `vectoron.vamana_l_search`. When the `vector` extension is not available, the harness runs `CREATE EXTENSION akasicdb CASCADE` instead. Adds the two configs below. |
| `0002` | Sends query vectors and loads the table in pgvector's text form when the `vector` extension is not installed. AkasicDB Lite has its own `vector` type, which does not read pgvector's binary form. pgvector and pg_pinecone still get the binary form. |
| `0003` | Skips `LOAD 'vector'` for the `akasicdb` kind. |
| `0004` | Caches the text form of each query vector. Without it, converting a 768-dimension vector to text took 174 µs of client CPU per query and capped AkasicDB Lite at about 7,400 QPS at 16 connections. |

Recall (tie-aware, against a ground truth computed with numpy), plan-shape validation of every point, warm-up and the duration-based throughput pass are the harness's own code.

pg_pinecone and pgvector use the systems of the harness's `local_1m_0.10` config, unchanged:

| Config | System | Index settings | Search width |
| --- | --- | --- | --- |
| `akasicdb_cmp_wikidpr_1m_pgpc.yaml` | `pgvector_hnsw` | `m = 16`, `ef_construction = 64` | `hnsw.ef_search` 10 to 320 |
| | `pg_pinecone_native` | Defaults (`seed = 42`) | `rescore_multiplier` 0, 3, 10 by `scan_fraction` 0 to 0.0996 |
| `akasicdb_cmp_wikidpr_1m_akasicdb.yaml` | `akasicdb_hnsw` | `m = 16`, `ef_construction = 64` | `vectoron.hnsw_ef_search` 10 to 640 |
| | `akasicdb_hnsw_sq` | Same, `quantization = scalar` | Same |
| | `akasicdb_vamana_sq` | `r = 64`, `l_search = 128`, `quantization = projected_minmax8` | `vectoron.vamana_l_search` 10 to 640 |

All AkasicDB Lite indexes build with `optimizing_threads = 12`. Both configs use k = 10, 500 queries, 1, 4 and 16 connections, and at least 5 seconds of throughput measurement per point.

## Dataset

[wiki_dpr](https://huggingface.co/datasets/facebook/wiki_dpr) passages encoded with the DPR single-nq encoder: 1,000,000 base vectors and 500 queries of 768 dimensions, L2 distance. The harness downloads the shards from `dl.fbaipublicfiles.com` and builds the base set itself. The dataset key (`real_fd937e5862449934`) and the base content hash (`dd93ee85811b7494`) are the same as in pg_pinecone's own `local_1m` runs.

## Environment

The same host and conditions as the pg-vector-extensions benchmark: AMD Ryzen 7 9700X with CPU boost off, PGDATA on NVMe, the server container on 12 logical CPUs with a 40 GiB limit and the harness on the other 4. The server runs with the PostgreSQL settings of that benchmark (`PG_CONF` in `bench.py`), passed on the command line. The harness also tries to set `maintenance_work_mem = 8GB`, `min_wal_size = 1GB` and `max_wal_size = 4GB` through `ALTER SYSTEM`, but command-line settings take precedence over `postgresql.auto.conf`. The effective values, recorded in `pg_settings` of each result, are therefore `maintenance_work_mem = 16GB` and `max_wal_size = 32GB` (source: command line) and `min_wal_size = 1GB` (source: configuration file, from `ALTER SYSTEM`). The `config/postgres` section of each result shows what the harness attempted, not these effective values.

| Product | Image | Digest |
| --- | --- | --- |
| AkasicDB Lite (vectoron 2.1.2) | `docker.graphai.io/graphai/akasicdb-lite:v2026.12.1-pg18` | `sha256:0afb0c8a88bc1bf0bc5ef82d21fccb88e6fda95f197a4384f7d026b2f00fd9bb` |
| pg_pinecone 0.15.0, pgvector 1.0.0 | `pineconeteam/pg_pinecone:0.15.0-pg18` | `sha256:826dafa8b7b7d1218f4570901c3babbceab7be222e266a78dfd727dbab03aa4f` |

pgvector is measured in the pg_pinecone image, as in the harness's own runs.

The AkasicDB Lite results were measured on `graphai/akasicdb-lite:v2026.12.0-pg18`. That tag has been replaced by `v2026.12.1-pg18`, which has no code changes from v2026.12.0.

## How to reproduce

Requirements: Linux, Docker, Python 3 (the results were measured with Python 3.12), `sudo` (to turn CPU boost off and to remove the server's PGDATA), about 9 GB for the dataset cache, and room for PGDATA on the storage under test (the pgvector index alone takes 3.9 GB).

1. Get the harness at the measured commit and apply the patches:

   ```sh
   git clone https://github.com/pinecone-io/pg_pinecone.git
   cd pg_pinecone
   git checkout 34b06e3
   git am /path/to/benchmarks/pg-pinecone-harness/patches/*.patch
   ```

   The harness records a fingerprint of its own files in each result (`stamps.bench_content_hash`). With all four patches applied it is `29c896f2b580dc17`, as in the AkasicDB Lite result of the first run and in both results of the repeated run. The pg_pinecone and pgvector result of the first run was measured before `0004`, which only changes the text form used for AkasicDB Lite, and records `40c6174d285a6202` (patches `0001` to `0003`).

2. Install the harness's Python packages:

   ```sh
   cd bench/vector
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

3. Pull the images and run both configs:

   ```sh
   docker pull pineconeteam/pg_pinecone:0.15.0-pg18
   docker pull docker.graphai.io/graphai/akasicdb-lite:v2026.12.1-pg18
   cd /path/to/benchmarks/pg-pinecone-harness
   PGDATA_PARENT=/path/on/nvme ./run.sh /path/to/pg_pinecone
   ```

   This is how the repeated run in `results/repeat/` was made. `run.sh` first downloads and prepares the dataset, then turns CPU boost off and runs each image in turn in a fresh container. Set `SERVER_CPUS`, `CLIENT_CPUS` and `SERVER_MEM` for another host, and `STOP_CONTAINERS` to stop other containers during the run. Boost and those containers are restored at the end. The script removes only the containers and PGDATA directories it created, and stops with the server log if a server exits or is not ready within `START_TIMEOUT` seconds (default 600). Each run takes about 10 to 12 minutes after the dataset is prepared.

4. Summarize the results:

   ```sh
   python3 compare.py results-new
   ```

## Files

| File | Contents |
| --- | --- |
| `patches/` | The four patches to the harness, including both configs |
| `run.sh` | Runs both configs, one server container at a time |
| `compare.py` | Best QPS at each Recall target from the harness's JSON results |
| `results/*.json`, `results/*.md` | The harness's own result files of the first run. The server container's address is replaced with `<server-container-ip>`. |
| `results/repeat/` | The same files for the repeated run on the next day |
