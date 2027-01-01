"""Exact direct fixtures for tangents.md, including wrong representative codes."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial

counts = Counter()
r, k = 4, 12


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def gram(atoms, weights):
    return tuple(tuple(sum(w for A, w in zip(atoms, weights) if i in A and j in A)
                       for j in range(k)) for i in range(k))


def check(atoms, weights, coeff):
    assert all(len(A) == r for A in atoms)
    assert len(atoms) == len(weights) and min(weights) > 0
    M = gram(atoms, weights)
    m = sum(weights)
    b = [tuple(int(i in A) for A in atoms[:3]) for i in range(k)]
    codes = list(product(range(2), repeat=3))
    cs = [tuple(int(i in A) for i in range(3)) for A in atoms]
    # The first three labels furnish this fixture's basis.
    readings = {h: tuple(dot(coeff(h), c) for c in cs) for h in codes}
    for h in codes:
        assert readings[h][:3] == h and sum(map(abs, coeff(h))) <= 18
    assert all(tuple(i in A for A in atoms) == readings[b[i]] for i in range(k))
    A = [tuple(int(readings[b[i]][a]) for i in range(k)) for a in range(len(atoms))]
    assert sum(w * (sum(col)-r)**2 for w, col in zip(weights, A)) == 0
    assert sum(sum(row) for row in M) == r*r*m
    assert sum(M[i][i] for i in range(k)) == r*m

    # An explicit injection for the finitely many discrepancies of this fixture.
    projection = tuple(1009**i for i in range(k))
    P, xi = {}, F(1)
    for i, h in product(range(k), codes):
        diff = tuple(M[i][j]-dot(coeff(h), M[j][:3]) for j in range(k))
        P[i, h] = abs(dot(diff, projection))
        norm = max(map(abs, diff))
        assert (norm == 0) == (P[i, h] == 0) == (h == b[i])
        if norm:
            xi = min(xi, F(P[i, h], norm))
        counts['discrepancies'] += 1
    C = 1 + 3*factorial(3)
    R = C*C*factorial(3)**2/xi
    for i, h in product(range(k), codes):
        bad = sum(w for x, w in zip(readings[h], weights) if x not in (0, 1))
        sq = sum(w*(x-(i in A))**2 for x, w, A in zip(readings[h], weights, atoms))
        assert bad <= factorial(3)**2*sq and sq <= C*P[i, h]/xi
        assert bad <= R*P[i, h]
        counts['nonbinary'] += int(bad > 0)
        for j, g in product(range(k), codes):
            pred = sum(w*x*y for w, x, y in zip(weights, readings[h], readings[g]))
            err = abs(pred - M[i][j])
            assert err <= (P[i, h]+C*P[j, g])/xi
            assert err <= R*(P[i, h]+P[j, g])
            counts['pair_bounds'] += 1

    uniform = gram(list(combinations(range(k), r)), [1]*495)
    den = uniform[0][0]+uniform[1][1]-2*uniform[0][1]
    for a in [0, F(1, 13), 2]:
        dis = [F(M[i][i]+M[j][j]-2*M[i][j], den)+a
               for i, j in combinations(range(k), 2)]
        assert min(dis) == a
        counts['minimum_disagreement'] += 1


# Repeated doubletons, determinant of the chosen basis is -2.
tri = [{0, 1, 3, 4}, {0, 2, 3, 5}, {1, 2, 4, 5}]


def halves(h):
    a, b, c = h
    return F(a+b-c, 2), F(a+c-b, 2), F(b+c-a, 2)


for law in [(2, 3, 5), (1, 4, F(1, 2**70))]:
    check(tri, law, halves)
# The fourth mask is the second plus the third minus the first.
rect = [{0, 3, 4, 5}, {0, 1, 4, 5}, {2, 3, 4, 5}, {2, 1, 4, 5}]
for law in [(1, 1, 1, 1), (17, 1, F(3, 7), 5)]:
    check(rect, law, lambda h: (h[0], h[1]-h[0], h[2]))

# Strict flag. A pin in the core, four distinct additions, four spare labels.
flag = [{0, 1, 2, i} for i in range(3, 7)]
tests = (7, 8, 9, 10)
for j, mask in enumerate(flag):
    assert mask - set().union(*flag[:j])
    for bits in product(range(2), repeat=r):
        word = {0} | {x for x, hit in zip(tests, bits) if hit}
        assert all(len(A & word) == 1 for A in flag[:j+1])
        for row in product(range(2), repeat=r):
            subset = {x for x, hit in zip(tests, row) if hit}
            price = subset | set(range(1, 1+r-len(subset)))
            assert len(price) == r and len(price & word) == dot(bits, row)
            counts['flag_pairings'] += 1
assert counts['nonbinary'] > 0
print(dict(counts))
