"""Exact small checks for normalized shifts and real-weight perturbations."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def table_bounds():
    cases = 0
    grid = [Q(1), Q(5, 3), Q(2), Q(15, 4), Q(5), Q(7), Q(15), Q(16)]
    for x, y in product(grid, repeat=2):
        for sx, sy in product((-1, 1), repeat=2):
            def shift(v, a):
                return prod(1+a*v/(2**j) for j in range(5))
            terms = [shift(x*sx, a)*shift(y*sy, b)
                     for a, b in product((-1, 1), repeat=2)]
            hit = (sx+1)+(sy+1)//2
            lead = terms[hit]
            assert lead > 0
            for table in product((-1, 1), repeat=4):
                margin = table[hit]*sum(z*t for z, t in zip(terms, table))
                assert margin >= lead*Q(2, 9)
                cases += 1
    return cases


def perturbations():
    cases = 0
    signs = [-2, -1, 1, 3]
    for a, b in product(signs, repeat=2):
        for d in range(10, 31):
            e = Q(1, 2**d)
            for x, y in product([-e, 0, e], repeat=2):
                u, v = (a+x)/(1-e), (b+y)/(1-e)
                assert a*u > 0 and b*v > 0 and abs(u) >= 1 and abs(v) >= 1
                for ratio in (u/a, v/b, (u*v)/(a*b)):
                    assert 1 <= ratio <= ((1+e)/(1-e))**2
                assert Q(23, 64)*((1+e)/(1-e))**2 < Q(3, 8)
                cases += 1
    return cases


def parameter_slack():
    # N^a for d and N^b for log magnitude.
    cases = 0
    for i in range(101):
        for j in range(301):
            a, b = Q(i, 100), Q(j, 100)
            if 3*a+b >= 3 or a+b < 1:
                continue
            k = 1-a
            h = max(0, (b-k)/2, k-Q(1, 2))
            s = k-h
            assert 0 < s <= Q(1, 2)
            assert k+b-4*h <= 2*s
            cases += 1
    return cases


if __name__ == "__main__":
    print("fixed truth tables and shift margins", table_bounds())
    print("fractional perturbations", perturbations())
    print("power tradeoffs", parameter_slack())
