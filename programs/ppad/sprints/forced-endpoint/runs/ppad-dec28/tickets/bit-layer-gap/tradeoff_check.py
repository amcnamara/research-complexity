"""Rational arithmetic checks for tradeoff.md."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def grid():
    w = Q(9591, 1000)
    assert w*w < 92
    assert (24-w)/(24+w) <= Q(429, 1000)
    assert (12168-23*w)/(12168+23*w) <= Q(965, 1000)
    assert Q(429*965, 10**6) <= Q(207, 500)
    r = Q(207, 500)
    assert 1-2*r-r*r == Q(151, 250000)
    for i in range(22001):
        x = 1+Q(i, 1000)
        y = x + 23/x
        left, right, outer_left, outer_right = (abs((a-x)/(a+x)) for a in
                                                 (1, 23, Q(1, 23), 529))
        assert left*right == (24-y)/(24+y)
        assert outer_left*outer_right == (12168-23*y)/(12168+23*y)
        assert left*right*outer_left*outer_right <= r


def weights(z, scales):
    return {s: prod(1+s*z/a for a in scales) for s in (-1, 1)}


def signed_cases():
    processed = 0
    patterns = list(product((-1, 1), repeat=2))
    for t in range(7):
        first = [Q(23)**j for j in range(-1, 3)]
        second = first
        target = Q(151, 250000)
        if t:
            first = [Q(2)**j for j in range(5)] * t
            second = [Q(2)**j for j in range(0, 5, t)]
            target = Q(2, 3)
        scores = range(-23, 24, 2)
        a = {x: weights(x, first) for x in scores}
        b = {x: weights(x, second) for x in scores}
        for x, y in product(scores, repeat=2):
            terms = [a[x][s]*b[y][r] for s, r in patterns]
            selected = patterns.index((1 if x > 0 else -1, 1 if y > 0 else -1))
            for decoder in product((-1, 1), repeat=4):
                val = sum(u*v for u, v in zip(terms, decoder))
                assert decoder[selected]*val >= target
                processed += 1
    return processed


def norm_test():
    # Independent check of the 3^n payment by Boolean Moebius inversion.
    cases = 0
    for n in range(1, 5):
        for pattern in range(1 << (1 << n)):
            values = [(-1)**x.bit_count() * (1+((pattern >> x) & 1))
                      for x in range(1 << n)]
            coeffs = values.copy()
            for i in range(n):
                bit = 1 << i
                for x in range(1 << n):
                    if x & bit:
                        coeffs[x] -= coeffs[x ^ bit]
            assert sum(map(abs, coeffs)) == sum(
                2**(n-x.bit_count())*abs(v) for x, v in enumerate(values))
            assert sum(map(abs, coeffs)) >= 3**n
            cases += 1
    return cases


if __name__ == "__main__":
    grid()
    print("22001 rational grid points")
    print("decoded cases", signed_cases())
    print("parity tables", norm_test())
