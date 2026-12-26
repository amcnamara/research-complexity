"""Outward rational checks for the entropy, interpolation and graph estimates.

All 'log' values below are midpoints with absolute error < 10^-14 on
the checked range. The final tests allow 10^-8 for all propagated errors.
"""
from fractions import Fraction as R
from functools import cache

SCALE = 10**18
TOL = R(1, 10**8)


def unitlog(x):
    # Each floor drops less than 10^-18. The tail is < 10^-18.
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    a, b = t.numerator, t.denominator
    p, q = a, b
    total = 0
    for k in range(20):
        total += (2*SCALE*p)//((2*k+1)*q)
        p *= a*a
        q *= b*b
    assert R(2*p, 41*q)/(1-t*t) < R(1, SCALE)
    return R(total+10, SCALE)


@cache
def log(x):
    assert x > 0
    k = 0
    x = R(x)
    while x < 1:
        x *= 2
        k -= 1
    while x > 2:
        x /= 2
        k += 1
    assert abs(k) < 100
    return unitlog(x)+k*unitlog(R(2))


def xlog(x):
    return x*log(abs(x)) if x else R(0)


def F(n, k):
    return xlog(n)-xlog(k)-xlog(n-k)


def tan(n, k, x):
    return F(n, k)+(x-k)*log((n-k)/k)


breaks = [R(".20"), R(".45"), R(1), R("1.53")]
weights = [R(".4"), R(37, 55)-R(".4"), 1-R(37, 55), R(-1)]


def potential(x):
    return sum(c*xlog(x-b) for c, b in zip(weights, breaks))


def low():
    u, t, p = map(R, (".16246", ".05543", ".2955"))
    slope = sum(c*log(b-u) for c, b in zip(weights, breaks))
    a = R(".25")
    for x, y in [(R(0), R(0)), (R(".2"), R(0)), (R(".2"), R(".2"))]:
        bound = (p*tan(1, a+t, a+y)
                 + (1-p)*(tan(2, u-t, x-y)+tan(1-a, t, y))
                 + potential(u) + (x-u)*slope)
        assert bound+TOL < R("1.24")
    for i in range(200, 1531):
        x = R(i, 1000)
        assert F(R("2.74"), x)+potential(x)-TOL > R("1.243")
    # Margin left at the end of the inverse-coefficient estimate.
    h, y, r = R(".63"), R(".20"), R("1.99")
    assert F(r, h)-TOL > R("1.242")
    assert F(R("2.75"), y)+F(1+h-a-y, h-a-y)+TOL < R("1.221")
    assert F(R("2.74"), y)-TOL > R(".71")
    assert F(r, a)-TOL > R(".75")
    assert log(2)+TOL < R(".694")
    print("three tangent vertices and 1331 grid points checked")


def exp_upper(x):
    # Series at 0 for 0 <= x <= 1. The remainder is below 2/21!.
    assert 0 <= x <= 1
    term = result = R(1)
    for k in range(1, 21):
        term *= x/k
        result += term
    return R((result*SCALE).__floor__()+2, SCALE)


def high():
    c, th, v, r = R("1.7"), R(".24"), R(".99"), R("1.99")
    # Right endpoints on [0,1/2]. Round the denominator down.
    m = 1000
    e = exp_upper(th)
    total = R(0)
    for i in range(1, m+1):
        t = R(i, 2*m)
        d = 1-e*(1-1/exp_upper(c*t))
        lower = R((d*SCALE).__floor__(), SCALE)
        assert lower > R(".26")
        total += th-c*t-log(lower)
    penalty = v*log(2*v/c)-v+c/2
    assert th-total/(2*m)-penalty-TOL > R(".019")
    assert F(v, R(".5"))+(v-R(".5"))*log(r)-1-TOL > R(".023")
    assert R("2.4")*log(2/r)+TOL < R(".013")
    assert log(r)-TOL > R(".68")
    assert F(r, R(".25"))-TOL > R(".75")
    assert F(r, R(".49"))-TOL > R(1)
    assert F(R("2.74"), R(".10"))-TOL > F(1, R(".1"))
    print("1000 geometric moment bounds and both endpoint margins checked")


if __name__ == "__main__":
    low()
    high()
