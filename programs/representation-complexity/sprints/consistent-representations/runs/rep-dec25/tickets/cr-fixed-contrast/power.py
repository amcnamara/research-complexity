"""Exact control for fractional powers on a star of four internal vertices."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod

K = 3
T = Q(1, 2**24)
ZERO = (0, 0, 0, 0)
ONE = {ZERO: Q(1)}


def degrees(d):
    # The center is vertex 0.
    return [sum(d)] if d[0] else [a for a in d if a]


def convolution(p, q, truncate=False):
    result = defaultdict(Q)
    for a, u in p.items():
        for b, v in q.items():
            d = tuple(x+y for x, y in zip(a, b))
            if truncate and any(i >= K for i in degrees(d)):
                continue
            result[d] += u*v
    return {d: a for d, a in result.items() if a}


def power(z, exponent):
    w = dict(z)
    assert w.pop(ZERO) == 1
    a, p, c = dict(ONE), ONE, Q(1)
    for i in range(1, 4*(K-1)+1):
        p = convolution(p, w, True)
        if not p:
            break
        c *= (exponent-i+1)/i
        for d, q in p.items():
            a[d] = a.get(d, Q(0)) + c*q
    assert all(abs(u) <= 32**sum(d) for d, u in a.items())
    # A componentwise cutoff retains disconnected words of degree 6.
    assert a[(0, 2, 2, 2)]
    return a


def source(x):
    # Deterministic leaves. Hidden edges incident to the center are fair.
    z = defaultdict(Q)
    for i, j, k in product(range(2), repeat=3):
        h = (Q(1+(i ^ j ^ k), 2), Q(1+(i ^ x[0]), 2),
             Q(1+j*x[1]+x[2], 3), Q(1+(k ^ x[3])+x[4], 3))
        for d in product(range(2), repeat=4):
            z[d] += prod(a for a, b in zip(h, d) if b)*Q(1, 8)
    return z


def evaluate(p):
    return sum(v*T**sum(d) for d, v in p.items())


def main():
    counts = [0, 0, 0]
    errors = []
    for x in product(range(2), repeat=5):
        z = source(x)
        a, b = [power(z, t) for t in (Q(1, 2), Q(-1, 2))]
        l = convolution(a, b)
        h = convolution(z, convolution(b, b))
        for i, f in enumerate([l, h]):
            assert f[ZERO] == 1
            for d, v in f.items():
                if d != ZERO:
                    assert min(degrees(d)) >= K
                    counts[i] += 1
                    assert 2**K*abs(v)*T**sum(d) <= Q(1, 2**(12*sum(d)))
        ref, approx, inv = map(evaluate, (z, a, b))
        assert evaluate(l) == approx*inv
        assert evaluate(h) == ref*inv**2
        assert approx > 0 and inv > 0
        err = abs(approx**2/ref-1)
        assert 0 < err <= Q(5, 2**K)
        errors.append(err)
        counts[2] += 1
    print("nonconstant surviving terms", counts[:2], "words", counts[2])
    print("largest relative error (rounded)", float(max(errors)))


if __name__ == "__main__":
    main()
