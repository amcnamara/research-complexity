"""All two-bit residue identities on three binary planes, including translates."""
from itertools import product

import numpy as np


def line(a, b, h):
    return np.array([(-1)**(h*u) * int(v == ((a*u) ^ b))
                     for u, v in product((0, 1), repeat=2)])


def frame():
    cols = []
    for a in (0, 1):
        for p, q, r in product(product((0, 1), repeat=2), repeat=3):
            cols.append(np.kron(np.kron(line(a, *p), line(a, *q)), line(a, *r)))
    return np.stack(cols, axis=1)


def test():
    B = frame()
    assert B.shape == (64, 128)
    assert np.array_equal(B @ B.T, 16*np.eye(64))
    assert np.max(np.abs(B.T @ B-8*np.eye(128))) == 1
    rows = list(product(range(4), repeat=3))
    hits = np.zeros(64, dtype=int)
    # For each translate restore all values modulo 4 from rows with at
    # most one exceptional coordinate. Sum over any two varying factors
    # vanishes modulo 4, because both line sums are even.
    checks = 0
    for omit in rows:
        grade = [sum(x == y for x, y in zip(row, omit)) for row in rows]
        keep = np.array(grade) <= 1
        assert keep.sum() == 54
        hits += keep
        reconstructed = np.zeros_like(B)
        reconstructed[keep] = B[keep] % 4
        for k in [2, 3]:
            for i, row in enumerate(rows):
                if grade[i] != k:
                    continue
                a, b = [j for j in range(3) if row[j] == omit[j]][:2]
                others = [t for t, w in enumerate(rows)
                          if t != i and w[3-a-b] == row[3-a-b]]
                assert len(others) == 15 and all(grade[t] < k for t in others)
                reconstructed[i] = (-reconstructed[others].sum(axis=0)) % 4
                checks += B.shape[1]
        assert np.array_equal(reconstructed, B % 4)
    assert set(hits) == {54}
    # A genuine carry invisible on the smaller information set.
    z = B[:, 0]+B[:, 16]
    keep0 = np.array([0 not in row for row in rows])
    assert not np.any(z[keep0]) and not np.any(z % 2) and np.any(z % 4)
    print("recovered entries", checks, "hits per row", hits[0],
          "missed by parity-only set", np.count_nonzero(z % 4))


def shifted_sums():
    for size in (4, 8, 16, 32):
        for c in (1/2, 1/4, 1/16):
            x = np.arange(-512, 513)
            weights = np.exp(-c*x*x)
            for b in range(size):
                total = weights[x % size == b].sum()
                u = np.exp(-c*size**2/4)
                assert total <= 1+2*u/(1-u)+1e-14
    print("shifted finite sums", 3*(4+8+16+32))


if __name__ == "__main__":
    test()
    shifted_sums()
