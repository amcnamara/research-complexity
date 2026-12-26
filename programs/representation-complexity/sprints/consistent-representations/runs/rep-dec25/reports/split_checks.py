"""Exact small controls for the adaptive split test. Standard library only."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import factorial, prod


def path():
    checked = 0
    for length in (2, 3, 4):
        t = F(1, 3)
        for x in product(range(2), repeat=length):
            c = [F(j + 1, length) for j in range(length)]
            y = [F(j + 2, 7) for j in range(length)]
            exact = prod(1 + t * bit * z for bit, z in zip(x, y))
            exact += prod(t * bit * z * a for bit, z, a in zip(x, y, c))
            total = 0
            for spins in product((-1, 1), repeat=length - 1):
                s = (1,) + spins + (1,)
                total += prod(1 + t*x[j]*y[j]*(1+c[j]*s[j]*s[j+1])
                              for j in range(length))
            assert total / F(2**(length - 1)) == exact
            checked += 1
    return checked


def binomial(p, j):
    return prod(p-i for i in range(j)) / F(factorial(j))


@cache
def background(p, length):
    """Coefficients at all sites on, power of tau times delta."""
    coeff = [F(0)] * (length**2 + 1)
    for degrees in product(range(length+1), repeat=length):
        run = 0
        for d in degrees:
            run = run+d if d else 0
            if run > length:
                break
        else:
            coeff[sum(degrees)] += prod(binomial(p, d) for d in degrees)
    return coeff


def value(poly, x):
    return sum(c*x**i for i, c in enumerate(poly))


def at_zero(nodes):
    return [prod(y/(y-x) for y in nodes if y != x) for x in nodes]


def separate(p):
    h, length = 3, 3
    delta = F(1, 2**32)
    d = h * length**2
    nodes = [F(d+i, 4*d) for i in range(d+1)]
    weights = at_zero(nodes)
    step = (delta/4)**length / h
    table = [[value(background(a, length), t*delta) for a in p] for t in nodes]
    readings = []
    for j in range(h+1):
        w = step*j
        assert all(0 <= w/(t*delta)**length <= 1 for t in nodes)
        out = sum(lam*prod(b + a*w for a, b in zip(p, row))
                  for lam, row in zip(weights, table))
        assert out == prod(1+a*w for a in p)
        readings.append(out)
    y0, y1, y2, y3 = readings
    e3 = (y3-3*y2+3*y1-y0)/(6*step**3)
    e2 = (y2-2*y1+y0)/(2*step**2) - 3*step*e3
    e1 = (y1-y0)/step - step*e2 - step**2*e3
    assert (y0, e1, e2, e3) == (1, sum(p), sum(a*b for a, b in combinations(p, 2)), prod(p))
    # The three bracket factors have ordinary degrees 1, 3, 1.
    z = 1-2*e1
    sep = (z + 4*e2 - 8*e3)*(z**3 + 2*e1*z**2 + 4*e2*z + 8*e3)*z
    reference = prod(1-2*sum(s) for k in range(1, 4) for s in combinations(p, k))
    assert sep == reference
    return sep


def degree_controls():
    # a=(1,X^q,0), b'=(1,0,X^r). The dot product is identically one.
    # Z=2+X. Take the plus summand with i=2, j=0, J=3.
    tests = 0
    for q, r in product(range(7), repeat=2):
        d = max(1, 2*q) + r
        vals = [1+3*(2+x+x**(2*q))*x**r for x in range(d+2)]
        for _ in range(d):
            vals = [v-u for u, v in zip(vals, vals[1:])]
        assert vals == [3*factorial(d)]*2
        tests += 1
    return tests


if __name__ == "__main__":
    assert separate((F(0),)*3) == 1
    for row in ((2, -2, 0), (1, 1, -2), (3, -1, 1), (1, -1, 2)):
        assert separate(tuple(F(i, 4) for i in row)) == 0
    assert separate((F(1, 8),)*3) != 0
    print(path(), "word averages, 6 interpolation cases,", degree_controls(), "degree checks")
