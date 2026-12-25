#!/bin/bash
# Usage: run.sh <out-dir> [bench.py args...]
#
# Turns CPU boost off for the run and, if STOP_CONTAINERS names any running
# containers (space-separated), stops them. Both are restored when the run
# ends, fails or is interrupted.
#   STOP_CONTAINERS="mydb" ./run.sh results/sift1m --dataset data/sift-128-euclidean.hdf5 --curve
set -u
cd "$(dirname "$0")"
out="$1"; shift
python="${PYTHON:-venv/bin/python}"
boost_file=/sys/devices/system/cpu/cpufreq/boost
orig_boost=""
[ -e "$boost_file" ] && orig_boost=$(cat "$boost_file")
stopped=""
restore() {
  if [ -n "$orig_boost" ]; then echo "$orig_boost" | sudo tee "$boost_file" >/dev/null; fi
  for c in $stopped; do docker start "$c" >/dev/null; done
  echo "[restore] boost=${orig_boost:-n/a} restarted=[${stopped}]"
}
trap restore EXIT
trap 'exit 130' INT TERM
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
"$python" bench.py --out "$out" "$@"
