#!/bin/bash
# Downloads the two datasets into data/ and prepares Cohere 1M.
#   SIFT1M: ann-benchmarks HDF5 (1,000,000 x 128, 10,000 queries, exact L2 top-100)
#   Cohere 1M: VectorDBBench parquet (1,000,000 x 768, 1,000 queries), converted
#              by convert_cohere.py to the same HDF5 layout
# Downloads use HTTPS only (redirects included), and every file is checked
# against the SHA-256 of the copy used for the published results.
set -eu
cd "$(dirname "$0")"
python="${PYTHON:-venv/bin/python}"

sha256() {
  if command -v sha256sum >/dev/null; then sha256sum "$1" | cut -d' ' -f1
  else shasum -a 256 "$1" | cut -d' ' -f1; fi
}

# fetch <url> <path> <sha256>
fetch() {
  local url="$1" out="$2" want="$3"
  if [ ! -f "$out" ]; then
    curl -fL --proto '=https' --proto-redir '=https' -o "$out.part" "$url"
    mv "$out.part" "$out"
  fi
  local got
  got=$(sha256 "$out")
  if [ "$got" != "$want" ]; then
    echo "SHA-256 mismatch for $out: got $got, want $want" >&2
    echo "Remove the file and run this script again." >&2
    exit 1
  fi
  echo "verified $out"
}

mkdir -p data/cohere1m
fetch https://ann-benchmarks.com/sift-128-euclidean.hdf5 data/sift-128-euclidean.hdf5 \
  dd6f0a6ed6b7ebb8934680f861a33ed01ff33991eaee4fd60914d854a0ca5984
base=https://assets.zilliz.com/benchmark/cohere_medium_1m
fetch "$base/train.parquet" data/cohere1m/train.parquet \
  de6b84eb08fc5203a56eef619970a14f5cae08d0a0ae0bcd23b8058d7045f381
fetch "$base/test.parquet" data/cohere1m/test.parquet \
  a2ec76c907da22e5533ce31c1105e4fd4d3c4597915a7771d5e41897a95ecbed
fetch "$base/neighbors.parquet" data/cohere1m/neighbors.parquet \
  30e7467766be3e2a6b167df16388a4a35e38fa6cc9e593fb659cce81ffde0940

if [ ! -f data/cohere-768-euclidean.hdf5 ]; then
  "$python" convert_cohere.py data/cohere1m data/cohere-768-euclidean.hdf5
fi
ls -l data
