"""Adverse finite tests for clipped private trees, using exact masses."""
from fractions import Fraction as F
from itertools import product
from math import comb


def identity(d):
    rows = [(F(i, d), F(j, d), F(d-i-j, d))
            for i in range(d+1) for j in range(d-i+1)]
    values = [tuple(map(max, u, v)) for u in rows for v in rows]
    assert max(map(min, values)) == F(1, 2)
    assert max(map(sum, values)) == 2
    # Uniformly omit one symbol in the convexified game.
    assert all(sum(F(i != j, 3) for j in range(3)) == F(2, 3) for i in range(3))
    return len(values)


def order(q):
    vals = sorted({q, 1-q}|{F(k, 8) for k in range(9)})
    def risks(a, b):
        return ((1-q)*abs(a-q)+q*abs(b-q),
                q*abs(a-(1-q))+(1-q)*abs(b-(1-q)))
    assert min(max(risks(a, b)) for a, b in product(vals, repeat=2)) == q*(1-2*q)
    # Actual report Y is exact at (0, 1).
    assert max(risks(0, 1)) == 2*q*(1-q)
    return len(vals)**2


def sampled():
    num = 0
    for c, g in product(range(3), (1, 2)):
        m = 2**(c+2*g)
        for u, prob in product([F(0), F(1, 2**128), F(1, 4), F(7, 8), F(1)],
                               [F(0), F(1, 9), F(1, 2), F(7, 8), F(1)]):
            # One private strategy gives all mass to this cell, the other none.
            target = min(u, prob*min(1, 2**c*u))
            mean = sum(comb(m, j)*prob**j*(1-prob)**(m-j)*min(u, F(j, m))
                       for j in range(m+1))
            assert target-mean <= u/2**g
            num += 1
    return num


if __name__ == "__main__":
    print("decoder pairs, premature clipping cases, sampled cells",
          identity(12), sum(order(q) for q in (F(1, 4), F(1, 3), F(1, 2**80))), sampled())
