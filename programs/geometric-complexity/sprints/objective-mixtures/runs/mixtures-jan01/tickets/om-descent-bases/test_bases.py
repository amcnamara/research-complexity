"""Exact identities for the three-bit restriction. No negative body assumed."""

from itertools import combinations, product
from math import comb

bits = tuple(product((0, 1), repeat=3))
labels = frozenset(range(6))
words = {x: frozenset(2*i + v for i, v in enumerate(x)) for x in bits}
sets = [frozenset(t) for k in range(7) for t in combinations(labels, k)]
monomials = [m for m in sets if len(m) <= 2]


def loss(x, row):
    j = len(words[x] & row)
    return 1 - j + comb(j, 2)


for row in sets:
    assert sum((-1)**sum(x) * loss(x, row) for x in bits) == 0

count = 0
for x, hit in words.items():
    tight = [row for row in sets if loss(x, row) == 0]
    assert len(tight) == 48
    assert all(sum(loss(y, row) for row in tight) > 0 for y in bits if y != x)
    i, j = sorted(hit)[:2]
    for m in monomials:
        # Subtract the constant times g. Reconstruct every other coefficient
        # from the tight evaluations of a single monomial by linear identities.
        def p(*t):
            assert frozenset(t) in tight
            return int(m.issubset(t))

        a = {v: p(v) for v in hit}
        for z in labels - hit:
            a[z] = p(i, z) - p(i) + p(j, z) - p(j) - p(i, j, z) + p(i, j)
        b = {(v, u): p(v, u) - a[v] - a[u]
             for v, u in combinations(sorted(labels), 2) if {v, u} & hit}
        for v, u in combinations(sorted(labels - hit), 2):
            b[v, u] = p(i, v, u) - p(i, v) - p(i, u) + p(i)
        for row in sets:
            residual = sum(a[v] for v in row)
            residual += sum(b[t] for t in combinations(sorted(row), 2))
            assert int(m <= row) == int(not m) * loss(x, row) + residual
            count += 1

print(f"{count} exact quadratic identities, {len(sets)} parity identities, "
      "8 distinct tight families")
