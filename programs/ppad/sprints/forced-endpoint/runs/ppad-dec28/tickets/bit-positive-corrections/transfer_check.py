"""Rational controls for the interpolation and tilted mass transfer."""

from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod
from sample_check import coeffs


def interpolation():
    tests = 0
    for t in range(1, 33):
        weights = []
        for i in range(t+1):
            value = prod(Q(t+j, j-i) for j in range(t+1) if i != j)
            assert abs(value)*factorial(i)*factorial(t-i) <= (2*t)**t
            weights.append(value)
        assert sum(map(abs, weights))*factorial(t) <= (4*t)**t
        for power in range(t+1):
            assert sum(w*(t+i)**power for i, w in enumerate(weights)) == int(power == 0)
            tests += 1
    return tests


def rounding():
    tests = 0
    for q in range(1, 26):
        for r in range(q, 27):
            for a in range(r+1):
                c = r-a
                i = 2*(a*q//(2*r))
                j = 2*(c*q//(2*r))
                assert 0 <= i+j <= q
                assert 0 <= a*q-r*i < 2*r and 0 <= c*q-r*j < 2*r
                for f, g in [(-3, 2), (4, -1), (-1, -1)]:
                    b = f**i*g**j
                    assert 1 <= b**r <= abs(f)**(a*q)*abs(g)**(c*q) <= b**r*4**(4*r)
                tests += 1
    return tests


def truncation():
    tests = 0
    for side in range(1, 7):
        n = side*side
        for positive in range(n+1):
            x = [1]*positive+[-1]*(n-positive)
            z = Q(2, 5)
            t = z/side
            full = prod(1+t*y for y in x)
            coef = coeffs(x)
            # Use the paired polynomial as a coefficient majorant.
            b = min(positive, n-positive)
            upper = (1+(2*t)**2)**b * (1+2*t)**(n-2*b)
            part = 0
            for d, value in enumerate(coef):
                part += value*t**d
                assert abs(part-full)*2**d <= upper
                tests += 1
            assert part == full
    return tests


def weighted():
    cases = 0
    for weights in product(range(4), repeat=3):
        total = sum(weights)
        if not total:
            continue
        for v in product(range(1, 5), repeat=3):
            for q, r in [(1, 2), (2, 5), (3, 7), (4, 4)]:
                low = sum(w*t**q for w, t in zip(weights, v))
                high = sum(w*t**r for w, t in zip(weights, v))
                assert low**r <= high**q * total**(r-q)
                assert sum(w*t for w, t in zip(weights, v))**4 <= (
                    total**3 * sum(w*t**4 for w, t in zip(weights, v)))
                cases += 1
    return cases


if __name__ == "__main__":
    print("interpolation powers", interpolation(), "even roundings", rounding())
    print("tilt truncations", truncation(), "weighted transfers", weighted())
