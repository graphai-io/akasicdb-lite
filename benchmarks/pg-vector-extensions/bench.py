#!/usr/bin/env python3
"""PostgreSQL vector extension benchmark (search and build).

Method follows the AkasicDB Lite release guide, experiment 01:
  - L2 distance, Top-10, exact ground truth (tie-aware recall@10).
  - Index build time in seconds, peak memory during the build, index size.
  - QPS, P50/P95/P99 latency at the smallest search width reaching each
    Recall@10 target, at concurrency 1, 8 and 32, after a warm-up, 3 runs
    each; median and range are reported.
  - A Recall-QPS curve over the search widths, and the highest recall of a
    setting above a QPS threshold.
  - A target that no width reaches is recorded as "target_miss"; an error is
    recorded as "failed". They are never mixed.

One product container at a time. Server CPUs and client CPUs are disjoint.
See README.md for the host requirements and how to run it.
"""
import argparse
import datetime as dt
import json
import math
import multiprocessing as mp
import os
import platform
import resource
import socket
import statistics
import subprocess
import sys
import threading
import time
import traceback
import uuid

import h5py
import numpy as np
import psycopg

HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------
# Products and index configurations
# --------------------------------------------------------------------------

PG_CONF = {
    "shared_buffers": "12GB",
    "effective_cache_size": "32GB",
    "maintenance_work_mem": "16GB",
    "work_mem": "64MB",
    "max_connections": "200",
    "max_worker_processes": "32",
    # max_parallel_workers and max_parallel_maintenance_workers follow
    # --build-threads (leader + N-1 workers); see main()
    "max_parallel_workers_per_gather": "0",
    "jit": "off",
    "max_wal_size": "32GB",
    "checkpoint_timeout": "60min",
    "synchronous_commit": "off",
    "random_page_cost": "1.1",
}

# Defaults are the values of the published runs; main() overrides them from
# the command line.
BUILD_THREADS = 12
# Host directory under which each run creates its own PGDATA directory
# (lb-<config>-<run id>).
# Put it on an SSD: the build time includes writing the index to disk.
DATA_BASE = os.environ.get("LB_DATA_DIR", "/data/akasicdb/lite-bench")
SERVER_CPUS = "0-5,8-13"
CLIENT_CPUS = {6, 7, 14, 15}
# Suffix of this invocation's container and directory names
RUN_ID = f"{time.strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:6]}"

PRODUCTS = {
    "akasicdb": {
        "image": "docker.graphai.io/graphai/akasicdb-lite:v2026.12.1-pg18",
        "data_mount": "/var/lib/postgresql", "data_owner": None,
        "cmd_prefix": ["postgres"],
        "setup": [
            "CREATE EXTENSION IF NOT EXISTS akasicdb CASCADE",
            "SELECT akasicdb_admin.initialize()",
        ],
        "version_sql": "SELECT extversion FROM pg_extension WHERE extname IN ('akasicdb','vectoron') ORDER BY extname",
    },
    "pgvector": {
        "image": "pgvector/pgvector:pg18",
        "data_mount": "/var/lib/postgresql", "data_owner": None,
        "cmd_prefix": ["postgres"],
        "setup": ["CREATE EXTENSION IF NOT EXISTS vector"],
        "version_sql": "SELECT extversion FROM pg_extension WHERE extname='vector'",
    },
    "vectorchord": {
        "image": "tensorchord/vchord-postgres:pg18-v1.1.1",
        "data_mount": "/var/lib/postgresql", "data_owner": None,
        "cmd_prefix": ["postgres", "-c", "shared_preload_libraries=vchord,vector"],
        "setup": ["CREATE EXTENSION IF NOT EXISTS vchord CASCADE"],
        "version_sql": "SELECT extversion FROM pg_extension WHERE extname='vchord'",
    },
    "pgvectorscale": {
        "image": "timescale/timescaledb-ha:pg18.7-ts2.32.3-oss",
        "data_mount": "/home/postgres/pgdata", "data_owner": "1000:1000",
        "cmd_prefix": ["postgres"],
        "setup": ["CREATE EXTENSION IF NOT EXISTS vectorscale CASCADE"],
        "version_sql": "SELECT extversion FROM pg_extension WHERE extname='vectorscale'",
    },
    "pg_vectorsearch": {
        "image": "timescale/timescaledb-ha:pg18.7-ts2.32.3-oss",
        "data_mount": "/home/postgres/pgdata", "data_owner": "1000:1000",
        "cmd_prefix": ["postgres"],
        "setup": [
            "CREATE EXTENSION IF NOT EXISTS vector",
            "CREATE EXTENSION IF NOT EXISTS pg_vectorsearch",
        ],
        "version_sql": "SELECT extversion FROM pg_extension WHERE extname='pg_vectorsearch'",
    },
    "pg_pinecone": {
        "image": "pineconeteam/pg_pinecone:0.15.0-pg18",
        "data_mount": "/var/lib/postgresql", "data_owner": None,
        "cmd_prefix": ["postgres"],
        "setup": [
            "CREATE EXTENSION IF NOT EXISTS vector",
            "CREATE EXTENSION IF NOT EXISTS pg_pinecone",
        ],
        "version_sql": "SELECT extversion FROM pg_extension WHERE extname='pg_pinecone'",
    },
}


def ak_opts(body):
    return (
        "WITH (options = $$\n"
        + body
        + "\n[optimizing]\noptimizing_threads = {build_threads}\n$$)"
    )


HNSW_AK = "[indexing.hnsw]\nm = 32\nef_construction = 128"
VAMANA_AK = "[indexing.vamana]\nr = 64\nl_search = 128"

# Each config: product, DDL, the search-width GUC, candidate widths,
# optional extra session settings, optional query expression and post-build SQL.
# width_type "int" is refined to 1; "float" to 0.001.
CONFIGS = {
    "akasicdb-hnsw": dict(
        product="akasicdb",
        ddl="CREATE INDEX idx ON items USING vectoron (embedding vector_l2_ops) " + ak_opts(HNSW_AK),
        fence=True, guc="vectoron.hnsw_ef_search",
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]),
    "akasicdb-hnsw-sq": dict(
        product="akasicdb",
        ddl="CREATE INDEX idx ON items USING vectoron (embedding vector_l2_ops) "
        + ak_opts(HNSW_AK + "\n[indexing.hnsw.quantization.scalar]"),
        fence=True, guc="vectoron.hnsw_ef_search",
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]),
    "akasicdb-hnsw-pq": dict(
        product="akasicdb",
        ddl="CREATE INDEX idx ON items USING vectoron (embedding vector_l2_ops) "
        + ak_opts(HNSW_AK + "\n[indexing.hnsw.quantization.product]"),
        fence=True, guc="vectoron.hnsw_ef_search",
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]),
    "akasicdb-vamana": dict(
        product="akasicdb",
        ddl="CREATE INDEX idx ON items USING vectoron (embedding vector_l2_ops) " + ak_opts(VAMANA_AK),
        fence=True, guc="vectoron.vamana_l_search",
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]),
    "akasicdb-vamana-sq": dict(
        product="akasicdb",
        ddl="CREATE INDEX idx ON items USING vectoron (embedding vector_l2_ops) "
        + ak_opts(VAMANA_AK + "\n[indexing.vamana.quantization.{vamana_sq}]"),
        fence=True, guc="vectoron.vamana_l_search",
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]),
    "akasicdb-vamana-pq": dict(
        product="akasicdb",
        ddl="CREATE INDEX idx ON items USING vectoron (embedding vector_l2_ops) "
        + ak_opts(VAMANA_AK + "\n[indexing.vamana.quantization.product]"),
        fence=True, guc="vectoron.vamana_l_search",
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]),
    "pgvector-hnsw": dict(
        product="pgvector",
        ddl="CREATE INDEX idx ON items USING hnsw (embedding vector_l2_ops) WITH (m = 32, ef_construction = 128)",
        guc="hnsw.ef_search",
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1000]),
    "pgvector-hnsw-halfvec": dict(
        product="pgvector",
        ddl="CREATE INDEX idx ON items USING hnsw ((embedding::halfvec({dim})) halfvec_l2_ops) WITH (m = 32, ef_construction = 128)",
        guc="hnsw.ef_search",
        query_expr="embedding::halfvec({dim}) <-> %s::halfvec({dim})",
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1000]),
    "vectorchord-vchordrq": dict(
        product="vectorchord",
        ddl="CREATE INDEX idx ON items USING vchordrq (embedding vector_l2_ops) WITH (options = $$\n"
        "residual_quantization = true\n[build.internal]\nlists = [{lists}]\n"
        "build_threads = {build_threads}\n$$)",
        post_build=["SELECT vchordrq_prewarm('idx')"],
        guc="vchordrq.probes",
        widths=[1, 2, 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512]),
    "pgvectorscale-diskann": dict(
        product="pgvectorscale",
        ddl="CREATE INDEX idx ON items USING diskann (embedding vector_l2_ops) WITH (num_neighbors = 64, search_list_size = 128)",
        guc="diskann.query_search_list_size",
        # rescore all the candidates of the search list (query_rescore is capped at 1000)
        tied_gucs=["diskann.query_rescore"],
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1000]),
    "pgvectorscale-diskann-plain": dict(
        product="pgvectorscale",
        ddl="CREATE INDEX idx ON items USING diskann (embedding vector_l2_ops) WITH (num_neighbors = 64, search_list_size = 128, storage_layout = plain)",
        guc="diskann.query_search_list_size",
        tied_gucs=["diskann.query_rescore"],
        widths=[10, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1000]),
    "pg_vectorsearch-prism": dict(
        product="pg_vectorsearch",
        ddl="CREATE INDEX idx ON items USING prism (embedding vec32_l2_ops)",
        guc="prism.nprobe",
        widths=[1, 2, 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512]),
    "pg_pinecone-native": dict(
        product="pg_pinecone",
        ddl="CREATE INDEX idx ON items USING pinecone (embedding vector_l2_ops) WITH (mode = 'local')",
        guc="pinecone.scan_fraction", width_type="float",
        widths=[0.002, 0.004, 0.006, 0.01, 0.015, 0.02, 0.03, 0.05, 0.075, 0.1, 0.15, 0.2, 0.3, 0.5, 0.75, 1.0]),
    "pg_pinecone-native-r99": dict(
        product="pg_pinecone",
        ddl="CREATE INDEX idx ON items USING pinecone (embedding vector_l2_ops) WITH (mode = 'local', target_recall = 0.99)",
        guc="pinecone.scan_fraction", width_type="float",
        widths=[0.002, 0.004, 0.006, 0.01, 0.015, 0.02, 0.03, 0.05, 0.075, 0.1, 0.15, 0.2, 0.3, 0.5, 0.75, 1.0]),
}

# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------


def sh(cmd, check=True, capture=True):
    r = subprocess.run(cmd, shell=isinstance(cmd, str), capture_output=capture, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"command failed ({r.returncode}): {cmd}\n{r.stdout}\n{r.stderr}")
    return r.stdout.strip() if capture else ""


def now():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def log(msg):
    print(f"[{dt.datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


def vec_text(v):
    return "[" + ",".join(repr(float(x)) for x in v) + "]"


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


class Server:
    def __init__(self, product, name, cpus, mem):
        self.product = product
        self.p = PRODUCTS[product]
        # a name of its own per run, so a second run never touches the first
        self.name = f"{name}-{RUN_ID}"
        self.cpus = cpus
        self.mem = mem
        self.port = free_port()
        self.cid = None          # set only once this run has created the container
        self.made_dir = False    # set only once this run has created host_dir

    @property
    def dsn(self):
        return f"host=127.0.0.1 port={self.port} user=postgres password=bench dbname=postgres"

    @property
    def host_dir(self):
        return os.path.join(DATA_BASE, self.name)

    def start(self):
        # Paths and names go to commands as argument lists, never through a shell.
        # mkdir without -p fails if the directory exists, so this run owns
        # exactly the directory it creates and removes only that one.
        sh(["sudo", "mkdir", "--", self.host_dir])
        self.made_dir = True
        if self.p["data_owner"]:
            sh(["sudo", "chown", self.p["data_owner"], "--", self.host_dir])
        conf = []
        for k, v in PG_CONF.items():
            conf += ["-c", f"{k}={v}"]
        cmd = ["docker", "run", "-d", "--name", self.name,
               "--cpuset-cpus", self.cpus, "--memory", self.mem, "--shm-size", "24g",
               "--stop-timeout", "120",
               "-e", "POSTGRES_PASSWORD=bench",
               "-p", f"127.0.0.1:{self.port}:5432",
               "-v", f"{self.host_dir}:{self.p['data_mount']}",
               self.p["image"]] + self.p["cmd_prefix"] + conf
        # docker run fails if a container of this name exists; then cid stays None
        self.cid = sh(cmd)
        # initdb fsyncs can stall behind writeback right after large file writes
        deadline = time.time() + 600
        while time.time() < deadline:
            try:
                with psycopg.connect(self.dsn, connect_timeout=3) as c:
                    c.execute("SELECT 1")
                # the official entrypoint restarts the server once after initdb
                time.sleep(3)
                with psycopg.connect(self.dsn, connect_timeout=3) as c:
                    c.execute("SELECT 1")
                return
            except Exception:
                time.sleep(1)
        raise RuntimeError(f"{self.name} did not start:\n" + sh(["docker", "logs", "--tail", "50", self.cid], check=False))

    def stop(self):
        # only what this run created: the container by its ID, the directory it made
        if self.cid:
            sh(["docker", "rm", "-f", "-v", self.cid], check=False)
            self.cid = None
        if self.made_dir:
            sh(["sudo", "rm", "-rf", "--", self.host_dir], check=False)
            self.made_dir = False

    def cgroup_dir(self):
        return f"/sys/fs/cgroup/system.slice/docker-{self.cid}.scope"

    def mem_stat(self):
        out = {}
        with open(os.path.join(self.cgroup_dir(), "memory.stat")) as f:
            for line in f:
                k, v = line.split()
                if k in ("anon", "file", "shmem"):
                    out[k] = int(v)
        with open(os.path.join(self.cgroup_dir(), "memory.current")) as f:
            out["current"] = int(f.read())
        return out

    def cpu_usec(self):
        with open(os.path.join(self.cgroup_dir(), "cpu.stat")) as f:
            for line in f:
                k, v = line.split()
                if k == "usage_usec":
                    return int(v)
        return 0

    def data_bytes(self, datadir):
        # everything under the data directory except WAL
        out = sh(["docker", "exec", self.cid, "du", "-sb", "--exclude=pg_wal", datadir])
        return int(out.split()[0])


class MemSampler(threading.Thread):
    def __init__(self, server, interval=0.2):
        super().__init__(daemon=True)
        self.server = server
        self.interval = interval
        self.stop_ev = threading.Event()
        self.peak = {"anon": 0, "anon_shmem": 0, "current": 0}
        m = server.mem_stat()
        # memory a build adds: private memory plus shared memory (pgvector's
        # parallel build keeps its graph in DSM), above the level before the build
        self.base = {"anon": m["anon"], "anon_shmem": m["anon"] + m["shmem"]}

    def run(self):
        while not self.stop_ev.is_set():
            try:
                m = self.server.mem_stat()
                self.peak["anon"] = max(self.peak["anon"], m["anon"])
                self.peak["anon_shmem"] = max(self.peak["anon_shmem"], m["anon"] + m["shmem"])
                self.peak["current"] = max(self.peak["current"], m["current"])
            except Exception:
                pass
            self.stop_ev.wait(self.interval)

    def stop(self):
        self.stop_ev.set()
        self.join()
        self.peak["base_anon"] = self.base["anon"]
        self.peak["base_anon_shmem"] = self.base["anon_shmem"]
        self.peak["added_anon_shmem"] = self.peak["anon_shmem"] - self.base["anon_shmem"]
        return self.peak


# --------------------------------------------------------------------------
# Dataset
# --------------------------------------------------------------------------


class Dataset:
    def __init__(self, path, n=None, nq=None):
        with h5py.File(path, "r") as f:
            self.train = np.asarray(f["train"], dtype=np.float32)
            self.test = np.asarray(f["test"], dtype=np.float32)
            gt = np.asarray(f["neighbors"])
            gtd = np.asarray(f["distances"])
        if n is not None and n < len(self.train):
            # a prefix subset needs its own exact ground truth
            self.train = self.train[:n]
            gt, gtd = None, None
        if nq is not None:
            self.test = self.test[:nq]
            if gt is not None:
                gt, gtd = gt[:nq], gtd[:nq]
        self.n, self.dim = self.train.shape
        if gt is None:
            gt, gtd = exact_knn(self.train, self.test, 100)
        self.gt = gt[:, :10]
        self.kth2 = kth_sq_dist(self.train, self.test, self.gt)
        self.qtext = [vec_text(q) for q in self.test]
        self.path = path

    def copy_file(self):
        """COPY text of the base vectors, written once and reused by every product."""
        out = f"{self.path}.n{self.n}.copy"
        if not os.path.exists(out):
            tmp = out + ".tmp"
            integral = bool(np.all(self.train == np.round(self.train)))
            with open(tmp, "w") as f:
                for i in range(self.n):
                    v = self.train[i]
                    body = ",".join(map(str, v.astype(np.int64).tolist())) if integral else ",".join(f"{x:.9g}" for x in v.tolist())
                    f.write(f"{i}\t[{body}]\n")
            os.replace(tmp, out)
        return out


def exact_knn(base, queries, k):
    base64 = base.astype(np.float32)
    bn = (base64 ** 2).sum(1)
    ids = np.empty((len(queries), k), dtype=np.int64)
    dists = np.empty((len(queries), k), dtype=np.float32)
    for s in range(0, len(queries), 200):
        q = queries[s:s + 200]
        d = bn[None, :] - 2 * q @ base64.T + (q ** 2).sum(1)[:, None]
        part = np.argpartition(d, k, axis=1)[:, :k]
        pd = np.take_along_axis(d, part, 1)
        order = np.argsort(pd, 1)
        ids[s:s + 200] = np.take_along_axis(part, order, 1)
        dists[s:s + 200] = np.sqrt(np.maximum(np.take_along_axis(pd, order, 1), 0))
    return ids, dists


def sq_dists(base, ids, q):
    """Squared L2 distances in float64, from the vectors loaded into the table."""
    v = base[np.asarray(ids, dtype=np.int64)].astype(np.float64)
    return ((v - q.astype(np.float64)) ** 2).sum(1)


def kth_sq_dist(base, queries, gt10):
    """Squared distance of the 10th exact neighbor of each query, recomputed in
    float64 from the vectors (not taken from the float32 distances of the file)."""
    return np.array([sq_dists(base, gt10[i], queries[i]).max() for i in range(len(queries))])


# Relative slack for float64 rounding only. Two different squared distances of
# integer data (SIFT) differ by at least 1, far above this at any distance;
# for float data it treats as tied only what float64 cannot tell apart.
TIE_RTOL = 1e-12


def recall_of(ds, results):
    """Tie-aware recall@10: a returned id counts if its squared distance is
    not larger than that of the 10th exact neighbor (a true tie)."""
    hits = 0
    for qi, ids in enumerate(results):
        if not ids:
            continue
        d2 = sq_dists(ds.train, ids[:10], ds.test[qi])
        hits += int((d2 <= ds.kth2[qi] * (1 + TIE_RTOL)).sum())
    return hits / (10 * len(results))


# --------------------------------------------------------------------------
# Query workers
# --------------------------------------------------------------------------


def session_sql(cfg, width):
    stmts = []
    if cfg.get("guc"):
        stmts.append(f"SET {cfg['guc']} = {fmt_width(cfg, width)}")
        for g in cfg.get("tied_gucs", []):
            stmts.append(f"SET {g} = {min(int(width), 1000)}")
    stmts += cfg.get("session", [])
    return stmts


def fmt_width(cfg, w):
    return f"{w:.4f}" if cfg.get("width_type") == "float" else str(int(w))


def query_sql(cfg, dim):
    expr = cfg.get("query_expr", "embedding <-> %s::vector").format(dim=dim)
    return f"SELECT id FROM items ORDER BY {expr} LIMIT 10"


def _worker(args):
    (dsn, stmts, sql, qtexts, qidx, mode, duration, warmup, cpus, out_q, barrier, start) = args
    try:
        if cpus:
            os.sched_setaffinity(0, cpus)
        with psycopg.connect(dsn, autocommit=True, prepare_threshold=0) as conn:
            for s in stmts:
                conn.execute(s)
            cur = conn.cursor()
            if mode == "recall":
                res = {}
                for i in qidx:
                    cur.execute(sql, (qtexts[i],))
                    res[i] = [r[0] for r in cur.fetchall()]
                out_q.put(("ok", res))
                return
            # timed mode: cycle over this worker's queries
            n = len(qidx)
            j = 0
            end_warm = time.perf_counter() + warmup
            while time.perf_counter() < end_warm:
                cur.execute(sql, (qtexts[qidx[j % n]],))
                cur.fetchall()
                j += 1
            # Every worker starts measuring at the same moment, after all have
            # connected and warmed up, and stops at the same deadline. Only
            # queries that complete inside the shared window are counted.
            # time.monotonic() is one system-wide clock on Linux.
            barrier.wait(timeout=warmup + 300)
            t_start = start.value
            t_end = t_start + duration
            lat = []
            ru0 = resource.getrusage(resource.RUSAGE_SELF)
            while True:
                t0 = time.monotonic()
                if t0 >= t_end:
                    break
                cur.execute(sql, (qtexts[qidx[j % n]],))
                cur.fetchall()
                t1 = time.monotonic()
                if t1 > t_end:
                    break
                lat.append(t1 - t0)
                j += 1
            ru1 = resource.getrusage(resource.RUSAGE_SELF)
            cpu = (ru1.ru_utime - ru0.ru_utime) + (ru1.ru_stime - ru0.ru_stime)
            out_q.put(("ok", (np.asarray(lat, dtype=np.float64), cpu)))
    except Exception as e:  # report, do not hide
        if barrier is not None:
            barrier.abort()  # release the other workers instead of leaving them waiting
        out_q.put(("err", f"{type(e).__name__}: {e}"))


def run_parallel(dsn, stmts, sql, qtexts, nproc, mode, duration=0, warmup=0, cpus=None):
    ctx = mp.get_context("fork")
    q = ctx.Queue()
    start = ctx.Value("d", 0.0)

    def set_start():
        start.value = time.monotonic()

    barrier = ctx.Barrier(nproc, action=set_start) if mode != "recall" else None
    nq = len(qtexts)
    if mode == "recall":
        parts = [list(range(i, nq, nproc)) for i in range(nproc)]
    else:
        rng = np.random.default_rng(12345)
        perm = rng.permutation(nq).tolist()
        parts = [perm[i::nproc] for i in range(nproc)]
    procs = [ctx.Process(target=_worker, args=((dsn, stmts, sql, qtexts, parts[i], mode, duration, warmup, cpus, q,
                                                 barrier, start),))
             for i in range(nproc)]
    t0 = time.perf_counter()
    for p in procs:
        p.start()
    outs = [q.get() for _ in procs]
    wall = time.perf_counter() - t0
    for p in procs:
        p.join()
    errs = [o[1] for o in outs if o[0] == "err"]
    if errs:
        raise RuntimeError(errs[0])
    return [o[1] for o in outs], wall


# --------------------------------------------------------------------------
# Phases
# --------------------------------------------------------------------------


def load(server, ds):
    with psycopg.connect(server.dsn, autocommit=True) as c:
        for s in server.p["setup"]:
            c.execute(s)
        c.execute("DROP TABLE IF EXISTS items")
        c.execute(f"CREATE TABLE items (id int4 PRIMARY KEY, embedding vector({ds.dim}) STORAGE PLAIN)")
        t0 = time.perf_counter()
        path = ds.copy_file()
        with c.cursor() as cur:
            with cur.copy("COPY items (id, embedding) FROM STDIN") as cp:
                with open(path, "rb") as f:
                    while True:
                        chunk = f.read(8 << 20)
                        if not chunk:
                            break
                        cp.write(chunk)
        c.execute("VACUUM (ANALYZE) items")
        c.execute("CHECKPOINT")
        return time.perf_counter() - t0


def build(server, cfg, ds, datadir):
    # the recommended Vamana SQ profile needs 161+ dimensions; below that, scalar SQ8
    vamana_sq = "projected_minmax8" if ds.dim >= 161 else "scalar"
    ddl = cfg["ddl"].format(dim=ds.dim, lists=max(1, ds.n // 500), vamana_sq=vamana_sq,
                            build_threads=BUILD_THREADS)
    before = server.data_bytes(datadir)
    sampler = MemSampler(server)
    sampler.start()
    cpu0 = server.cpu_usec()
    t0 = time.perf_counter()
    notices = []
    with psycopg.connect(server.dsn, autocommit=True) as c:
        c.add_notice_handler(lambda d: notices.append(d.message_primary))
        c.execute("SET statement_timeout = 0")
        c.execute(ddl)
        t_ddl = time.perf_counter() - t0
        if cfg.get("fence"):
            c.execute("SELECT fence_vector_index('idx'::regclass)")
        t_total = time.perf_counter() - t0
        cpu_cores = (server.cpu_usec() - cpu0) / 1e6 / t_total
        peak = sampler.stop()
        for s in cfg.get("post_build", []):
            c.execute(s)
        c.execute("CHECKPOINT")
    after = server.data_bytes(datadir)
    return {"ddl": ddl, "create_index_s": t_ddl, "build_s": t_total,
            "peak_mem_bytes": peak, "index_bytes_du": after - before, "avg_cpu_cores": cpu_cores,
            "notices": notices}


def explain_uses_index(server, cfg, ds):
    sql = query_sql(cfg, ds.dim)
    with psycopg.connect(server.dsn, autocommit=True) as c:
        for s in session_sql(cfg, cfg["widths"][0]):
            c.execute(s)
        plan = "\n".join(r[0] for r in c.execute("EXPLAIN " + sql, (ds.qtext[0],)).fetchall())
    return ("idx" in plan), plan


def measure_recall(server, cfg, ds, width, nproc):
    outs, wall = run_parallel(server.dsn, session_sql(cfg, width), query_sql(cfg, ds.dim), ds.qtext, nproc, "recall",
                              cpus=CLIENT_CPUS)
    res = {}
    for o in outs:
        res.update(o)
    ordered = [res[i] for i in range(len(ds.qtext))]
    short = sum(1 for r in ordered if len(r) < 10)
    return recall_of(ds, ordered), short, wall


def measure_qps(server, cfg, ds, width, conc, duration, warmup):
    outs, wall = run_parallel(server.dsn, session_sql(cfg, width), query_sql(cfg, ds.dim), ds.qtext, conc, "timed",
                              duration=duration, warmup=warmup, cpus=CLIENT_CPUS)
    lat = np.concatenate([o[0] for o in outs])
    client_cpu = sum(o[1] for o in outs) / (duration * len(CLIENT_CPUS))
    return {"qps": len(lat) / duration, "n": int(len(lat)), "client_cpu_util": client_cpu,
            "p50_ms": float(np.percentile(lat, 50) * 1e3),
            "p95_ms": float(np.percentile(lat, 95) * 1e3),
            "p99_ms": float(np.percentile(lat, 99) * 1e3)}


def find_widths(server, cfg, ds, targets, nproc, sweep_log):
    """Recall over the grid, then the smallest width per target refined
    between the grid point below and the first grid point that reaches it."""
    cache = {}

    def rec(w):
        if w not in cache:
            r, short, wall = measure_recall(server, cfg, ds, w, nproc)
            cache[w] = r
            sweep_log.append({"width": w, "recall": r, "short_results": short, "seconds": wall})
            log(f"    width {fmt_width(cfg, w)}: recall {r:.4f}" + (f" (short {short})" if short else ""))
        return cache[w]

    grid = cfg["widths"]
    for w in grid:
        r = rec(w)
        if r >= max(targets) + 0.003 and w != grid[-1]:
            # one more point past the top target for the curve, then stop
            nxt = grid[grid.index(w) + 1]
            rec(nxt)
            break
    found = {}
    for t in targets:
        hi = next((w for w in grid if w in cache and cache[w] >= t), None)
        if hi is None:
            found[t] = None
            continue
        i = grid.index(hi)
        lo = grid[i - 1] if i > 0 else None
        if lo is None:
            found[t] = hi
            continue
        if cfg.get("width_type") == "float":
            a, b = lo, hi
            while b - a > 0.001:
                m = round((a + b) / 2, 4)
                if rec(m) >= t:
                    b = m
                else:
                    a = m
            found[t] = b
        else:
            a, b = int(lo), int(hi)
            while b - a > 1:
                m = (a + b) // 2
                if rec(m) >= t:
                    b = m
                else:
                    a = m
            found[t] = b
    return found, cache


def environment():
    env = {"time": now(), "kernel": platform.release(),
           "cpu": sh("lscpu | grep 'Model name' | sed 's/.*: *//'", check=False)}
    for p in ["/sys/devices/system/cpu/cpufreq/boost", "/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor"]:
        try:
            env[os.path.basename(p)] = open(p).read().strip()
        except OSError:
            pass
    env["loadavg"] = open("/proc/loadavg").read().strip()
    # background load from other containers on the host, without their names
    cpu = sh("docker stats --no-stream --format '{{.CPUPerc}}'", check=False).split()
    env["other_containers"] = {"count": len(cpu),
                               "cpu_percent_total": round(sum(float(c.rstrip("%")) for c in cpu if c.rstrip("%")), 2)}
    return env


def run_config(name, ds, args):
    cfg = CONFIGS[name]
    prod = cfg["product"]
    out = {"config": name, "product": prod, "image": PRODUCTS[prod]["image"], "status": "ok",
           "env_before": environment()}
    server = Server(prod, f"lb-{name}", SERVER_CPUS, args.server_mem)
    try:
        log(f"== {name}: start {PRODUCTS[prod]['image']}")
        server.start()
        out["image_id"] = sh(["docker", "inspect", "-f", "{{.Image}}", server.cid])
        with psycopg.connect(server.dsn, autocommit=True) as c:
            out["server_version"] = c.execute("SHOW server_version").fetchone()[0]
            datadir = c.execute("SHOW data_directory").fetchone()[0]
        log("   load")
        out["load_s"] = load(server, ds)
        with psycopg.connect(server.dsn, autocommit=True) as c:
            out["ext_version"] = [r[0] for r in c.execute(PRODUCTS[prod]["version_sql"]).fetchall()]
            out["table_bytes"] = c.execute("SELECT pg_total_relation_size('items')").fetchone()[0]
        log(f"   build: {cfg['ddl'].splitlines()[0][:90]}")
        out["build"] = build(server, cfg, ds, datadir)
        log(f"   build {out['build']['build_s']:.1f} s, index {out['build']['index_bytes_du'] / 2**20:.0f} MiB, "
            f"added mem {out['build']['peak_mem_bytes']['added_anon_shmem'] / 2**30:.2f} GiB, avg {out['build']['avg_cpu_cores']:.1f} cores")
        uses, plan = explain_uses_index(server, cfg, ds)
        out["plan"] = plan
        if not uses:
            raise RuntimeError("plan does not use the index:\n" + plan)
        log("   recall sweep")
        sweep = []
        found, cache = find_widths(server, cfg, ds, args.targets, args.recall_procs, sweep)
        out["sweep"] = sweep
        out["targets"] = {}
        for t in args.targets:
            w = found[t]
            if w is None:
                out["targets"][str(t)] = {"status": "target_miss", "best_recall": max(cache.values())}
                log(f"   target {t}: miss (best {max(cache.values()):.4f})")
                continue
            entry = {"status": "ok", "width": w, "recall": cache[w], "runs": {}}
            for conc in args.concurrency:
                runs = []
                for k in range(args.repeats):
                    m = measure_qps(server, cfg, ds, w, conc, args.duration, args.warmup)
                    runs.append(m)
                qps = [r["qps"] for r in runs]
                entry["runs"][str(conc)] = {
                    "runs": runs,
                    "qps_median": statistics.median(qps), "qps_min": min(qps), "qps_max": max(qps),
                    "p50_ms_median": statistics.median(r["p50_ms"] for r in runs),
                    "p95_ms_median": statistics.median(r["p95_ms"] for r in runs),
                    "p99_ms_median": statistics.median(r["p99_ms"] for r in runs)}
                log(f"   target {t} width {fmt_width(cfg, w)} c={conc}: QPS {statistics.median(qps):,.0f} "
                    f"[{min(qps):,.0f}-{max(qps):,.0f}] p95 {entry['runs'][str(conc)]['p95_ms_median']:.2f} ms "
                    f"client cpu {max(r['client_cpu_util'] for r in runs):.0%}")
            out["targets"][str(t)] = entry
        if args.curve:
            log("   curve (c=32, one run per width)")
            curve = []
            for w in sorted(cache):
                m = measure_qps(server, cfg, ds, w, 32, args.curve_duration, args.warmup)
                curve.append({"width": w, "recall": cache[w], **m})
            out["curve_c32"] = curve
    except Exception as e:
        out["status"] = "failed"
        out["error"] = f"{type(e).__name__}: {e}"
        out["traceback"] = traceback.format_exc()
        log(f"   FAILED: {out['error']}")
        try:
            if server.cid:
                out["server_log_tail"] = sh(["docker", "logs", "--tail", "80", server.cid], check=False)
        except Exception:
            pass
    finally:
        server.stop()
    out["env_after"] = environment()
    return out


def parse_cpus(text):
    out = set()
    for part in text.split(","):
        a, _, b = part.partition("-")
        out.update(range(int(a), int(b or a) + 1))
    return out


def main():
    global SERVER_CPUS, CLIENT_CPUS, BUILD_THREADS, DATA_BASE
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--n", type=int)
    ap.add_argument("--nq", type=int)
    ap.add_argument("--configs", default=",".join(CONFIGS))
    ap.add_argument("--targets", default="0.90,0.95,0.99")
    ap.add_argument("--concurrency", default="1,8,32")
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--duration", type=float, default=20)
    ap.add_argument("--warmup", type=float, default=5)
    ap.add_argument("--curve", action="store_true")
    ap.add_argument("--curve-duration", type=float, default=10)
    ap.add_argument("--recall-procs", type=int, default=4)
    ap.add_argument("--server-mem", default="40g")
    ap.add_argument("--server-cpus", default=SERVER_CPUS, help="docker --cpuset-cpus for the database")
    ap.add_argument("--client-cpus", default="6,7,14,15", help="CPUs the query workers are pinned to")
    ap.add_argument("--build-threads", type=int, default=BUILD_THREADS)
    ap.add_argument("--data-dir", default=DATA_BASE, help="host directory for PGDATA (env LB_DATA_DIR)")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    args.targets = [float(x) for x in args.targets.split(",")]
    args.concurrency = [int(x) for x in args.concurrency.split(",")]
    SERVER_CPUS = args.server_cpus
    CLIENT_CPUS = parse_cpus(args.client_cpus)
    assert not (CLIENT_CPUS & parse_cpus(SERVER_CPUS)), "server and client CPUs overlap"
    BUILD_THREADS = args.build_threads
    PG_CONF["max_parallel_workers"] = str(BUILD_THREADS)
    PG_CONF["max_parallel_maintenance_workers"] = str(BUILD_THREADS - 1)
    DATA_BASE = os.path.abspath(args.data_dir)
    os.makedirs(args.out, exist_ok=True)
    log(f"dataset {args.dataset}")
    ds = Dataset(args.dataset, args.n, args.nq)
    log(f"  {ds.n} x {ds.dim}, {len(ds.test)} queries")
    meta = {"started": now(), "dataset": os.path.basename(args.dataset), "n": ds.n, "dim": ds.dim,
            "queries": len(ds.test), "args": vars(args), "pg_conf": PG_CONF, "server_cpus": SERVER_CPUS,
            "client_cpus": sorted(CLIENT_CPUS), "build_threads": BUILD_THREADS}
    with open(os.path.join(args.out, "meta.json"), "w") as f:
        json.dump(meta, f, indent=1)
    for name in args.configs.split(","):
        res = run_config(name, ds, args)
        with open(os.path.join(args.out, f"{name}.json"), "w") as f:
            json.dump(res, f, indent=1, default=str)
    log("done")


if __name__ == "__main__":
    main()
