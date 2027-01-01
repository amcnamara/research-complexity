"""Exact incidence and interpolation controls, only on fixed known-winner laws."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def loss(j):
    return 1-j+comb(j, 2)


def tight(r):
    # By permutation symmetry of masks on X and its complement it suffices
    # to test the possible numbers of labels of V on the two sides.
    counts = 0
    for x in range(r//2, r//2+r+1):
        outside = 3*r-x
        assert x >= 2 and outside >= r+1
        # Pair readings positive for MM, MO, OO.
        for q in range(3):
            assert any(q <= j <= x and 2-q <= r-j <= outside for j in (1, 2))
        for u, v in product(range(x+1), range(outside+1)):
            found = False
            for j in (1, 2):
                # Extreme possible hits on V. The loss is convex in hits.
                lo = max(0, j-(x-u))+max(0, r-j-(outside-v))
                hi = min(u, j)+min(v, r-j)
                assert lo <= hi
                found |= max(loss(lo), loss(hi)) > 0
            assert found == ((u, v) != (x, 0))
            counts += 1
    return counts


def exposures():
    # Small fixture with several shifts, before a shared generic term.
    r = 10
    S, L = set(range(5)), set(range(5, 15))
    fill = sorted(set(range(30))-S-L)
    B = loss(len(S))
    rows, payments = set(), 0
    for l in range(B):
        for I0 in [()] + list(combinations(sorted(L), 2)):
            I = set(I0)
            for e in (0, 2):
                A = I | set(range(e)) | set(fill[:r-e-len(I)])
                V1 = {0} | set(fill[:r-1])
                V2 = S | set(fill[:r-len(S)])
                assert len(A) == len(V1) == len(V2) == r
                law = [(B, A), (B-l, V1), (l, V2)]
                key = tuple(sum(v for v, X in law if i in X) for i in range(30))
                assert key not in rows
                rows.add(key)
                for t in range(len(L)+1):
                    for W0 in combinations(sorted(L), t):
                        W = set(W0)
                        X = S | W
                        val = sum(v*loss(len(Z & X)) for v, Z in law)
                        assert val == B*(l+loss(len(I & W)+e))
                        payments += 1
    return len(rows), payments


def interpolation(d, tau):
    grid = [i*i for i in range(d+1)]
    factors = []
    for x in grid:
        f = prod((-tau-j)/(x-j) for j in grid if j != x)
        factors.append(f)
    assert sum(factors) == 1
    for p in range(1, d+1):
        assert sum(L*x**p for x, L in zip(grid, factors)) == (-tau)**p
    base = prod(1+tau/j for j in grid[1:])
    assert base <= 32
    decay = F(1)
    for i in range(1, d+1):
        decay *= F(d+1-i, d+i)
        assert abs(factors[i]) == (2*tau/(i*i+tau))*base*decay
        assert decay == F(comb(2*d, d+i), comb(2*d, d))
        # Check the interpolation bound with neighbor ratio 1/(1-rho).
        rho = F(1, 512*d)
        assert decay <= (1-rho)**(i*i)


def signed():
    # On one rectangle, sum signed products. Exact expansion of
    # one minus the correction into nonnegative factors.
    n = 0
    for f, h, c in product(range(-9, 10), range(-9, 10), (1, 3, 9)):
        a, b, t = F(f, 9), F(h, 9), F(c, 10)
        parts = [1-t, t*(1-a)*(1+b)/2, t*(1+a)*(1-b)/2]
        assert min(parts) >= 0 and sum(parts) == 1-t*a*b
        n += 1
    return n


if __name__ == "__main__":
    print("tight profiles", sum(tight(r) for r in range(5, 25)))
    print("different rows, readings", exposures())
    for d in range(1, 33):
        for tau in (F(1, 3), F(2), F(11, 5), F(3)):
            interpolation(d, tau)
    print("128 interpolation grids, signed rectangles", signed())
