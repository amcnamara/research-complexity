"""Rational checks of the retained subdistribution, including decoder failures."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def agreement(m, k):
    return F(m, m - 1 + F(4, 3)**k)


def density_check(n, m, N, h):
    # x is all zero, z is all one. Work in units 2^(-n) for a single table.
    pmf = Counter()
    for u in product((1, 2, 3), repeat=n):
        matches = tuple(letter == 1 for letter in u)
        mass = F(0)
        for mask in product((False, True), repeat=n):
            if mask != matches or sum(mask) > h:
                continue
            k = sum(mask)
            prob = F(2,3)**k * F(1,3)**(n-k) * F(1,2)**(n-k)
            assert prob*3**n == F(4**k, 2**n)
            mass = agreement(m, k)
            pmf[4**k] += mass / 3**n
        pmf[0] += (1-mass) / 3**n
    assert sum(pmf.values()) == 1
    # Exact N-fold convolution, keeping the zero-density outcomes.
    dist = {0: F(1)}
    for _ in range(N):
        nxt = Counter()
        for x, p in dist.items():
            for y, q in pmf.items():
                nxt[x+y] += p*q
        dist = nxt
    weights = [F(comb(n, k)*2**k, 3**n) for k in range(n+1)]
    mean = sum(weights[k]*agreement(m,k) for k in range(h+1))
    v = sum(weights[k]*agreement(m,k)*F(4**k, 2**n) for k in range(h+1))
    scale = N * 2**n
    assert sum(p * F(x, scale) for x, p in dist.items()) == mean
    var = (v - mean**2) / N
    assert sum(p * (F(x, scale)-mean)**2 for x, p in dist.items()) == var
    loss = 1 - sum(p * min(1, F(x, scale)) for x, p in dist.items())
    assert (2*loss-(1-mean))**2 <= var+(1-mean)**2
    assert loss <= 1 - mean + var/(4*(1-mean))
    e = sum(weights[h+1:])
    if e and F(4,3)**h <= m and 4**h <= scale:
        assert loss <= e + (4+1/(3*e))*max(weights)


if __name__ == "__main__":
    cases = 0
    for n, m, N in product(range(1, 7), (1, 2, 5, 16), (1, 2, 4)):
        for h in range(n+1):
            density_check(n, m, N, h)
            cases += 1
    print(cases, "density, variance and retained overlap checks")
