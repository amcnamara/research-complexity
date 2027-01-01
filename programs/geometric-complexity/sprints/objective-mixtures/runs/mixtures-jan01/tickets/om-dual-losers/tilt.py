"""Weighted-layer identities, analytic large layers, and direct block controls."""
from itertools import combinations
from fractions import Fraction as Q
from math import comb


def marginal(N, t, i):
    b = Q(N+1, 2)
    return Q(t, N)*(1+Q(N-t, t*(N-1))*(i/b-1))


def pair(N, t, i, j):
    b = Q(N+1, 2)
    return Q(t*(t-1), N*(N-1))*(1+Q(N-t, t*(N-2))*((i+j)/b-2))


def small():
    count = 0
    for N in range(5, 12):
        X = range(1, N+1)
        for t in range(2, N):
            rows = [(set(A), sum(A)) for A in combinations(X, t)]
            Z = sum(w for A, w in rows)
            for i in X:
                assert Q(sum(w for A, w in rows if i in A), Z) == marginal(N, t, i)
                count += 1
            for i, j in combinations(X, 2):
                assert Q(sum(w for A, w in rows if {i, j} <= A), Z) == pair(N, t, i, j)
                count += 1
    return count


def large():
    count = 0
    for r in (64, 65, 96, 127, 256, 1024, 4096, 10000, 10**6):
        for t in {64, r, (64+r)//2, max(64, int(r**0.5))}:
            N = 2*r+t
            u = Q(t, N)
            err = u*u/1000
            assert marginal(N, t, N)+4*err < Q(104, 100)*u
            assert pair(N, t, 1, 2)-err >= Q(92, 100)*u*u
            assert marginal(N, t, 1)-err >= Q(92, 100)*u*u
            # Hit counts include a core label or all chosen labels are outside.
            for h in list(range(2, 43))+[N//2, N-1, N]:
                x = h*u
                assert 1-Q(104, 100)*x+Q(46, 100)*(x*x-u*x) > Q(1, 5)
                assert -4*err-5*err*h+Q(92, 100)*u*u*comb(h, 2) > 0
                count += 1
            if t*t == r:
                upper = sum(marginal(N, t, i) for i in (N-2, N-1, N))
                assert upper <= Q(1, 16)
                assert (r-t)*(1-upper) > 1
    return count


def blocks():
    # All mandatory triples, zero optional cap beyond singleton slots.
    # One disjoint r-mask plus a mask meeting all three purchased labels.
    total = 0
    for r in (3, 4):
        X = range(3*r)
        for U in combinations(X, 3):
            D = sorted(set(X)-set(U))
            pay = set(U) | set(D[:r-3])
            for row in combinations(D, r):
                S = set(row)
                missed, third = Q(1, 1+r), Q(r, 1+r)
                c = missed+third
                assert r*missed <= third and sum(missed for _ in S) <= c
                for i in D:
                    demand = missed*(i in S) - 2*third*(i in pay)
                    assert demand <= missed*(i in S)
                # No pair is used by any singleton slot.
                total += 1
    return total


if __name__ == "__main__":
    print("weighted formulas", small())
    print("gap pairs", large())
    print("two-mask laws", blocks())
