"""Exact charges and moment restrictions on given known-zero mixtures."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def sizes(r):
    k = 3*r
    H = 2*comb(k, 2)*(12*r+2)**2
    C = 16*H+2
    assert 256*k*comb(r, 2) < C
    assert 512*r*(r-1)*k*k <= C
    assert H+256*r*(r-1)*k*k < C
    return C


def moment(masks, weights, k):
    p = {i: sum(x for a, x in zip(masks, weights) if i in a) for i in range(k)}
    Y = {(i, l): sum(x for a, x in zip(masks, weights) if i in a and l in a)
         for i in range(k) for l in range(k)}
    return p, Y


def nested(r):
    k = 3*r
    C = sizes(r)
    masks = [set(range(j, r)) | set(range(r, r+j)) for j in range(r)]
    assert all(len(a) == r for a in masks)
    for j in range(1, r-1):
        assert masks[j] <= masks[j-1] | masks[j+1]
    vals = [10**(19*j) for j in range(r)]
    weights = [Q(v, sum(vals)) for v in vals]
    p, Y = moment(masks, weights, k)
    for j, (A, mu) in enumerate(zip(masks, weights)):
        assert p[j]-(p[j-1] if j else 0) == mu
        for i in range(k):
            y = Y[j, i]-(Y[j-1, i] if j else 0)
            assert y == mu*int(i in A)
    trials = 0
    for scale in (1, 10**17, 10**57, 10**123, 10**324):
        active = [(a, scale*w) for a, w in zip(masks, weights) if scale*w*C > 256]
        pay = sum(v for a, v in active)
        for i in range(k):
            covered = sum(v for a, v in active if i in a)
            assert 0 <= scale*p[i]-covered <= Q(256*k, C)
        for i, j in combinations(range(k), 2):
            assert sum(v for a, v in active if {i, j} <= a) <= scale*Y[i, j]
        if r <= 4:
            for m in range(k+1):
                for V in combinations(range(k), m):
                    lower = sum(v*(1-len(a.intersection(V))+comb(len(a.intersection(V)), 2))
                                for a, v in active)
                    actual = scale*(1-sum(p[i] for i in V)+sum(Y[i, j] for i, j in combinations(V, 2)))
                    assert pay <= scale and actual >= lower-Q(256*k*k, C) and lower >= 0
                    trials += 1
    return trials


def layer(r, t):
    k = 3*r
    u = Q(t, 2*r+t)
    eps = u*u/1000
    assert u >= Q(1, k)
    assert u*(1-Q(1, t))-4*eps >= Q(9, 10)*u
    assert u*(1+Q(1, t))+4*eps <= Q(11, 10)*u
    assert (1-Q(1, t))*(1-Q(2, t))*u*u-eps >= Q(85, 100)*u*u
    assert (Q(11, 10)+Q(425, 1000)*u)**2 < Q(17, 10)
    assert 4*eps <= Q(85, 100)*u*u
    assert Q(9, 10)*u/2 > Q(1, 8*k)
    assert Q(11, 10)*u < Q(3, 4)
    assert 1-4*eps-Q(3, 4) >= Q(1, 8)


def restricted():
    # One component on a uniform 64-set in a large outside layer.
    # Some labels can be unresolved. Delete any such labels from the
    # moments and test all counts of the remaining core and outside.
    r, t = 384, 64
    k = 3*r
    N = 2*r+t
    u = Q(t, N)
    beta = Q(t*(t-1), N*(N-1))
    # Express scaled component mass in units of 1/C.
    m = Q(300)
    assert m > 256 and m*(u-Q(1, 8*k)) <= 32 and m*u <= 64
    cases = 0
    for n in range(N+1):
        base = 1-u*n+beta*comb(n, 2)
        assert base > 0
        # c selects the number of core labels. The expression is the
        # moment reading after retaining n outside labels of the word.
        for c in (0, 1, 2, 3, r-t):
            assert base-c+comb(c, 2)+c*u*n >= 0
            cases += 1
    return cases


if __name__ == "__main__":
    for r in range(3, 2049):
        sizes(r)
    print("nested word readings", sum(nested(r) for r in (3, 4, 7, 11, 24)))
    for r in range(64, 4097):
        for t in (64, (r+64)//2, r):
            layer(r, t)
    print("12099 layers, restricted counts", restricted())
