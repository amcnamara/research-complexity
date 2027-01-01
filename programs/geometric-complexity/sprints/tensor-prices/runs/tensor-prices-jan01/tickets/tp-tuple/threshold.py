"""Exact full-support fixture for threshold.md. Run with Python 3.12 or newer."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

K = 9
pairs = list(combinations(range(K), 2))
masks = list(combinations(range(K), 3))
bits = range(8)
alpha = F(1, 8400)
base = F(1, len(masks))
# One coordinate per empty, singleton or pair index on three logical bits.
indices = [i for i in bits if i.bit_count() <= 2]


def binary(b):
    return tuple(int(i & b == i) for i in indices)


def signed(a):
    return tuple((-1) ** i.bit_count() * v for i, v in zip(indices, binary(a)))


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def fields(coeff):
    """Vary the uniform law by sum_i coeff_i times alpha*(e_{0i}-e_{i8})."""
    weights = dict.fromkeys(masks, base)
    for i, c in enumerate(coeff, 1):
        j, k = i % 7 + 1, (i + 1) % 7 + 1
        for u, v, sign in ((i, j, 1), (i, k, 1), (j, k, -1)):
            for end, direction in ((0, 1), (8, -1)):
                weights[tuple(sorted((u, v, end)))] += alpha * c * sign * direction / 2
    assert sum(weights.values()) == 1 and min(weights.values()) > 0
    w = {p: sum(m for t, m in weights.items() if set(p) <= set(t)) for p in pairs}
    for p in pairs:
        u, v = p
        delta = coeff[v - 1] if u == 0 and v < 8 else 0
        if v == 8 and u > 0:
            delta -= coeff[u - 1]
        assert w[p] == F(1, 12) + alpha * delta
    # Evaluate dual directions e_{0i} minus a constant at the central law.
    readings = tuple(-(w[0, i] - sum(w.values()) / 36) / alpha for i in range(1, 8))
    assert readings == tuple(-c for c in coeff)
    return w[0, 1], readings


def fixture():
    # Small instance U=I, V=G. Check every binary candidate in the cube.
    cube = list(product((0, 1), repeat=7))
    kept = [z for z in cube if all(dot(signed(a), z) >= 0 for a in bits)]
    assert (0,) * 7 in kept and all(binary(b) in kept for b in bits)
    old, center = fields([0] * 7)
    assert old > 0 and all(dot(center, z) == 0 for z in cube)
    for b in bits:
        # The old body is a segment in direction e_{01} plus an unpriced segment.
        # A further perturbation on the latter selects its endpoint.
        old, q = fields([1 - 2 * x for x in binary(b)])
        assert old > 0
        assert all(dot(q, binary(b)) > dot(q, z) for z in cube if z != binary(b))
    table, stats = {}, Counter()
    for a in bits:
        old, q = fields(signed(a))
        assert old > 0 and max(dot(q, z) for z in kept) == 0
        for b in bits:
            j = (a & b).bit_count()
            entry = -dot(q, binary(b))
            assert entry == (j - 1) * (j - 2) // 2
            table[a, b] = entry
            for endpoint, _ in product((0, 1), repeat=2):
                loss = old - (endpoint * old + dot(q, binary(b)))
                assert loss == entry + old * (1 - endpoint)
                stats["zero" if not loss else "positive"] += 1
    print("Binary candidates in P", len(kept), "endpoint pairs", dict(stats))
    return table


def blocks(g):
    # Include a partially filled last block. Each side indexes its maps alone.
    m = 8
    local = [tuple((x >> i) & 7 for i in range(0, m, 3)) for x in range(1 << m)]
    counts = Counter()
    for a, row in enumerate(local):
        for b, col in enumerate(local):
            h = (a & b).bit_count()
            values = [g[i, j] for i, j in zip(row, col)]
            if not h:
                assert values == [1, 1, 1]
                counts["disjoint"] += 1
            elif h == 1:
                assert prod(values) == 0 and sum(values) == 2
                counts[values.index(0)] += 1
    assert counts["disjoint"] == 3**m
    assert [counts[i] for i in range(3)] == [3**m, 3**m, 2 * 3 ** (m - 1)]
    print("Disjoint and single hits by detecting block", dict(counts))


if __name__ == "__main__":
    blocks(fixture())
