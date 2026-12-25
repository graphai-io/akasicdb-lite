"""VectorDBBench Cohere 1M parquet -> ann-benchmarks style HDF5: vectors normalized to unit length, exact L2 ground truth."""
import sys, numpy as np, pyarrow.parquet as pq, h5py
src, out = sys.argv[1], sys.argv[2]

def load(name):
    t = pq.read_table(f"{src}/{name}")
    ids = t.column("id").to_numpy()
    emb = np.stack(t.column("emb").to_numpy(zero_copy_only=False)).astype(np.float32)
    order = np.argsort(ids)
    return ids[order], emb[order]

tid, train = load("train.parquet")
qid, test = load("test.parquet")
assert (tid == np.arange(len(tid))).all(), "train ids are not 0..n-1"
# unit length, so that L2 order equals cosine order (the embeddings are meant for cosine)
train /= np.linalg.norm(train, axis=1, keepdims=True)
test /= np.linalg.norm(test, axis=1, keepdims=True)
print("train", train.shape, "test", test.shape, "norms", np.linalg.norm(train[:5], axis=1))
k = 100
bn = (train ** 2).sum(1)
best_d = np.full((len(test), k), np.inf, dtype=np.float32)
best_i = np.zeros((len(test), k), dtype=np.int64)
for s in range(0, len(train), 100_000):
    blk = train[s:s + 100_000]
    d = bn[s:s + 100_000][None, :] - 2 * test @ blk.T + (test ** 2).sum(1)[:, None]
    cand_d = np.concatenate([best_d, d], 1)
    cand_i = np.concatenate([best_i, np.arange(s, s + len(blk))[None, :].repeat(len(test), 0)], 1)
    part = np.argpartition(cand_d, k, axis=1)[:, :k]
    best_d = np.take_along_axis(cand_d, part, 1)
    best_i = np.take_along_axis(cand_i, part, 1)
order = np.argsort(best_d, 1)
best_d = np.sqrt(np.maximum(np.take_along_axis(best_d, order, 1), 0))
best_i = np.take_along_axis(best_i, order, 1)
# exact distances recomputed in float64 for the stored ids
for qi in range(len(test)):
    best_d[qi] = np.sqrt(((train[best_i[qi]].astype(np.float64) - test[qi]) ** 2).sum(1))
o = np.argsort(best_d, 1)
best_d = np.take_along_axis(best_d, o, 1); best_i = np.take_along_axis(best_i, o, 1)
try:
    nb = pq.read_table(f"{src}/neighbors.parquet")
    ref = np.stack(nb.column("neighbors_id").to_numpy(zero_copy_only=False))[np.argsort(nb.column("id").to_numpy())]
    agree = np.mean([len(set(ref[i][:10]) & set(best_i[i][:10])) / 10 for i in range(len(test))])
    print("agreement with VectorDBBench top-10:", agree)
except Exception as e:
    print("no reference check:", e)
with h5py.File(out, "w") as f:
    f["train"] = train; f["test"] = test; f["neighbors"] = best_i; f["distances"] = best_d
    f.attrs["distance"] = "euclidean"
print("wrote", out)
