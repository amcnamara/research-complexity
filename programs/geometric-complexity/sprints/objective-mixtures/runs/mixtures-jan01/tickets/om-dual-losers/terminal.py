"""Terminal capacity and actual-mixture controls. No graph or leaf procedure."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def graph_points():
    # Abstract bit outputs at three vertices of one cell. Scale 16,
    # scaled raw endpoints at the first two and an inexact midpoint bit.
    corners = [(16, (0, 16), 0), (16, (16, 0), 0), (16, (8, 8), Q(1, 10**80))]
    K = max(a/d for a, u, d in corners if d)
    count = 0
    for i in range(51):
        for j in range(51-i):
            w = [Q(i, 50), Q(j, 50), Q(50-i-j, 50)]
            a = sum(t*r[0] for t, r in zip(w, corners))
            c = [sum(t*r[1][l] for t, r in zip(w, corners)) for l in range(2)]
            D = w[2]*corners[2][2]
            # Convex interpolation of the entire activated preimages.
            h = (w[0]+w[1])*16
            z = [16*w[1], 16*w[0]]
            assert 0 <= h <= a and h >= a-K*D
            assert sum(z) == h and min(z) >= 0  # segment membership
            assert all(0 <= x-y <= a-h for x, y in zip(c, z))
            if D == 0:
                assert c == z
            count += 1
    return count


def controls(r):
    # Three actual masks as abstract directions. Coefficients have common
    # contraction bounds but different ratios even after normalization.
    k = 3*r
    A = [set(range(i, i+r)) for i in (0, r, 2*r)]
    B = 2*comb(k, 2)*(12*r+2)**2
    C = 16*B+2
    arrays = [(C*C, C, 1), ((10**25*C)**2, 10**25*C, 1)]
    for z in arrays:
        assert z[-1] == 1 and all(C*x <= y for x, y in zip(z[1:], z))
    count = 0
    for word in product((0, 1), repeat=k):
        W = {i for i in range(k) if word[i]}
        for a, b in product((0, 1), repeat=2):
            hits = [len(Ai & W) for Ai in A]
            values = [g(a+1-b+j) for j in hits]
            payments = [sum(u*v for u, v in zip(z, values)) for z in arrays]
            assert min(payments) >= 0 and all((t == 0) == (not any(values))
                                             for t in payments)
            count += 1
    return count


def blocks():
    # On a fixed true three-mask law, check the scalar splitting budget
    # for all disjoint mandatory and optional choices and caps one and two.
    law = [({0, 1, 2}, 10**19), ({0, 3, 4}, 5), ({6, 7, 8}, 1)]
    paid = extra = total = 0
    for flags in product(range(3), repeat=9):
        U = {i for i, f in enumerate(flags) if f == 1}
        D = {i for i, f in enumerate(flags) if f == 2}
        for s in (1, 2):
            cost = sum(w*g(len(U & A)) for A, w in law)
            miss = [(D & A, w) for A, w in law if not U & A]
            G = sum(w for A, w in law if len(U & A) >= 3)
            T = sum(len(S)*w for S, w in miss if len(S) > s)
            total += 1
            if T <= s*G:
                paid += 1
                extra += int(T > 0)
                pieces = [(set(sorted(S)[i:i+s]), w)
                          for S, w in miss for i in range(0, len(S), s)]
                assert sum(w for S, w in pieces) <= cost
                for i in D:
                    demand = sum(w*(1-len(U & A)) for A, w in law if i in A)
                    assert sum(w for S, w in pieces if i in S) >= demand
                for i, j in combinations(D, 2):
                    available = sum(w for A, w in law if {i, j} <= A)
                    assert sum(w for S, w in pieces if {i, j} <= S) <= available
    return total, paid, extra


if __name__ == "__main__":
    print("activation", graph_points())
    print("losses", sum(controls(r) for r in (3, 4, 5)))
    print("blocks", blocks())
