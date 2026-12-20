"""Finite controls for i20-mix-sixletters, independent of the asymptotic bound."""
from itertools import product
from math import log
import numpy as np


def multiply(a, b, k):
    poly = {1: 3, 2: 7, 3: 11, 4: 19}[k]
    result = 0
    for _ in range(k):
        if b & 1:
            result ^= a
        a <<= 1
        if a >> k:
            a ^= poly
        b >>= 1
    return result


def table(k):
    q = 1 << k
    mat = np.zeros((q*q, q**3), dtype=np.int64)
    for i, (h, b, a) in enumerate(product(range(q), repeat=3)):
        for u in range(q):
            v = multiply(a, u, k) ^ b
            mat[u*q+v, i] = (-1)**((h & u).bit_count())
    np.testing.assert_array_equal(mat @ mat.T, q*q*np.eye(q*q, dtype=int))
    # Same slope gives q times identity. Distinct slopes meet once.
    for a in range(q):
        within = mat[:, a::q]
        np.testing.assert_array_equal(within.T @ within, q*np.eye(q*q, dtype=int))
        for b in range(a):
            assert np.all(np.abs(within.T @ mat[:, b::q]) == 1)
    return mat


def coefficients(mat):
    # Integer multilinear coefficients, all column functions at once.
    out = mat.copy()
    h = 1
    while h < len(mat):
        for i in range(0, len(mat), 2*h):
            out[i+h:i+2*h] -= out[i:i+h]
        h *= 2
    return out


def carry_test(k):
    mat = table(k)
    coeff = coefficients(mat)
    deg = np.array([i.bit_count() for i in range(len(coeff))])
    assert np.all(coeff % (1 << np.maximum(0, deg-k))[:, None] == 0)
    # Nontrivial signed combinations divisible on every coordinate:
    # sums over all Walsh characters in a j-dimensional subspace.
    q = 1 << k
    tested = 0
    for j in range(1, k+1):
        count = 1 << j
        for offset in range(0, q, count):
            z = mat.reshape(q*q, q, q*q)[:, offset:offset+count, :].sum(axis=1)
            assert np.all(z % count == 0)
            c = coefficients(z // count)
            assert np.all(c[deg > k+j] % 2 == 0)
            assert np.any(c[deg == k+j] % 2 == 1)
            tested += z.shape[1]
    return tested


def mixture(k, n):
    q = 1 << k
    b = table(k)[:, :n]
    s = np.unique(np.asarray(list(product((-1, 1), repeat=n))) @ b.T, axis=0)
    # Sum over every word at every distinct label. Independently compare
    # the algebraically legal fields + cross matrices to the tilted law.
    w = np.asarray(list(product((-1, 1), (-1, 0, 1), repeat=n)))
    x, y = w[:, ::2], w[:, 1::2]
    bx, by = x @ b.T, y @ b.T
    logp = log(2)*(x*y).sum(axis=1) - n*log(7)
    p = np.exp(logp)
    np.testing.assert_allclose(p.sum(), 1.)
    off = b.T @ b - q*np.eye(n, dtype=int)
    assert np.abs(off).max() <= 1
    cross = -((x @ off)*x).sum(axis=1) - (log(2)/q)*((x @ off)*y).sum(axis=1)
    total = np.zeros(len(x))
    hits = np.zeros(len(x), dtype=int)
    for label in s:
        diff = label - bx
        hits += np.all(diff == 0, axis=1)
        tilted = logp + log(2)/q*(diff*by).sum(axis=1) - (diff**2).sum(axis=1)
        fields = (2*bx + (log(2)/q)*by) @ label
        legal = fields + cross - label @ label - q*n - n*log(7)
        np.testing.assert_allclose(tilted, legal, atol=1e-12)
        total += np.exp(legal)
    assert np.all(hits == 1)
    excess = total.sum() - 1
    tv = np.abs(total/total.sum() - p).sum() / 2
    assert 0 <= tv <= excess + 1e-13
    print(f"q={q} n={n} labels={len(s)} excess={excess:.8g} TV={tv:.8g}")
    return len(w)*len(s)


def cosets():
    # All 16 cosets of RM(1,3), integer-weighted with t=1/9.
    code = [sum(((h & x).bit_count() + c) % 2 << x for x in range(8))
            for h, c in product(range(8), range(2))]
    values = [sum(9**(8-(word ^ shift).bit_count()) for word in code)
              for shift in range(256)]
    assert max(values) == values[0] and values.count(max(values)) == 16


if __name__ == "__main__":
    cosets()
    print("carry checks", sum(carry_test(k) for k in range(1, 5)))
    print("label-word checks", sum(mixture(*a) for a in ((1, 6), (2, 5), (3, 4))))
