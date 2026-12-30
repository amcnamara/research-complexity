"""Exact controls for (7) and (27). Run with Python 3, assertions enabled."""

from fractions import Fraction as Q
from itertools import combinations
from math import gcd


def rank(rows):
    """Real rank of short integer vectors, with exact integer row operations."""
    basis = {}
    for v in rows:
        for j in range(len(v)):
            val = v[j]
            if not val:
                continue
            if j not in basis:
                basis[j] = v
                break
            p = basis[j]
            v = [p[j] * a - val * b for a, b in zip(v, p, strict=True)]
            g = gcd(*v)
            if not g:
                break
            v = [a // g for a in v]
    return len(basis)


def cancellation():
    m = 4
    words = range(2**m)
    left = {3: 1, 7: 4, 14: 2}
    right = {6: 2, 10: 1, 15: 3}
    a = [2 - x.bit_count() + 3 * (x & 1) for x in words]
    b = [1 + y.bit_count() - 5 * (y >> 3) for y in words]
    u = [a[x] + left.get(x, 0) for x in words]
    v = [b[y] + right.get(y, 0) for y in words]

    def residual(w, x):
        interp = (1 - x.bit_count()) * w[0]
        interp += sum(w[1 << j] for j in range(m) if x & (1 << j))
        return w[x] - interp

    table = []
    for x in words:
        row = []
        for y in words:
            actual = u[x] * v[y] - a[x] * v[y] - left.get(x, 0) * b[y]
            assert actual == left.get(x, 0) * right.get(y, 0)
            assert actual == residual(u, x) * residual(v, y) >= 0
            if x.bit_count() <= 1 or y.bit_count() <= 1:
                assert not actual
            row.append(actual)
        table.append(row)
    assert rank(table) == 1
    table[7][10] += 1  # a second product, with the same projection supports
    assert rank(table) == 2
    print("signed interpolation: 256 pairs, ranks 1 and 2")


def small_family():
    # A miniature of (27), outside the asymptotic threshold.
    t, m = 1, 4
    r, k, h = 2**t, m - t, m - t + 1
    words = range(2**m)
    linear = [[(x >> j) & 1 for x in words] for j in range(m)]
    affine = [[1 for _ in words]] + linear

    def values(prefix, u):
        return [
            1 + sum(u**(j + 1) * ((x >> j) & 1) for j in range(k))
            if x and x >> k == prefix else 0 for x in words
        ]

    slots = []
    for a in range(r):
        for b in range(r):
            for _ in range(2 * h):
                u = len(slots) + 1
                slots.append((values(a, u), values(b, u**h)))
    n = len(slots)
    assert n == 2 * r * r * h
    matrix = [[fx * gy for fx in f for gy in g] for f, g in slots]
    assert rank(matrix) == n
    for x in words:
        for y in words:
            assert sum(bool(f[x] * g[y]) for f, g in slots) == (2 * h if x and y else 0)

    minors = 0
    cost = 0
    for side in (0, 1):
        rows = [slot[side] for slot in slots]
        other = [slot[1 - side] for slot in slots]
        cost += sum(bool(v) for row in rows for v in row)
        assert rank(rows) == r * h
        for a in range(r):
            block = [row for row in rows if row[(a << k) + 1]]
            assert len(block) == 2 * r * h and rank(block) == h
            for subset in combinations(block, h):
                assert rank(subset) == h
                minors += 1
        for x in words:
            opposite = [y for f, y in zip(rows, other, strict=True) if f[x]]
            if not x:
                assert not opposite
                continue
            assert len(opposite) == 2 * r * h
            assert rank(opposite) == r * h
            quotient_rank = rank(opposite + affine) - (m + 1)
            assert len(opposite) - quotient_rank == r * h + m
    assert Q(cost, len(words)) == 4 * r * h * (1 - Q(1, len(words)))
    print(f"miniature: {n} independent products, {minors} independent bank subsets,"
          f" s={Q(cost, len(words))}, nonzero-word quotient nullity {r*h+m}")


def large_parameters(t):
    # Only scalar inequalities. Bound the deleted point mass by 1/m.
    r = 2**t
    m = r**2
    k = m - t
    h = k + 1
    d, n = m**2, 2 * m * h
    density = Q(r - 1, r**2)
    low, high = 4 * r * h * (1 - Q(1, m)), 4 * r * h
    assert high < Q(d, 32) and Q(2, r) <= 16 * low / d
    assert high < Q(d, 20) and k**2 - d // 4 > 2 * h
    assert low * (1 - Q(1, m)) * r * h >= Q(m**3, 4)
    assert 16 * low / d >= Q(16, r) and r * h >= Q(m * r, 32)
    assert Q(r - 1, 2 * r - 1) > Q(1, 8) > d / (16 * low) * Q(2, r)
    assert Q(r * h, 1) / ((1 - Q(1, r)) * (n - d // 8)) < Q(1, 2)
    assert d / low <= r and 2 * h >= m
    assert ((2 * r - 1) * h + 1) * density >= Q(m, 2)
    assert 2 * r * h * density >= Q(3 * m, 4)
    print(f"r={r}, m={m}: group cost <= {high} < d/20, scalar checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use assertions for this replay.")
    cancellation()
    small_family()
    for exponent in (7, 8, 10):
        large_parameters(exponent)
