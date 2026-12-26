"""Exact checks of bound.md and the matched profiles. Python standard library."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

G = range(16)
B = {4, 8, 12}
C = {3, 7, 11, 15}
J = set(G) - B - C - {0}
U = [8, 2, 2, 4] + [0, 2, 2, 4] * 3


def chi(a, i):
    return 1 - 2 * ((a & i).bit_count() % 2)


def plane(p):
    x, y, z, t = p
    return x ^ y ^ z ^ t == 0


def theta(i, j):
    assert i != j
    if i ^ j in B:
        return U[i] + U[j]
    if min(i, j) == 0:
        return 6 if i ^ j in C else 4
    return 0


def in_quotient():
    counts = Counter()
    lifted = 0
    for d in range(1, 16):
        cells = [i for i in G if i < i ^ d]
        weights = {i: U[i]+U[i ^ d] for i in cells}
        coeff = {i: theta(i, i ^ d) for i in cells}
        negative = {i: weights[i]-6-coeff[i] for i in cells}
        planes = [p for p in combinations(cells, 4) if plane(p)]
        assert len(planes) == 14
        assert max(sum(weights[i] for i in p) for p in planes) <= 24
        lifted += len(planes)
        if d in C:
            assert all((coeff[i], negative[i]) == ((6, 0) if i == 0 else (0, -2))
                       for i in cells)
            counts["quarter"] += 1
        elif d in J:
            h = [i for i in cells if i == 0 or negative[i]]
            assert tuple(h) in planes
            for i in cells:
                want = (4, 0) if i == 0 else (0, -4) if i in h else (0, 0)
                assert (coeff[i], negative[i]) == want
            counts["restricted half"] += 1
        else:
            assert all(negative[i] == -6 for i in cells)
            assert sum(q > 6 for q in coeff.values()) == 3
            counts["three positives"] += 1
    return counts, lifted


def clipping(A, E):
    F = [a+e for a, e in zip(A, E, strict=True)]
    total = sum(F)
    r = sum(U[i]*A[i] for i in G)-3*total
    diag = sum(U[i]*A[i]**2-3*F[i]**2 for i in G)
    off = sum((U[i]+U[j]-6)*F[i]*F[j] - theta(i, j)*(F[i]*F[j]-A[i]*A[j])
              for i, j in combinations(G, 2))
    H = [U[i]*A[i]+sum((theta(i,j)-U[i])*F[j] for j in G if i != j)
         for i in G]
    sub = sum(theta(i,j)*E[i]*E[j] for i, j in combinations(G, 2))
    assert r*total == diag+off+sum(h*e for h, e in zip(H, E, strict=True))-sub
    if all(8*a+e <= total for a, e in zip(A, E, strict=True)) and 2*r > 7*sum(E):
        assert max(H) <= 2*total
        collision_loss = sum(F[i]**2 - A[i]**2 for i in G)
        assert 2*sum(h*e for h, e in zip(H, E, strict=True)) <= 7*(sum(E)*total-collision_loss)
        assert 4*sum(x*x for x in F) < total**2
        return 1
    return 0


def check_algebra():
    rng = Random(20261226)
    positive = 0
    for _ in range(2000):
        a = [rng.randrange(21) for i in G]
        e = [rng.randrange(5) for i in G]
        positive += clipping(a, e)
    for cells in combinations(G, 9):
        a = [int(i in cells)*16 for i in G]
        e = [0]*16
        e[rng.randrange(16)] = rng.randrange(1, 10)
        positive += clipping(a, e)
    assert positive > 0
    return positive


def check_profiles():
    g = [2*u-5 for u in U]
    other = [11 if i == 0 else -5 if i in {1, 2, 4} else 3 if i in {3, 5, 6, 7} else -1 for i in G]
    assert sorted(g) == sorted(other)
    p = [13+h for h in g]
    q = [13+h for h in other]
    assert sum(p) == sum(q) == 208 and min(p+q) > 0
    for a in range(1, 16):
        assert sum(p[i]*chi(a,i) for i in G) == (-16 if a in (1,2) else 16)
    coeff = [sum(q[i]*chi(a,i) for i in G) for a in range(1, 16)]
    assert coeff == [16*v for v in (0, 0, 1, 0, 1, 1, 2, 1, 0, 0, 1, 0, 1, 1, 2)]
    assert sum(abs(v) for v in coeff) == 11*16
    for i in G:
        assert 16*q[i] == 208-sum(coeff)+2*sum(
            coeff[a-1] for a in range(1, 16) if chi(a,i) == 1)
    excess = Q(sum(a*b for a, b in zip(U,p,strict=True)), 208)-3
    assert excess == Q(1,13)
    assert excess-Q(23,2*156) == Q(1,312)
    repaired = p.copy()
    repaired[0] -= 2
    repaired[4] += 2
    assert sum(abs(sum(repaired[i]*chi(a,i) for i in G)) for a in range(1,16)) == 208
    hypers = [tuple(i for i in G if chi(a,i) == t) for a,t in product(range(1,16), (-1,1))]
    assert max(sum(U[i] for i in h) for h in hypers) == 24
    for law in (p, q):
        for d in range(1,16):
            assert sum(abs(sum(law[i]*chi(a,i) for i in G)) for a in range(1,16)
                       if chi(a,d) == 1) <= 208
        for a,t in product(range(1,16), (-1,1)):
            h = [i for i in G if chi(a,i) == t]
            assert sum(abs(sum(law[i]*chi(b,i) for i in h)) for b in range(1,16)
                       if b < b ^ a) <= sum(law[i] for i in h)
    masks = [sum(1 << i for i in h) for h in hypers]
    for c in range(1 << 16):
        best = 26*max((c & h).bit_count() for h in masks)
        assert max(sum(law[i] for i in G if c >> i & 1) for law in (p, q)) <= best
    return 2*2**16, 2*15, 2*30


if __name__ == "__main__":
    print("direction types and quotient planes:", in_quotient())
    print("positive cases of the scalar payment:", check_algebra())
    print("events, projections, restrictions:", check_profiles())
