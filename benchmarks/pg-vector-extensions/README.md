# PostgreSQL vector extension benchmark

These scripts compare AkasicDB Lite with five vector search extensions for PostgreSQL on the same host, with the same data and the same PostgreSQL settings.

The results measured on December 27-28, 2026, and how to read them, are in [REPORT.md](REPORT.md).

## Products compared

Every product runs from its official Docker image on PostgreSQL 18.

| Product | Image | Extension version | Index type |
| --- | --- | --- | --- |
| AkasicDB Lite | `docker.graphai.io/graphai/akasicdb-lite:v2026.12.1-pg18` | akasicdb 2026.12.1, vectoron 2.1.2 | Graph (HNSW, Vamana); no quantization, SQ or PQ |
| pgvector | `pgvector/pgvector:pg18` | 1.0.0 | Graph (HNSW); `vector` and `halfvec` |
| VectorChord | `tensorchord/vchord-postgres:pg18-v1.1.1` | 1.1.1 | IVF + RaBitQ + rerank (vchordrq) |
| pgvectorscale | `timescale/timescaledb-ha:pg18.7-ts2.32.3-oss` | 0.9.1 | Graph (DiskANN), SBQ |
| pg_vectorsearch | `timescale/timescaledb-ha:pg18.7-ts2.32.3-oss` | 0.2.0 | Hierarchical IVF + RaBitQ + rerank (prism) |
| pg_pinecone | `pineconeteam/pg_pinecone:0.15.0-pg18` | 0.15.0 | IVF + RaBitQ + rerank (local mode) |

The AkasicDB Lite results were measured on `graphai/akasicdb-lite:v2026.12.0-pg18`. That tag has been replaced by `v2026.12.1-pg18`, which has no code changes from v2026.12.0.

The `CREATE INDEX` statement and the search-width parameter of each configuration are in `CONFIGS` in `bench.py`. In short:

| Config | Index settings | Search-width parameter |
| --- | --- | --- |
| `akasicdb-hnsw`, `-sq`, `-pq` | `m = 32`, `ef_construction = 128`; SQ is `scalar`, PQ is `product` | `vectoron.hnsw_ef_search` |
| `akasicdb-vamana`, `-sq`, `-pq` | `r = 64`, `l_search = 128`; SQ is `projected_minmax8` at 161 or more dimensions, otherwise `scalar` | `vectoron.vamana_l_search` |
| `pgvector-hnsw` | `m = 32`, `ef_construction = 128` | `hnsw.ef_search` |
| `pgvector-hnsw-halfvec` | Same, as an expression index on `embedding::halfvec` | `hnsw.ef_search` |
| `vectorchord-vchordrq` | `residual_quantization = true`, `lists = [n / 500]`, `vchordrq_prewarm` after the build | `vchordrq.probes` |
| `pgvectorscale-diskann` | `num_neighbors = 64`, `search_list_size = 128`, default storage layout (SBQ) | `diskann.query_search_list_size`, and `diskann.query_rescore` at the same value (at most 1000) |
| `pg_vectorsearch-prism` | Defaults, `vec32_l2_ops` | `prism.nprobe` |
| `pg_pinecone-native` | `mode = 'local'` | `pinecone.scan_fraction` |
| `pg_pinecone-native-r99` | `mode = 'local'`, `target_recall = 0.99` | `pinecone.scan_fraction` |

Every AkasicDB Lite configuration builds with `optimizing_threads = 12`. Its build time includes the wait in `fence_vector_index()` that runs right after `CREATE INDEX` and returns when indexing is complete.

`CONFIGS` also has `pgvectorscale-diskann-plain` (`storage_layout = plain`), but the results leave it out. pgvectorscale 0.9.1 builds in parallel only with the SBQ layout, so the plain build took 7,109 seconds on SIFT1M in a pilot run.

## Method

- **Distance and ground truth:** L2 distance, top 10. The ground truth is the exact nearest neighbors. Recall@10 counts a returned row as correct when its distance is not greater than the 10th exact distance, so ties count. Both distances are squared L2 distances recomputed in float64 from the vectors loaded into the table, and only float64 rounding is tolerated (relative 1e-12). `test_recall.py` checks that a true tie counts and a near miss does not.
- **Server:** One product container at a time. Each run creates its own container and data directory (`lb-<config>-<run id>`) and, when it ends, removes only those. All products use the same PostgreSQL settings (`PG_CONF` in `bench.py`: `shared_buffers = 12GB`, `maintenance_work_mem = 16GB`, `jit = off` and others).
- **CPU split:** The server container runs on `--cpuset-cpus 0-5,8-13` (12 logical CPUs), and the query clients are pinned to CPUs 6, 7, 14 and 15. CPU boost is off during the run.
- **Load:** The table is loaded with `COPY`, followed by `VACUUM (ANALYZE)` and `CHECKPOINT`, before the index is built.
- **Build:** Recorded values are the build time in seconds, the index size (growth of the data directory, WAL excluded), the memory the container gains during the build (the peak of cgroup anon + shmem minus its value before the build), and the average number of CPU cores used.
- **Search width:** Recall is measured over a grid of widths. For each Recall target (0.90, 0.95, 0.99), a binary search finds the smallest width that reaches it (in steps of 1 for integer widths, 0.001 for fractional widths).
- **Throughput:** At that width, QPS is measured at concurrency 1, 8 and 32. Each measurement warms up for 5 seconds and then repeats queries for a fixed time (10 seconds for SIFT1M, 20 seconds for Cohere 1M). All client processes start and stop measuring at the same moments, after every one of them has connected and warmed up, and only queries that complete inside that shared window count. The median and the range (minimum to maximum) of 3 measurements are recorded, with P50, P95 and P99 latency.
- **Curve:** Every measured width is also run once at concurrency 32 for a Recall-QPS curve. The highest recall among settings above 4,500 QPS is recorded.
- **Failures:** A target that no width reaches is recorded as `target_miss`, and an error as `failed`. A query plan that does not use the index is a `failed`.

## Datasets

| Name | Size | Queries | Source |
| --- | --- | --- | --- |
| SIFT1M | 1,000,000 x 128 | 10,000 | ann-benchmarks `sift-128-euclidean.hdf5` |
| Cohere 1M | 1,000,000 x 768 | 1,000 | VectorDBBench `cohere_medium_1m` |

`convert_cohere.py` converts Cohere 1M to the ann-benchmarks HDF5 layout. These embeddings are meant for cosine distance, so every vector is normalized to unit length, which makes the L2 order equal to the cosine order. The ground truth is recomputed with L2 on the normalized vectors and checked against the top 10 that VectorDBBench provides (agreement 1.0).

## Host requirements

- Linux with cgroup v2 and Docker using the systemd cgroup driver. Memory is read from `/sys/fs/cgroup/system.slice/docker-<id>.scope`.
- At least 16 logical CPUs and 60 GiB of memory. The server container runs with `--memory 40g --shm-size 24g`. With a different CPU count, change `--server-cpus`, `--client-cpus` and `--build-threads`.
- A data directory on an SSD (`--data-dir` or the environment variable `LB_DATA_DIR`). On a spinning disk, initdb and checkpoint fsyncs stall and the build times grow a lot.
- Passwordless `sudo`, used to create and delete the data directories (only the `lb-<config>-<run id>` subdirectories a run creates) and, in `run.sh`, to turn CPU boost off and on.
- Python 3.12 and the packages in `requirements.txt`.
- About 20 GB of free disk space for the data files and the COPY cache.

## Running

```bash
cd benchmarks/pg-vector-extensions
python3 -m venv venv
venv/bin/pip install -r requirements.txt
./fetch_data.sh

# pull the images first
for i in docker.graphai.io/graphai/akasicdb-lite:v2026.12.1-pg18 pgvector/pgvector:pg18 \
         tensorchord/vchord-postgres:pg18-v1.1.1 \
         timescale/timescaledb-ha:pg18.7-ts2.32.3-oss \
         pineconeteam/pg_pinecone:0.15.0-pg18; do docker pull "$i"; done

export LB_DATA_DIR=/path/on/ssd/lite-bench
sudo mkdir -p "$LB_DATA_DIR"

# a quick check on a small subset (a few minutes)
./run.sh results/smoke --dataset data/sift-128-euclidean.hdf5 --n 20000 --nq 200 \
  --configs akasicdb-hnsw-sq,pgvector-hnsw --repeats 1 --duration 2 --warmup 1

# the conditions of the published results
CONFIGS=akasicdb-hnsw,akasicdb-hnsw-sq,akasicdb-hnsw-pq,akasicdb-vamana,akasicdb-vamana-sq,akasicdb-vamana-pq,pgvector-hnsw,pgvector-hnsw-halfvec,vectorchord-vchordrq,pgvectorscale-diskann,pg_vectorsearch-prism,pg_pinecone-native,pg_pinecone-native-r99
./run.sh results/sift1m --dataset data/sift-128-euclidean.hdf5 --configs $CONFIGS \
  --duration 10 --curve --curve-duration 5
./run.sh results/cohere1m --dataset data/cohere-768-euclidean.hdf5 --configs $CONFIGS \
  --duration 20 --curve --curve-duration 5

venv/bin/python summarize.py results/sift1m > results/sift1m/summary.md
venv/bin/python compare.py results/sift1m 32
```

To stop other workloads during the run, name their containers: `STOP_CONTAINERS="name1 name2" ./run.sh ...`. When the run ends, fails or is interrupted, `run.sh` restores CPU boost and restarts the containers it stopped.

The runs in `results/` took about 2 hours 40 minutes for SIFT1M and about 4 hours for Cohere 1M. Most of the time goes to the pgvectorscale build and the throughput measurements.

## Files

| File | Contents |
| --- | --- |
| `bench.py` | Starts the containers, loads, builds, searches for widths, measures throughput |
| `run.sh` | Turns CPU boost off and back on, stops and restarts chosen containers, runs `bench.py` |
| `fetch_data.sh` | Downloads the datasets (HTTPS only, checked against the SHA-256 of the files used for the results) and converts Cohere 1M |
| `convert_cohere.py` | Converts the VectorDBBench parquet files to HDF5 and computes the ground truth |
| `summarize.py` | Full tables of one result directory (build, QPS and latency per target) |
| `compare.py` | The fastest configuration of each product, and the ratios, per target and concurrency |
| `test_recall.py` | Regression tests for the tie-aware recall (`venv/bin/python test_recall.py`) |
| `results/<dataset>/` | Raw JSON per configuration, `meta.json`, the run log, `summary.md`, `compare.md` |

Each raw JSON file holds the build DDL, the query plan, the width search, QPS and latency of every measurement, and the host state before and after the run (CPU boost, load average, and the number and total CPU use of the other containers on the host).

## Re-measurement

The results in `results/` were measured on December 27-28, 2026 with the current `bench.py`. A first run on December 24-25 used an earlier version of the script. A review then found two problems, and both were fixed before the re-measurement:
- **Recall tolerance.** The first run accepted a returned row when its float32 distance was within `kth * (1 + 1e-5) + 1e-4` of the 10th exact distance. That also accepts some neighbors that are not tied: against the top 100 of the ground truth, up to 10 such rows in 100,000 on SIFT1M (recall 0.0001) and up to 51 in 10,000 on Cohere 1M (recall 0.0051). Since the binary search selects the smallest width that reaches a target, a selected width could be slightly too small.
- **Measurement window.** In the first run, each client process measured its own window after it connected and warmed up, and QPS divided the sum of all processes' queries by the nominal duration. The windows now coincide.

Other changes since the first run do not affect the measurement:
- Host-specific values (data directory, server and client CPUs, build threads) became command-line options. The defaults are the values used for the runs.
- The host state records only the number and total CPU use of other containers, not the host name or their names.
- Each run uses its own container name and data directory and removes only what it created.
- `compare.py` keeps failed runs apart from target misses and leaves a ratio blank when AkasicDB Lite or the other product did not reach the target.
- `run.sh` takes the containers to stop from `STOP_CONTAINERS`. The first and last lines of the run logs (`bench.log`) were edited to remove the names of the stopped containers.

Compared with the first run, the conclusions of [REPORT.md](REPORT.md) did not change. Every index was rebuilt, and graph construction in parallel and IVF clustering do not give the same index twice, so a selected width can move in either direction even without the fixes.
- **SIFT1M:** the selected width changed at 10 of 36 points, and 103 of 108 QPS values are within 3% of the first run. The largest change is pg_vectorsearch at Recall 0.99 and concurrency 1 (2,241 to 2,056, -8.2%).
- **Cohere 1M:** the selected width changed at 28 of 39 points, and 100 of 117 QPS values are within 5%. The largest changes are pgvectorscale at Recall 0.99 (width 930 to 813, QPS up to +18.7%) and pg_pinecone at Recall 0.99 (down to -12.6%).
- The ratios of the fastest AkasicDB Lite configuration to pg_vectorsearch at Recall 0.99 moved by at most 0.2 (SIFT1M concurrency 1: 2.3x to 2.5x).

The first-run result files remain in the git history of this directory.
