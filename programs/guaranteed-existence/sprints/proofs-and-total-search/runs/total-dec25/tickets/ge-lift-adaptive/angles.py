"""Finite controls for (29)–(34). Only the last test uses floating point."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, exp, fsum, prod, sqrt


def pairs(n):
    # Shift distances of either parity, including off-center, disjoint slices.
    # Fix one shift and all possible counts, vary the pair distance.
    tests = 0
    for a in (0, 1):
        for dist in range(n + 1):
            b = a ^ ((1 << dist) - 1)
            obs = Counter(
                ((x ^ a).bit_count(), (x ^ b).bit_count())
                for x in range(1 << n)
                if not x.bit_count() % 2
            )
            for s in range(a, n + 1, 2):
                for t in range(b.bit_count() % 2, n + 1, 2):
                    assert (s + t - dist) % 2 == 0
                    common = (s + t - dist) // 2
                    changed = (s - t + dist) // 2
                    if min(common, changed) < 0:
                        target = 0
                    else:
                        target = comb(n - dist, common) * comb(dist, changed)
                    assert target == obs[s, t]
                    tests += 1
    return tests


def project():
    # Uniform Walsh basis, unequal multiplicities, exact trace identity (30).
    n = 8
    rows = [tuple((-1) ** (i & t).bit_count() for t in range(n)) for i in range(n)]
    weights = [F(i + 1, 36) for i in range(n)]

    def inner(a, b):
        return F(sum(x * y for x, y in zip(a, b)), n)

    for L in range(1, 40):
        top = [i for i, w in enumerate(weights) if L * w >= 1]
        assert len(top) <= L
        loss = 0
        for i, j in product(range(n), repeat=2):
            r = inner(rows[i], rows[j])
            s = sum(inner(rows[i], rows[t]) * inner(rows[t], rows[j]) for t in top)
            loss += weights[i] * weights[j] * (r - s) ** 2
        assert loss == sum(w * w for w in weights if L * w < 1)
        assert loss <= F(1, L)


def patterns():
    # An exchangeable but nonuniform sign-column distribution.
    rows = 8
    cols = list(product((-1, 1), repeat=rows))
    mult = [1 + abs(sum(c)) for c in cols]
    freq = Counter()
    masks = list(combinations(range(rows), 3))
    for k in range(4):
        for S in combinations(range(rows), k):
            freq[S] = F(
                sum(m * prod(c[t] for t in S) for c, m in zip(cols, mult)), sum(mult)
            )
        assert len({freq[S] for S in freq if len(S) == k}) == 1
    for signs in product((-1, 1), repeat=3):
        obs = set()
        for T in masks:
            total = F(
                sum(m for c, m in zip(cols, mult) if tuple(c[t] for t in T) == signs),
                sum(mult),
            )
            obs.add(total)
            pol = sum(
                freq[tuple(T[i] for i in S)] * prod(signs[i] for i in S)
                for k in range(4)
                for S in combinations(range(3), k)
            )
            assert total == pol / 8
        assert len(obs) == 1 and min(obs) > 0
    return len(masks) * 8


def determinant(m):
    if not m:
        return 1
    return sum(
        (-1) ** i * a * determinant([row[:i] + row[i + 1 :] for row in m[1:]])
        for i, a in enumerate(m[0])
    )


def span():
    # Include dependent sign rows. A rank defect must be reflected in the
    # absence of any full-rank set of distinct column types.
    rows = [(1,) + x for x in product((-1, 1), repeat=4)]
    hits = Counter()
    for M in combinations(rows, 4):
        gram = [[sum(a * b for a, b in zip(x, y)) for x in M] for y in M]
        counts = Counter(zip(*M))
        weights = [
            determinant(list(T)) ** 2 * prod(counts[x] for x in T)
            for T in combinations(counts, 4)
        ]
        assert determinant(gram) == sum(weights)
        hits[any(weights)] += 1
    assert min(hits[False], hits[True]) > 0
    return hits


def gaussian(n):
    # One block, projection onto the constant vector. At the exact central
    # slice its unprojected correlation with that direction is 1/2.
    def g(x, r):
        v = 1 - r * r
        return exp(-0.5 * x * x * r * r / v) / sqrt(v)

    s = n // 2
    a = n // 4
    r = (n - 2 * a) / n
    t = 0.75
    total = comb(n, s)
    # Equation (31), twice. Under the slice use the overlap with the
    # orientation. Under uniform positive parity use even counts.
    one = fsum(
        (comb(a, j) * comb(n - a, s - j) / total)
        * g((n - 2 * (s + a - 2 * j)) / sqrt(n), t)
        for j in range(a + 1)
    )
    two = fsum(
        (comb(n, j) / (1 << (n - 1)))
        * g((n - 2 * j) / sqrt(n), t)
        * g((n - 2 * j) / sqrt(n), r)
        for j in range(0, n + 1, 2)
    )
    goal = 1 / sqrt(1 - (r * t) ** 2)
    pair = (
        comb(a, a // 2) * comb(n - a, (n - a) // 2) * (1 << (n - 1)) / (total * total)
    )
    return abs(one - goal), abs(two - goal), abs(pair - 1 / sqrt(1 - r * r))


if __name__ == "__main__":
    print("Parity-conditioned intersections", sum(pairs(n) for n in range(2, 17)))
    project()
    print(
        "Walsh trace thresholds 39, pattern checks", patterns(), "span checks", span()
    )
    for n in (128, 512, 2048):
        errors = gaussian(n)
        print("Kernel errors", n, *(f"{x:.7f}" for x in errors))
        assert max(errors) < 2 / n
