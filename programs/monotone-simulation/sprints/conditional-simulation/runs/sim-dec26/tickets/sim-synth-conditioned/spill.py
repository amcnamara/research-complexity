"""Finite checks on the two lifts and unchanged matching-pool sampling."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt


def layouts():
    n = 0
    for v in range(128, 5000, 7):
        r = comb(v, 2)
        K = (v+1)//2
        a = r//2
        for t in {1, v//128, max(1, v//128-1)}:
            # Sparse host with t selections. Actual m is between t and 3t.
            for m in (t, 2*t, 3*t):
                p = K-t+m
                lo = comb(p, 2)
                cap = comb(K-t, 2) + (v-p)*(K-t-2)
                assert lo <= a-t <= a+r//12 <= cap
                assert 0 <= m-t <= r//12
                n += 1
        # Clique test on y^4 vertices with y-clique required.
        y = isqrt(isqrt(v//128))
        p = K-y+y**4
        cap = comb(K-y, 2)+(v-p)*(K-y-2)
        assert comb(p, 2) <= a-comb(y, 2) <= a+r//12 <= cap
        assert comb(y**4, 2)-comb(y, 2) <= r//12
        n += 1
    print("fill margins", n)


def tilt():
    # Before the old word there are n and n+7 endpoints of the two degrees.
    # At each weight t, reverse a high site in t separate blocks.
    n = 840
    q = 0
    for r in range(1, 7):
        for t in range(r+1):
            n0, n1 = n-2*t, n+7+2*t
            for counts in product(((5, 4, 2), (4, 5, 3), (4, 6, 4)), repeat=t):
                mass = F(factorial(n)*factorial(n+7), factorial(n0)*factorial(n1))
                for c1, c0, h in counts:
                    low = 5-h
                    # Ratio of probabilities for the final ordered assignments.
                    a = (factorial(c1-1)//factorial(c1-h)
                         * (factorial(c0+1)//factorial(c0-low)))
                    b = (factorial(c1)//factorial(c1-h)
                         * (factorial(c0)//factorial(c0-low)))
                    assert F(b, a) == F(c1, c0+1)
                    mass *= F(6, 8)*F(b, a)*F(h, low+1)
                m = F(1)
                for i, (c1, c0, h) in enumerate(counts):
                    m *= F((n0+2*i+1)*(n0+2*i+2), (n1-2*i)*(n1-2*i-1))
                    m *= F(6*c1*h, 8*(c0+1)*(6-h))
                assert m == mass
                q += 1
    print("shifted likelihoods", q)


def persistence():
    n = 0
    for size in range(1, 9):
        for row in product(range(5), repeat=size):
            # Values encode low negative, masked zero, raised masked zero,
            # positive unused, positive on the proof.
            required = {i for i,w in enumerate(row) if w == 4}
            negative = {i for i,w in enumerate(row) if w == 0}
            raised = {i for i,w in enumerate(row) if w >= 3}
            for i, w in enumerate(row):
                if w == 2:
                    raised.add(i)
                assert required <= raised and negative.isdisjoint(raised)
            n += 1
    print("persistent rows", n)


if __name__ == "__main__":
    layouts()
    tilt()
    persistence()
