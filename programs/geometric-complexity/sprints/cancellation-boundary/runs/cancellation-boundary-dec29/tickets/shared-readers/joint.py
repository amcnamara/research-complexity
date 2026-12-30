"""Exact tests of projected kernels and coupled signed prefix restrictions."""
from itertools import combinations, product
from fractions import Fraction
from random import Random


def rank(a):
    basis = {}
    for row in a:
        v = list(map(Fraction, row))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                basis[i] = [x / v[i] for x in v]
                break
            v = [x - v[i]*y for x, y in zip(v, basis[i])]
    return len(basis)


def rank_checks():
    rng = Random(947)
    cases = 0
    for k, d in product(range(2, 6), range(1, 6)):
        for h in range(1, k*d + 2):
            a = [[rng.randrange(-2, 3) for _ in range(k*d)] for _ in range(h)]
            # Codimension of the possible shifts in block i equals
            # rank of that block's columns modulo all other columns.
            r = rank(a)
            charges = [r - rank([row[:i*d]+row[(i+1)*d:] for row in a])
                       for i in range(k)]
            assert all(0 <= x <= d for x in charges) and sum(charges) <= r
            cases += 1
    return cases


def mon(x):
    return tuple(x) + tuple(a*b for a, b in combinations(x, 2))


def dot(x, y):
    assert len(x) == len(y)
    return sum(a*b for a, b in zip(x, y))


def coupled():
    # n=10, B0=3, two blocks. One three-slot maximum with a repeated winner.
    n, ell, K = 10, 7, 13
    assert 2**(ell-1) < 4*n*3+1 <= 2**ell
    r = n - ell
    d = len(mon(range(r)))
    mask = [i for i, v in enumerate(mon([1]*r + [0]*ell)) if v]
    assert len(mask) == d
    M = 8*2*(n+1)**2*6

    def offset(a):
        v = a + tuple(-2**j for j in range(ell))
        return tuple(-M*c*c for c in v) + tuple(-2*M*x*y for x, y in combinations(v, 2))

    def obs(u, v):
        return tuple(Fraction(x, 3) - Fraction(y, 2) for x, y in zip(u, v))

    def slots(u, v):
        s = sum(obs(u, v)) - 22
        return s, -s, s

    u, v = map(offset, [(5, 8, K-1), (2, 1, 5)])
    a, b, c = slots(u, v)
    assert a == c and abs(a-b) > M/8
    A = [[(i == j)*2 for j in range(d)] + [-(i == j)*3 for j in range(d)]
         for i in range(d)]
    assert rank(A) == rank([row[:d] for row in A]) == rank([row[d:] for row in A]) == d
    lifted = 0
    records = [mon(x) for x in product(range(2), repeat=n)]
    for start in (u, v):
        maxima = [p for p in records if dot(start, p) == 0]
        assert len(maxima) == 2**r
        assert all(dot(start, p) == 0 or dot(start, p) <= -M for p in records)
        assert {tuple(p[i] for i in mask) for p in maxima} == {
            mon(x) for x in product(range(2), repeat=r)}
    for x in product(range(-2, 3), repeat=d):
        out = []
        for base, scale in [(u, 3), (v, 2)]:
            z = list(base)
            for i, value in zip(mask, x):
                z[i] += scale*value
            out.append(z)
        assert obs(*out) == obs(u, v)
        assert slots(*out) == (a, b, c)
        lifted += 1
    return lifted


if __name__ == "__main__":
    print("rank cases", rank_checks(), "coupled probes", coupled())
