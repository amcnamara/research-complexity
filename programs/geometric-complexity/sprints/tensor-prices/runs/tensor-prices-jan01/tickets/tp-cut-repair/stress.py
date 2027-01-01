"""Exact scalar and mask checks for the guarded test and distinct bad boxes."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def sign(x):
    return (x > 0) - (x < 0)


def remap(s, T, large):
    # Odd, affine between the three positive knots. In the negative-h case
    # s is the centered tangential score, with node score s + 1/2.
    if s < 0:
        return -remap(-s, T, large)
    half = F(1, 2)
    if s <= half:
        return s
    if s <= T-half:
        return half + (s-half)*(large-1)/(T-1)
    return s+large-T


def guards():
    comparisons = 0
    for p in [F(1, 8), F(1), F(3)]:
        T, big = 4+5*p, F(4+5*100)
        vals = {F(i, 4) for i in range(-18, 19)}
        vals.update(a*T+F(b, 2) for a in (-1, 1) for b in range(-3, 4))
        for s, t in product(vals, repeat=2):
            u, v = remap(s, T, big), remap(t, T, big)
            def scores(x, y, z):
                node = x+F(1, 2)
                return tuple(map(sign, (node, -x-y, -z+node, -z-node)))
            assert scores(s, t, T) == scores(u, v, big)
            comparisons += 1
    conflicts = 0
    for pattern in product((-1, 1), repeat=10):
        if sum(pattern) >= 1:
            assert all(t-5 < 0 for t in pattern)
            assert any(t > 0 for t in pattern)
            conflicts += 1
    print("Guard sign comparisons", comparisons, "incompatible patterns", conflicts)


def boxes(r):
    k = 3*r
    d, N = comb(k, 2), comb(k, r)
    eta = F(1, 64*N*factorial(d))
    assert 4*eta*factorial(d) < F(1, 4*N)
    assert 4*r*r*eta < F(1, 2*N)
    a, b = F(3, 2*r), F(2*r-3, 4*r)
    assert a < b
    ii = (1-2*eta)/(r*(r-1))
    io = (3*r-5+4*eta)/(4*r*r)
    oo = ((r-2)**2-2*eta)/(2*r*(2*r-1))
    weights = (-eta, F(1, 2)+2*eta, F(1, 2)-eta)
    assert sum(weights) == 1 and min(ii, io, oo) > 0
    for f, denominator, expected in [
            (lambda h: comb(h, 2), comb(r, 2), ii),
            (lambda h: h*(r-h), r*2*r, io),
            (lambda h: comb(r-h, 2), comb(2*r, 2), oo)]:
        assert sum(w*f(j) for j, w in enumerate(weights))/denominator == expected
    assert ((r-1)*ii+2*r*io)/(r-1) == a
    assert (r*io+(2*r-1)*oo)/(r-1) == b
    # All mode 01 words by the two selected sizes. Other modes have only
    # positive singletons and pairs in their nonconstant profiles.
    neg = []
    for t, u in product(range(r+1), range(2*r+1)):
        value = 1-t*a-u*b+comb(t, 2)*ii+comb(u, 2)*oo+t*u*io
        if value <= 0:
            neg.append((t, u, value))
    assert neg == [(r, 0, -eta)]
    chord = 0
    for i in range(33):
        p = a+(b-a)*F(i, 32)
        gap = (b-p)/2-max(0, (b+a)/2-p)
        assert gap == min(p-a, b-p)/2
        assert (gap == 0) == (p == a or p == b)
        chord += 1
    for x, y in product((0, 1), repeat=2):
        assert max(0, x+y-1) == min(x, y) == x*y
        assert oo+(io-oo)*(x+y)+(ii-2*io+oo)*x*y == [oo, io, ii][x+y]
    print("r", r, "bad prices", N, "word classes", (r+1)*(2*r+1),
          "chord checks", chord)
    if r == 6:
        V = set(range(r))
        counters = [0, 0, 0]
        for mask in combinations(range(k), r):
            j = len(V.intersection(mask))
            if j <= 2:
                counters[j] += 1
        assert counters == [comb(r, j)*comb(2*r, r-j) for j in range(3)]
        print("Masks in the three hit classes", counters)


if __name__ == "__main__":
    guards()
    for r in (6, 7, 9, 12):
        boxes(r)
