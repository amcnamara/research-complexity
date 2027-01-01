"""Replay the finite tests in mixed.md without constructing tensor powers."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def indicator(p, q, h):
    # Coefficient of X^(q-1) in (1+X)^(h+q-1) over F_p.
    return comb(h+q-1, q-1) % p


def bounds(d, s, q):
    m = comb(d, s)
    n = m*m
    delta = F(1, (m*n)**2)
    degree_count = sum(comb(d, i) for i in range(q))
    lower = m*n / (degree_count * (1+(m*n-1)*delta))
    upper = m*n*n + 2*(m+1)*m*n
    return lower, upper


def residue_tests():
    for p in [2, 3, 5, 7]:
        for t in range(1, 4):
            q = p**t
            for h in range(2*q+2):
                assert indicator(p, q, h) == (h % q == 0)
    # Test all pairs of five-sets in nine points. Relabelings preserve h.
    vertices = list(map(set, combinations(range(9), 5)))
    for a, b in product(vertices, repeat=2):
        h = len(a - b)
        assert h == len(b - a)
        if a != b:
            assert indicator(2, 2, h) + indicator(3, 3, h) <= 1


def weighted_basis():
    # Small independent check of the pivot charging argument over F_2.
    # Every 3 by 3 fitting matrix with nonzero diagonal, every share
    # assignment on a three-level grid satisfying the cross constraints.
    tested = 0
    off = [(i, j) for i in range(3) for j in range(3) if i != j]
    for flags in product(range(2), repeat=len(off)):
        rows = [1 << i for i in range(3)]
        for (i, j), v in zip(off, flags):
            rows[i] += v << j
        for share in product([F(1), F(1, 4), F(1, 16)], repeat=3):
            if any((rows[i] >> j) & 1 and share[i]*share[j] > F(1, 16)
                   for i, j in off):
                continue
            basis = []
            span = {0}
            for i in sorted(range(3), key=share.__getitem__, reverse=True):
                if rows[i] not in span:
                    span.update({x ^ rows[i] for x in span})
                    basis.append(i)
                assert any((rows[j] >> i) & 1 and share[j] >= share[i] for j in basis)
            assert sum(share) <= len(basis) * (1 + 2*F(1, 4))
            tested += 1
    return tested


if __name__ == "__main__":
    residue_tests()
    print("pivot cases", weighted_basis())
    x, cap = bounds(32, 5, 2)
    y, _ = bounds(32, 5, 3)
    assert x*y > 10*cap
    print("mixed gap exceeds 10, size per matrix", comb(32, 5)**3)
