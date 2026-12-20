"""Exact finite checks for fixed orientations and a reversed marginal.

The log weights in this test are integers in base two. No sampling.
"""
from fractions import Fraction as F
from itertools import product
from math import prod


X = range(8)


def parity(i):
    return (-1)**i.bit_count()


def spin(i):
    return (-1)**(i & 1)


def odds(dist):
    return prod(dist[i]**parity(i) for i in X)


def shift(dist, h):
    out = [dist[i]+h*parity(i) for i in X]
    assert min(out) > 0 and sum(out) == 1
    return out


def expectation(score, p, q):
    return sum(score[x,y]*p[x]*q[y] for x,y in product(X, repeat=2))


def check(j):
    score = {(x,y): parity(x)+parity(y)
             +j*(spin(x)-spin(x >> 1)*((-1)**(x >> 2)))*spin(y)
             for x,y in product(X, repeat=2)}
    mass = {xy: F(2)**e for xy,e in score.items()}
    z = sum(mass.values())
    rows = [[mass[x,y] for y in X] for x in X]
    cols = [[mass[x,y] for x in X] for y in X]
    assert all(odds(row) == 256 for row in rows+cols)
    s = min(min(row)/sum(row) for row in rows+cols)
    p = [sum(row)/z for row in rows]
    q = [sum(col)/z for col in cols]
    assert min(p+q) >= s
    assert (odds(p) < 1) == (j >= 2)
    assert odds(q) == 256
    h = s/64
    for a,b in product((0,1), repeat=2):
        gain = expectation(score,shift(p,a*h),shift(q,b*h)) - expectation(score,p,q)
        assert gain == 8*h*(a+b)
    # Reveal the second block, restoring the conditional contrast.
    assert all(odds([v/sum(col) for v in col]) == 256 for col in cols)


if __name__ == "__main__":
    for strength in range(9):
        check(strength)
    print("144 oriented conditionals, 7 reversed marginals, 36 product shifts passed")
