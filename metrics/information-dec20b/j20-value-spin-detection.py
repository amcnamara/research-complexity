"""Null combinatorics, Gaussian shift quadrature, and the rare replica trap."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, exp, log, cosh, tanh, sqrt, pi, prod, fsum
from statistics import NormalDist


def kernel(n):
    sites = range(n)
    triples = list(combinations(sites, 3))
    v = []
    for x in product((1, -1), repeat=n):
        r = sum(x)
        c = sum(prod(x[i] for i in e) for e in triples)
        assert 6*c == r**3-(3*n-2)*r
        v.append(c)
    assert sum(v) == sum(z**3 for z in v) == 0
    assert sum(z*z for z in v) == len(v)*len(triples)
    # Walsh products in vector indexing multiply by XOR.
    for i, a in enumerate(v):
        assert sum(b*v[j ^ i] for j, b in enumerate(v)) == len(v)*a
    return v


def variance(n):
    v = kernel(n)
    for i, j in product(range(2**n), repeat=2):
        # First of three words set to all + by translation.
        s = v[i]+v[j]+v[i ^ j]
        values = [v[h]+v[i ^ h]+v[j ^ h] for h in range(2**n)]
        assert sum(values) == 0
        assert sum(y*y for y in values) == len(v)*(3*comb(n, 3)+2*s)
    return 4**n


def shift():
    # n=3, the Gaussian disorder is a single real. This is a floating
    # cross-check of (4), not a quadrature certificate.
    step = 1/200
    grid = [(j*step, step*exp(-(j*step)**2/2)/sqrt(2*pi))
            for j in range(-2200, 2201)]
    err = 0.
    tests = 0
    for beta in (1/16, 1/2):
        a = beta/3
        for t in range(1, 10):
            masses = []
            for h in range(t+1):
                r = 2*h-t
                direct = fsum(p*(1+tanh(a*g))**h*(1-tanh(a*g))**(t-h)
                              for g, p in grid)
                score = a*a*(r*r-t)/2
                via_shift = exp(score)*fsum(
                    p*(exp(-a*a/2)*cosh(a*g + a*a*r))**(-t) for g, p in grid)
                err = max(err, abs(direct-via_shift))
                masses.append(comb(t, h)*direct/2**t)
                tests += 1
            err = max(err, abs(fsum(masses)-1))
    assert err < 1e-12
    return tests, err


def rare():
    # Exact lower bound on log E exp(S) from all equal words using log 2 < 1.
    checks = 0
    for j in range(16, 32):
        n, t = 4**j, 2**j
        v = F(comb(n, 3), 256*n*n)
        assert v*comb(t, 2)-n*(t-1) > F(n*n, 5000)
        checks += 1
    return checks


if __name__ == "__main__":
    print("kernel records", sum(len(kernel(n)) for n in range(3, 11)))
    print("prefix variance records", sum(variance(n) for n in range(3, 7)))
    print("shift comparisons, max discrepancy", shift())
    print("identical-word lower bounds", rare())
    print("coefficient of sqrt(n)/beta^2", 2*sqrt(12)*NormalDist().inv_cdf(2/3))
