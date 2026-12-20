"""Private entropy checks. Finite laws use rational arithmetic.
Scale and Taylor checks use Python's high-precision Decimal.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from math import prod


def channel(p, alpha):
    beta = alpha/4
    rows = {}
    for z in product((-1, 1), repeat=len(p)):
        prob = [(1+beta*y)/(2**len(p)) for y in z]
        assert max(prob) <= (1+alpha)*min(prob)
        rows[tuple(y/beta for y in z)] = sum(x*q for x, q in zip(p, prob))
    assert sum(rows.values()) == 1
    for i, j in product(range(len(p)), repeat=2):
        assert sum(y[i]*w for y, w in rows.items()) == p[i]
        assert sum(y[i]*y[j]*w for y, w in rows.items()) == (i == j)/beta**2
    return rows


def controls():
    cases = 0
    for alpha, p in product((F(1, 1000), F(1, 2), F(99, 100)),
                            ((F(0), F(1, 4), F(3, 4)), (F(1, 3),)*3)):
        rows = channel(p, alpha)
        # The pilot is fixed independently of the three test draws.
        for t in ((F(1, 2),)*3, (F(1, 8), F(1, 4), F(1))):
            first = [F(0)]*3
            second = [F(0)]*3
            u = (F(9), F(-2), F(5))
            for obs in product(rows, repeat=3):
                mass = prod(rows[y] for y in obs)
                for j in (1, 2, 3):
                    raw = sum(u[i]*prod(y[i]-t[i] for y in obs[:j]) for i in range(3))
                    centered = sum(u[i]*prod(y[i]-p[i] for y in obs[:j]) for i in range(3))
                    first[j-1] += raw*mass
                    second[j-1] += centered**2*mass
            for j in (1, 2, 3):
                assert first[j-1] == sum(u[i]*(p[i]-t[i])**j for i in range(3))
                assert second[j-1] <= (16/alpha**2)**j*sum(v*v for v in u)
                cases += 1
    return cases


def remainders():
    ratios = [D(0), D(1)] + [D(10)**j for j in range(-80, 81)]
    ratios += [1+sign*D(10)**(-j) for j in range(1, 31) for sign in (-1, 1)]
    for x in ratios:
        u = x-1
        err = (x*x.ln() if x else 0)-u-u*u/2+u**3/6
        assert 0 <= err <= u**4/3 + D("1e-140")
    return len(ratios)


def scales():
    count = 0
    # Work with H=log S, G=log N; include G immensely larger than H.
    for H in map(D, (201, 301, 1000, 9999, 100000)):
        L = H//100
        for G in (2*H+H.ln(), 3*H, 1000*H, D("1e50")):
            # Keep centered and uncentered logarithms separate to avoid
            # cancellation when G is astronomical.
            log_inv_r = G/2 - H.ln()/2 - D(1000).ln()
            assert 0 <= log_inv_r <= 1+G-H
            assert L*D(14).ln()+2*H.ln() < H/2
            assert H**2/L**2 <= 40000
            for x in map(D, (1, 2, 3, 100, "1e30", "1e100")):
                assert 2*L*(10*x).ln() - D(480)*H*x*x < -20*H
                count += 1
    return count


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 160
        print(controls(), "private product cases,", remainders(), "Taylor ratios,",
              scales(), "scale checks")
