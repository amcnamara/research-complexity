"""Exact finite checks for the supervisor's restricted ordering bound."""

from fractions import Fraction
from itertools import combinations
from math import comb, lcm


def check(n):
    vertices = range(n)
    edges = list(combinations(vertices, 2))
    triples = list(combinations(vertices, 3))
    unit = lcm(*range(1, n + 1))
    # Each subset size is equally likely. Test all possible numbers of bad outsiders.
    for bad in range(n - 2):
        p = sum(Fraction(comb(n - 3 - bad, s), comb(n - 3, s))
                for s in range(n - 2)) / (n - 2)
        assert p == Fraction(1, bad + 1)
    exact = 0
    total = 1 << len(edges)
    for bits in range(total):
        pred = [0] * n
        for j, (a, b) in enumerate(edges):
            if bits & (1 << j):
                pred[b] |= 1 << a
            else:
                pred[a] |= 1 << b
        indeg = [p.bit_count() for p in pred]
        source = int(0 in indeg)
        top = 0
        excess = 0
        for i, j, k in triples:
            if (pred[j] >> i & 1) == (pred[k] >> j & 1) == (pred[i] >> k & 1):
                # The predecessor union contains the three internal vertices.
                q = (pred[i] | pred[j] | pred[k]).bit_count() - 2
                top += int(q == 1)
                for x in (i, j, k):
                    assert 1 <= indeg[x] <= q
                    excess += unit // indeg[x] - unit // q
        h = source + top
        assert h <= 1 and h * unit + 2 * excess >= unit
        # Compute components independently by transitive closure.
        reach = [p | (1 << j) for j, p in enumerate(pred)]
        for j in vertices:
            for i in vertices:
                if reach[i] & (1 << j):
                    reach[i] |= reach[j]
        small = all(reach.count(p) <= 3 for p in reach)
        if small:
            assert h == 1 and excess == 0
            exact += 1
        if n == 4 and not small:
            assert h == 0 and 2 * excess == 3 * unit
    print(n, total, exact)


if __name__ == "__main__":
    print("vertices, tournaments, all components of size at most three")
    for size in range(1, 7):
        check(size)
