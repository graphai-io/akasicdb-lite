#!/bin/bash
# Usage: run.sh <pg_pinecone checkout with patches/ applied>
#
# Runs pg_pinecone's bench/vector harness against the pg_pinecone image and the
# AkasicDB Lite image, one server container at a time, under the conditions of
# the pg-vector-extensions benchmark in this repository.
#
# Environment:
#   PGDATA_PARENT    Required. A directory on the storage under test (NVMe in the
#                    report). Each server run creates its own directory in it
#                    (pgpc-harness-<run id>-<n>) for PGDATA and removes it after
#                    the run.
#   SERVER_CPUS      CPUs of the server container (default 0-5,8-13).
#   CLIENT_CPUS      CPUs of the harness (default 6,7,14,15).
#   SERVER_MEM       Memory limit of the server container (default 40g).
#   DATA_DIR         Dataset cache (default ./data, about 9 GB for wiki_dpr 1M).
#   RESULTS_DIR      Where the harness writes results (default ./results-new).
#   STOP_CONTAINERS  Running containers to stop for the run (space-separated).
#   START_TIMEOUT    Seconds to wait for a server to become ready (default 600).
#
# CPU boost is turned off for the measured runs. Boost and STOP_CONTAINERS are
# restored when the script ends, fails or is interrupted. The script removes only
# the containers and directories it created itself.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
harness=$(cd "$1/bench/vector" && pwd)
: "${PGDATA_PARENT:?set PGDATA_PARENT to a directory on the storage under test}"
server_cpus=${SERVER_CPUS:-0-5,8-13}
client_cpus=${CLIENT_CPUS:-6,7,14,15}
server_mem=${SERVER_MEM:-40g}
export PG_PINECONE_BENCH_DATA=${DATA_DIR:-$here/data}
export BENCH_RESULTS_DIR=${RESULTS_DIR:-$here/results-new}
start_timeout=${START_TIMEOUT:-600}
run_id=$(date +%Y%m%d%H%M%S)-$$
python=$harness/.venv/bin/python
boost_file=/sys/devices/system/cpu/cpufreq/boost

# The server settings of the pg-vector-extensions benchmark (bench.py PG_CONF).
conf=(-c shared_buffers=12GB -c effective_cache_size=32GB -c maintenance_work_mem=16GB -c work_mem=64MB
      -c max_connections=200 -c max_worker_processes=32 -c max_parallel_workers=12
      -c max_parallel_maintenance_workers=11 -c max_parallel_workers_per_gather=0 -c jit=off
      -c max_wal_size=32GB -c checkpoint_timeout=60min -c synchronous_commit=off -c random_page_cost=1.1)

# sudo: the parent may not be readable by this user (for example a data disk owned by postgres).
if ! sudo test -d "$PGDATA_PARENT"; then
  echo "PGDATA_PARENT $PGDATA_PARENT is not a directory" >&2
  exit 1
fi
mkdir -p "$PG_PINECONE_BENCH_DATA" "$BENCH_RESULTS_DIR"

orig_boost=""
[ -e "$boost_file" ] && orig_boost=$(cat "$boost_file")
stopped=""
# What the current server run created; cleanup_server removes only these.
cid=""
pgdata=""
cleanup_server() {
  if [ -n "$cid" ]; then docker rm -f -v "$cid" >/dev/null 2>&1 || true; cid=""; fi
  if [ -n "$pgdata" ]; then sudo rm -rf -- "$pgdata"; pgdata=""; fi
}
restore() {
  cleanup_server
  if [ -n "$orig_boost" ]; then echo "$orig_boost" | sudo tee "$boost_file" >/dev/null; fi
  for c in $stopped; do docker start "$c" >/dev/null; done
  echo "[restore] boost=${orig_boost:-n/a} restarted=[${stopped}]"
}
trap restore EXIT
trap 'exit 130' INT TERM

cd "$harness"
# Download wiki_dpr, build the 1M base set and compute the ground truth once.
# Both configs share the same dataset key, so the second run reuses the cache.
echo "[prep] $(date -Is)"
PY=$python bash scripts/download-datasets.sh wikidpr
"$python" run.py --config configs/akasicdb_cmp_wikidpr_1m_pgpc.yaml --prep-only -v

for c in ${STOP_CONTAINERS:-}; do
  if [ "$(docker inspect -f '{{.State.Running}}' "$c" 2>/dev/null)" = "true" ]; then
    docker stop -t 120 "$c" >/dev/null && stopped="$stopped $c"
  fi
done
if [ -n "$orig_boost" ]; then
  echo 0 | sudo tee "$boost_file" >/dev/null
  echo "[setup] boost=$(cat "$boost_file") (was $orig_boost) stopped=[${stopped}]"
else
  echo "[setup] $boost_file not found: CPU boost left as is. stopped=[${stopped}]"
fi

# Fails the run (and so runs the restore trap) if the container stops or the
# condition does not hold before the deadline.
wait_for() {
  local what=$1 deadline=$2; shift 2
  until "$@"; do
    if [ "$(docker inspect -f '{{.State.Running}}' "$cid" 2>/dev/null)" != "true" ]; then
      echo "server container exited while waiting for $what; last log lines:" >&2
      docker logs --tail 50 "$cid" >&2 || true
      exit 1
    fi
    if [ "$(date +%s)" -ge "$deadline" ]; then
      echo "server not ready ($what) after ${start_timeout} s; last log lines:" >&2
      docker logs --tail 50 "$cid" >&2 || true
      exit 1
    fi
    sleep 2
  done
}
init_done() { docker logs "$cid" 2>&1 | grep -q "PostgreSQL init process complete"; }
accepting() { docker exec "$cid" pg_isready -q -h 127.0.0.1; }

n_runs=0
run_one() {
  local image=$1 config=$2 ip deadline
  cleanup_server
  n_runs=$((n_runs + 1))
  # mkdir without -p fails if the directory exists, so this run owns what it removes.
  local dir="$PGDATA_PARENT/pgpc-harness-$run_id-$n_runs"
  sudo mkdir -- "$dir"
  pgdata=$dir
  cid=$(docker run -d --name "pgpc-harness-$run_id-$n_runs" --cpuset-cpus "$server_cpus" --memory "$server_mem" \
    --shm-size 24g --stop-timeout 120 -e POSTGRES_PASSWORD=bench -v "$pgdata:/var/lib/postgresql" \
    "$image" postgres "${conf[@]}")
  deadline=$(( $(date +%s) + start_timeout ))
  wait_for "initdb" "$deadline" init_done
  wait_for "connections" "$deadline" accepting
  # Connect to the container's bridge address, so no port is published on the host.
  ip=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' "$cid")
  echo "[run] $(date -Is) $image $config ($(docker inspect -f '{{.Image}}' "$cid"))"
  taskset -c "$client_cpus" "$python" run.py --config "configs/$config" \
    --data-dir "$PG_PINECONE_BENCH_DATA/pgdata-unused" \
    --set "external_pg/host=$ip" --set external_pg/port=5432 -v
  cleanup_server
}

run_one pineconeteam/pg_pinecone:0.15.0-pg18 akasicdb_cmp_wikidpr_1m_pgpc.yaml
run_one docker.graphai.io/graphai/akasicdb-lite:v2026.12.1-pg18 akasicdb_cmp_wikidpr_1m_akasicdb.yaml
echo "[done] $(date -Is)"
