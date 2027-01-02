"""Exact binary tests for dense advice, plus numerical trace diagnostics."""
from collections import Counter
from itertools import product
from random import Random

import numpy as np


def dot(x, y):
    return (x & y).bit_count() % 2


def forms(m, count, rng):
    # Monomials stored as masks on (z, x, y) with z in low positions.
    return [[(1 << i)+(1 << j) for i in range(3*m) for j in range(i)
             if rng.randrange(2)] for _ in range(count)]


def polynomial(q, w):
    return sum((v & w) == v for v in q) % 2


def spanning(rows):
    values = [0]
    for v in rows:
        values += [u ^ v for u in values]
    return values


def projected(cols, y):
    return sum(dot(v, y) << j for j, v in enumerate(cols))


def common_plane(qs, m):
    cols = []
    plane = [0]
    for z in range(1, 1 << m):
        if z in plane:
            continue
        if all(polynomial(q, z ^ v) == (polynomial(q, z) ^ polynomial(q, v))
               for q in qs for v in cols):
            cols.append(z)
            plane += [v ^ z for v in plane]
    k = len(cols)
    assert (1+len(qs))*k >= m
    for q in qs:
        linear = sum(polynomial(q, v) << i for i, v in enumerate(cols))
        assert all(polynomial(q, v) == dot(linear, i) for i, v in enumerate(plane))
    return cols, plane


def frequency(q, cols, high):
    return sum((polynomial(q, v | high) ^ polynomial(q, high)) << j
               for j, v in enumerate(cols))


def test_affine():
    rng = Random(523)
    count = checks = 0
    for m in (3, 4, 5, 6):
        for _ in range(4):
            qs = forms(m, 2, rng)
            cols, plane = common_plane(qs, m)
            k = len(cols)
            linear = [[frequency(q, cols, 0)] + [
                frequency(q, cols, 1 << (m+j)) ^ frequency(q, cols, 0)
                for j in range(2*m)] for q in qs]
            pred = Counter()
            for x, y in product(range(1 << m), repeat=2):
                hi = x+(y << m)
                freq = [frequency(q, cols, hi << m) for q in qs]
                for p, row in zip(freq, linear):
                    got = row[0]
                    for i, v in enumerate(row[1:]):
                        if hi & (1 << i):
                            got ^= v
                    assert p == got
                target = projected(cols, x & y)
                for j, u in enumerate(spanning(freq)):
                    pred[j, u ^ target] += 1
                count += 1
            assert max(pred.values()) * 4**k <= 3**k * 4**m
            checks += 4 << k
    print("Contexts and affine predictions including offsets", count, checks)


def test_laws():
    rng = Random(611)
    m = 13
    qs = forms(m, 2, rng)
    cols, plane = common_plane(qs, m)
    # A separate raw sign pair on each advice branch.
    probes = [[rng.randrange(1 << m) for _ in range(2)] for _ in range(4)]
    for _ in range(10000):
        x, y = rng.randrange(1 << m), rng.randrange(1 << m)
        high = (x << m) + (y << (2*m))
        target = projected(cols, x & y)
        freq = [frequency(q, cols, high) for q in qs]
        if all(target not in spanning(freq+[projected(cols, v) for v in pair])
               for pair in probes):
            break
    else:
        raise AssertionError("No test case")
    hist = [Counter(), Counter()]
    for z in plane:
        t = sum(polynomial(q, z | high) << j for j, q in enumerate(qs))
        a, b = (dot(v, z) for v in probes[t])
        hist[dot(x & y, z)][t, a, b, a & b] += 1
    assert hist[0] == hist[1] and sum(hist[0].values()) == len(plane)//2
    print("Isotropic dimension, each list, joint outcomes", len(cols),
          len(plane)//2, len(hist[0]))


def matmul(x, y):
    z = np.einsum("ij,jk->ik", x, y, optimize=False)
    assert np.isfinite(z).all()
    return z


def numerical():
    # Use arbitrary real-valued columns with a positive self reading.
    rng = np.random.default_rng(618)
    count = 0
    for s in range(2, 18):
        for n, m in ((5, 13), (11, 4), (20, 20)):
            left = 2*rng.integers(2, size=(n, s))-1
            right = 2*rng.integers(2, size=(m, s))-1
            left[:, 0] = right[:, 0] = 1
            for rank_drop in (False, True):
                if rank_drop:
                    left[:, -1] = right[:, -1] = 1
                f, g = left/np.sqrt(n), right/np.sqrt(m)
                a, b = matmul(f.T, f), matmul(g.T, g)
                u, _, vt = np.linalg.svd(f, full_matrices=False)
                v, _, wt = np.linalg.svd(g, full_matrices=False)
                contraction = matmul(matmul(v, wt), matmul(vt.T, u.T))
                bound = np.sqrt(s)*np.linalg.norm(a-b)
                assert np.linalg.norm(matmul(contraction, f) - g)**2 <= bound + 1e-9
                z = rng.normal(size=(m, s))
                z[:, 0] += 1-(z*right).sum(axis=1)
                z /= np.sqrt(m)
                test = matmul(f, z.T)
                inner = (contraction.T*test).sum()
                trace = np.linalg.svd(test, compute_uv=False).sum()
                assert 1-np.sqrt(bound)*np.linalg.norm(z) <= inner + 1e-9
                assert inner <= trace + 1e-9
                assert trace <= np.sqrt(min(s, n, m))*np.linalg.norm(test)+1e-9
                count += 1
    print("Numerical contraction cases", count)


if __name__ == "__main__":
    test_affine()
    test_laws()
    numerical()
