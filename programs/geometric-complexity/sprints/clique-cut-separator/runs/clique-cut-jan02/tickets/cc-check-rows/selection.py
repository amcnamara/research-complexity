"""Exact finite tests of determinant selection and deletion sums.

Only combinatorial set choices and integer determinants are used. Reconstruct
each omitted observation by Cramer's rule and check even the redundant entries.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def det(a):
    """Fraction-free determinant with row pivoting."""
    a = [list(r) for r in a]
    n = len(a)
    previous = sign = 1
    for j in range(n-1):
        if not a[j][j]:
            i = next((i for i in range(j+1, n) if a[i][j]), None)
            if i is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign *= -1
        p = a[j][j]
        for i in range(j+1, n):
            for h in range(j+1, n):
                value = p*a[i][h] - a[i][j]*a[j][h]
                a[i][h], rem = divmod(value, previous)
                assert rem == 0
        previous = p
    return sign*a[-1][-1]


def change(g, v, sign):
    return [[x + sign*a*b for x, b in zip(row, v)] for row, a in zip(g, v)]


def test(n, k, extra, rare):
    t = 1 + n + int(rare)
    m = (1+2*k*k)*t
    special = 2**n-1
    X = list(range(m+extra-1)) + [special]
    assert len(X) < 2**n
    raw, reduced = {}, {}
    G = [[0]*t for _ in range(t)]
    for x in X:
        bits = tuple((x >> i) & 1 for i in range(n))
        core = (1,) + bits
        # Force the exceptional observation to occur exactly once, when used.
        tag = (int(x == special),) if rare else ()
        reduced[x] = core + tag
        raw[x] = core + ((1, bits[0]+bits[1], (1 << 75)*tag[0], 3*tag[0]) if rare else ())
        G = change(G, reduced[x], 1)
    volume = {}
    for omit in combinations(X, extra):
        g = G
        for x in omit:
            g = change(g, reduced[x], -1)
        volume[omit] = det(g)
    assert len(volume) == comb(len(X), m)
    omit = max(volume, key=volume.get)
    D = [x for x in X if x not in omit]
    base = volume[omit]
    singular = sum(d == 0 for d in volume.values())
    assert base > 0 and min(volume.values()) >= 0
    if rare:
        assert special in D and singular >= comb(len(X)-1, extra-1)
    g = G
    for x in omit:
        g = change(g, reduced[x], -1)
    largest = 0
    for z in omit:
        u = reduced[z]
        aug = change(g, u, 1)
        deletions = [det(change(aug, reduced[x], -1)) for x in D+[z]]
        assert max(deletions) == deletions[-1] == base
        assert sum(deletions) == (m+1-t)*det(aug)
        numerators = []
        for j in range(t):
            h = [row[:j]+[entry]+row[j+1:] for row, entry in zip(g, u)]
            numerators.append(det(h))
        mu = [sum(v*c for v, c in zip(reduced[x], numerators)) for x in D]
        recovered = [sum(c*raw[x][j] for c, x in zip(mu, D)) for j in range(len(raw[z]))]
        assert recovered == [base*v for v in raw[z]]
        norm2 = Q(sum(c*c for c in mu), base**2)
        assert norm2 == Q(det(aug), base)-1
        assert norm2 <= Q(t, m+1-t) < Q(1, 2*k*k)
        largest = max(largest, norm2)
    print("n k s t m subsets singular omitted max-square", n, k, len(raw[special])-n-1,
          t, m, len(volume), singular, len(omit), largest)


if __name__ == "__main__":
    for args in [(5, 1, 2, False), (5, 1, 2, True), (7, 2, 1, True),
                 (8, 3, 1, True), (10, 5, 1, True)]:
        test(*args)
