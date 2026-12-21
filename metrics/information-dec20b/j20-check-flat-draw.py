"""Exact small batch replacement and size-bias tests under three pilots."""
from fractions import Fraction as F
from itertools import product
from math import prod


def tv(p, q):
    return sum(abs(a-b) for a, b in zip(p, q))/2


def exercise(A, k, m):
    p = [F(1, 8), F(2, 8), F(2, 8), F(3, 8)]
    D = len(p)
    c = F(1, 8)
    w = [(a + c*D*q)**k for a, q in zip(A, p)]
    z = sum(w)/D
    target = [x/(D*z) for x in w]
    law = [F(0)]*D
    biased = [F(0)]*D
    cond = var = tilt = replacement = F(0)
    for record in product(range(D), repeat=k*m):
        weight = prod(p[y] for y in record)
        parts = [[a + c*D*record[h*m:(h+1)*m].count(i)/m
                  for i, a in enumerate(A)] for h in range(k)]
        v = [prod(column) for column in zip(*parts)]
        total = sum(v)/D
        selected = [x/(D*total) for x in v]
        for i, prob in enumerate(selected):
            law[i] += weight * prob
            biased[i] += weight * total/z * prob
        var += weight * (total-z)**2
        tilt += weight * abs(total/z-1)/2
        cond += weight * tv(selected, target)
        # All coordinate choices have the same expected replacement cost.
        t = [prod(col) for col in zip(*parts[1:])]
        replacement += k*m*weight*sum(q*(c*(t[record[0]]-t[i])/m)**2
                                      for i, q in enumerate(p))
    assert biased == target and sum(law) == 1
    assert 0 < var <= replacement/2
    assert 0 < tv(law, target) <= tilt and tilt**2 <= var/(4*z*z)
    assert cond > tv(law, target)
    return D**(k*m), float(tv(law, target)), float(cond)


if __name__ == "__main__":
    for pilot in [[8]*4, [4, 5, 7, 9], [9, 6, 7, 4]]:
        for shape in [(2, 2), (3, 1), (3, 2)]:
            print(*exercise([F(x, 8) for x in pilot], *shape))
