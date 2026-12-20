"""Exact tests of parity maximizers, integer Gram sections and refresh geometry."""
from itertools import product
import numpy as np

rng = np.random.default_rng(77311)
cube = np.array(list(product([-1, 1], repeat=3)), dtype=np.int64)
even = cube[cube.prod(axis=1) == 1]
feature = (cube + cube[:, [1, 2, 0]] * cube[:, [2, 0, 1]])//2
# Four times the kernel extending a four-letter score to a triple.
kernel = 1 + feature @ even.T
assert set(np.unique(kernel)) == {0, 1, 4}
assert np.all(kernel.sum(axis=1) == 4)


def extend():
    # All words including all unsupported configurations on three blocks.
    valid = np.array(list(product(range(4), repeat=3)))
    extended = np.array(list(product(range(8), repeat=3)))
    weight = np.prod(kernel[extended[:, None, :], valid[None, :, :]], axis=2)
    assert np.all(weight.sum(axis=1) == 4**3)
    counts = [0, 0]
    for step in range(100):
        unary = rng.integers(-1, 2, (3, 4))
        edge = rng.integers(-1, 2, (3, 4, 4))
        if step % 5 == 0:
            unary[0] = 0
            edge[0] = edge[2] = 0
        val = sum(unary[i, valid[:, i]] +
                  edge[i, valid[:, i], valid[:, (i+1)%3]] for i in range(3))
        full = (val == val.max()).reshape(4, 4, 4)
        free = any(full.all(axis=i).any() for i in range(3))
        scores = weight @ val
        assert scores.max() == 64*val.max()
        bad = (cube[extended].prod(axis=2) == -1).any(axis=1)
        assert bool(np.any((scores == scores.max()) & bad)) == free
        counts[int(free)] += 1
    print("no full fiber, full fiber", *counts)


def sections():
    # Each integer Gram entry is scaled by the common denominator 25.
    A = np.array([[5, 0, 3, -4], [0, 5, 4, 3]])
    G = A.T @ A
    assert G[0, 1] == G[2, 3] == 0
    words = np.array(list(product(range(8), repeat=4)))
    table = cube[words]
    for x, y, z in cube:
        f = (table[:, :, 0] == x).astype(int)
        g = ((table[:, :, 1] == y) & (table[:, :, 2] == z)).astype(int)
        mixed = ((f @ A.T)*(g @ A.T)).sum(axis=1)
        cross = ((f @ (G - 25*np.eye(4, dtype=int)))*g).sum(axis=1)
        assert np.array_equal(mixed-cross, 25*(f*g).sum(axis=1))
    print("exact pattern identities", len(words)*8)


def refresh():
    W = np.column_stack((np.ones(8, dtype=int), cube,
                         cube*cube[:, [1, 2, 0]]))
    odd = cube.prod(axis=1) == -1
    direction = 2*odd.astype(int)-1
    assert not np.any(direction @ W)
    for reject in [odd, odd & (np.arange(8) == 0)]:
        old = W[~reject]
        rank = np.linalg.matrix_rank(old)
        for row in W[reject]:
            grows = np.linalg.matrix_rank(np.vstack([old, row])) > rank
            assert grows == (reject.sum() > 1)
        # Uniform old law, off-support-adding shift with no moment change.
        freq = 8*(~reject).astype(int)
        fresh = freq + direction
        assert fresh.min() >= 0 and np.array_equal(fresh @ W, freq @ W)
        r = freq.sum()
        # Retain probability 2/3. Rows use common denominator 3r.
        T = 2*r*np.eye(8, dtype=int)+fresh[None, :]
        assert np.array_equal(T @ W - 3*(freq @ W), 2*(r*W-freq @ W))
        print("old words, homogeneous rank", len(old), rank)


if __name__ == "__main__":
    refresh()
    extend()
    sections()
