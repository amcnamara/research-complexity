"""Numerical two-level shared-rounding test, without drawing random counts."""

from itertools import product
from math import ceil, cos, exp, floor, fsum, log, pi, sqrt
from functools import lru_cache


def phi(x, L):
    return 2*cos(pi*x/L)**2/L if abs(x) < L/2 else 0.0


@lru_cache(None)
def pairs(p, q, L):
    # Per potential common integer return expected multiplicity and both
    # masses per child. Tests use m=1. Every shared label has the same count.
    if min(p, q) == 0:
        return []
    rows = []
    for k in range(ceil(max(log(p), log(q))-L/2), floor(min(log(p), log(q))+L/2)+1):
        x, y = phi(k-log(p), L), phi(k-log(q), L)
        if min(x, y) > 0:
            rows.append((exp(k), p*x/exp(k), q*y/exp(k)))
    return rows


@lru_cache(None)
def affinity(p, q, L):
    return fsum(m*sqrt(x*y) for m, x, y in pairs(p, q, L))


def whole(p, q, L):
    estimated = []
    actual = []
    for i, j in product(range(2), repeat=2):
        x, y = p[0][i], q[0][i]
        u, v = p[1+i][j], q[1+i][j]
        actual.append(sqrt(x*y)*sqrt(u*v))
        for m, a, b in pairs(x, y, L):
            for n, c, d in pairs(u, v, L):
                estimated.append(m*n*affinity(a*c, b*d, L))
    return 2-2*fsum(actual), 2-2*fsum(estimated)


if __name__ == "__main__":
    binary = [(p, 1-p) for p in (0, 2.0**-230, .125, .5, .875, 1)]
    laws = list(product(binary, repeat=3))
    count = 0
    for L in (4, 5, 9):
        worst = 0
        for p, q in product(laws, repeat=2):
            before, after = whole(p, q, L)
            assert after <= before*(1+4*pi*pi/L**2)**2 + 1e-12
            assert after >= before-1e-12
            if before > 1e-8:
                worst = max(worst, after/before)
            count += 1
        print("L, maximum ratio", L, worst)
    print("two-level checks", count)
