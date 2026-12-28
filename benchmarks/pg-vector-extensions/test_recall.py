"""Regression tests for the tie-aware recall in bench.py.

    venv/bin/python -m pytest test_recall.py   (or: venv/bin/python test_recall.py)
"""
import types

import numpy as np

import bench


def make_ds(train, test, gt10):
    train = np.asarray(train, dtype=np.float32)
    test = np.asarray(test, dtype=np.float32)
    gt10 = np.asarray(gt10, dtype=np.int64)
    return types.SimpleNamespace(train=train, test=test, gt=gt10, kth2=bench.kth_sq_dist(train, test, gt10))


def sift_like():
    # One query at the origin. Ids 0-9 are the exact top 10, the 10th (id 9)
    # at distance 300 (squared 90000). Id 10 ties it exactly; id 11 is the
    # nearest integer point beyond it, squared 90001 (distance ~300.00167),
    # which the old cutoff 300 * (1 + 1e-5) + 1e-4 = 300.0031 accepted.
    dim = 4
    train = np.zeros((12, dim))
    for i in range(9):
        train[i, 0] = 100 + i
    train[9] = [300, 0, 0, 0]
    train[10] = [0, 300, 0, 0]       # true tie: 300^2
    train[11] = [300, 1, 0, 0]       # near miss: 300^2 + 1
    return make_ds(train, np.zeros((1, dim)), [list(range(10))])


def test_near_miss_is_not_a_hit():
    ds = sift_like()
    assert bench.recall_of(ds, [list(range(9)) + [11]]) == 0.9


def test_true_tie_is_a_hit():
    ds = sift_like()
    assert bench.recall_of(ds, [list(range(9)) + [10]]) == 1.0


def test_exact_top10_is_full_recall():
    ds = sift_like()
    assert bench.recall_of(ds, [list(range(10))]) == 1.0


def test_float_near_miss_is_not_a_hit():
    # unit-length float vectors: a neighbor 1e-6 farther than the 10th is a miss
    rng = np.random.default_rng(0)
    dim = 32
    q = rng.normal(size=dim)
    q /= np.linalg.norm(q)
    base = []
    for r in np.linspace(0.40, 0.45, 10):
        base.append(q + r * np.eye(dim)[1])
    base.append(q + (0.45 + 1e-6) * np.eye(dim)[1])
    ds = make_ds(base, [q], [list(range(10))])
    assert bench.recall_of(ds, [list(range(9)) + [10]]) == 0.9


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
