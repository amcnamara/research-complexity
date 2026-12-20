"""Diagnostics for UniformArms, finite probabilities and rational rate budgets."""
from fractions import Fraction as Q
from itertools import product
from math import log2, fsum
from random import Random


def triangular(p, r):
    return .5 * fsum((x-y)**2 / (x+y) for x,y in zip(p,r) if x+y)


def mix(t, p, r):
    return tuple((1-t)*x + t*y for x,y in zip(p,r))


def div(p, r):
    return fsum(x*log2(x/y) for x,y in zip(p,r) if x)


def relative(a, b, p, r):
    return div(mix(a, p, r), mix(b, p, r))


def two_row():
    tests = 0
    grid = [(i/6, j/6, (6-i-j)/6) for i in range(7) for j in range(7-i)]
    for p,r in product(grid, repeat=2):
        t = triangular(p, r)
        assert triangular((p[0], 1-p[0]), (r[0], 1-r[0])) <= t + 1.e-12
        for b in (.01, .125, .5, .8, .999):
            for a in (0., .05, .25, .5, .875, .99, 1.):
                raw = div((a, 1-a), (b, 1-b))
                leak = relative(a, b, p, r)
                assert b*(1-b)*t*raw - 1.e-12 <= leak <= 2*t*raw + 1.e-12
                tests += 1
    return tests


def smooth():
    gen = Random(321943)
    count = 0
    pi = (.25, .375, .375)
    for j in range(1, 11):
        u = 2.**(-j-4)
        p = (.25+u, .375-u, .375)
        s = triangular(p, pi)
        for scale in (.05, .01, .001):
            for _ in range(128):
                a = gen.uniform(-.4, .4)*scale*s**.5
                b = gen.uniform(-.4, .4)*scale*s**.5
                left = (p[0], p[1]+a, p[2]-a)
                right = (pi[0]+b, pi[1], pi[2]-b)
                assert s/2 <= triangular(left, right) <= 2*s
                for q in (0., .125, .75, 1.):
                    shift = relative(q, .5, left, right)-relative(q, .5, p, pi)
                    assert abs(shift) <= 20*scale*s*div((q, 1-q), (.5, .5)) + 5.e-15
                    count += 1
    return count


def budget():
    checks = 0
    for rho in (Q(1,7), Q(1,2), Q(9,10)):
        c = rho*(1-rho)
        for gap_exp in range(64, 1025, 16):
            gap = Q(1, 2**gap_exp)
            base = Q(1,7)
            alpha = 2*gap/(c*base)
            assert alpha < 1
            for i in range(5):
                v = alpha**i
                for b in (base+gap**2/4, base+gap):
                    raw = min(base+gap, b+2*v*gap)
                    assert (1-c*alpha*v)*raw <= b
                    checks += 1
            # M=3 and H<=1. Apply the small-gap argument only once
            # the displayed fifth-shell condition actually holds.
            if 9*alpha**5 <= gap**4/16:
                assert (base+gap**2/4-base)**2 >= 9*alpha**5
                checks += 1
    for j in range(3, 120):
        s = Q(1,2**j)
        f = Q(1,2)
        R = Q(1,3)
        b = (1-2*s)*R
        C = f+s
        price = f-6*s**2
        assert (1-3*s)*price+3*s*C <= f
        assert (1-3*s)*R < b
        checks += 1
    return checks


def failure():
    # Restoring the forward price needs the actual requested-prior
    # information. The capacity can be strictly too expensive.
    k, non, req = Q(1, 8), Q(1, 4), Q(1, 8)
    f = non+req
    assert ((1+k)*non+req+k*req)/(1+k) == f
    assert ((1+k)*non+req+k*Q(1, 2))/(1+k) > f
    # At a boundary, equivalent TV distances give different t orders.
    z = Q(1, 1024)
    a = triangular((1.,0.), (1-z,z))
    b = triangular((.5,.5), (.5-z,.5+z))
    assert a > 500*b
    # Repeating a block selector independently can lose all overlap.
    # One branch is exact, the other always reports the wrong point.
    assert Q(1,2)**32 < Q(1,10**9)
    return a/b


if __name__ == "__main__":
    print("posterior comparisons", two_row())
    print("local price shifts", smooth())
    print("exact rate checks", budget())
    print("equal TV, triangular ratio", failure())
