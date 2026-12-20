"""Checks for the local rounding obstruction. Standard library only."""
from fractions import Fraction as F
from functools import cache
from math import cos, exp, expm1, log, pi


@cache
def trees(n):
    if n == 1:
        return (None,)
    return tuple((l, r) for i in range(1, n) for l in trees(i) for r in trees(n-i))


def expand(t, d=0):
    # Return m and the list of (path discount, product of left moments).
    if t is None:
        return F(1, 4), [(F(1), F(1))]
    a, u = expand(t[0], d+1)
    b, v = expand(t[1], d+1)
    discount = F(d+2, d+3)
    m = 1-discount*(1-a*b)
    return m, [(discount*x, y) for x, y in u] + [(discount*x, a*y) for x, y in v]


def grids():
    checks = 0
    for length in (4, 8, 23, 45, 100):
        eps = 4*pi**2/length**2
        log_m = length/2+log(4)
        for t in (0.01, 0.1, 0.25, 0.5, 1, 2, 3, 5, 8, 15, 30, 50, 100):
            # The normalized measure of each active grid point, including
            # the expected number of copies. Its label weight has log -s.
            grid = []
            for k in range(-int(t)-length-2, length+1):
                y = k+t
                if abs(y) >= length/2:
                    continue
                p = (1+cos(2*pi*y/length))/length
                if p:
                    s = t + log_m + k - log(p)
                    assert s >= log(4)-1e-12
                    grid.append((p, s))
            assert abs(sum(p for p, _ in grid)-1) < 1e-12
            for j in range(1, 31):
                h = t*j/30
                assert sum(p for p, s in grid if s < h) <= eps*h*h+1e-12
                lam = j/30
                lhs = sum(p*(-expm1(-lam*s)) for p, s in grid)
                rhs = exp(-8*eps/lam**2)*(-expm1(-lam*t))
                assert lhs+1e-12 >= rhs
                checks += 1
    return checks


def retained():
    # One deterministic word. A rounding produces 0 or 8 copies with
    # equal chances and per-copy weight w/4. Trees are right combs.
    # For the last leaf, C at the next generation is 8*Bin(C,1/2).
    # Its conditional expected root mass is C/4^depth. Lambda = 1/2.
    from math import comb
    law = {1: F(1)}
    checks = 0
    for depth in range(1, 4):
        gen = {}
        for count, p in law.items():
            for j in range(count+1):
                gen[8*j] = gen.get(8*j, 0)+p*F(comb(count, j), 2**count)
        law = gen
        assert sum(law.values()) == 1
        assert sum(c*p for c, p in law.items()) == 4**depth
        for cap in range(max(law)+1):
            kept = sum(c*p for c, p in law.items() if c <= cap)/F(4**depth)
            assert kept**3 <= F(cap, 4**depth)
            checks += 1
    return checks


if __name__ == "__main__":
    tested = 0
    for n in range(1, 10):
        for tree in trees(n):
            root, leaves = expand(tree)
            assert len(leaves) == n
            assert F(3, 4)*sum(a*b for a, b in leaves) == 1-root
            tested += 1
    print(tested, "ordered trees,", grids(), "grid tests,", retained(), "mass cutoffs")
