"""Outward rational intervals for constants in the fixed-schedule proof."""
from fractions import Fraction as F

ONE = (F(1), F(1))
TWO = F(2)
R = F(237, 1000)


def plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(c, a):
    return (c*a[0], c*a[1]) if c >= 0 else (c*a[1], c*a[0])


def log_interval(x):
    assert x > 0
    if x < 1:
        return scale(-1, log_interval(1/x))
    # Odd-power series. Bound all later terms by a geometric series.
    y = (x-1)/(x+1)
    v = F(0)
    for j in range(1, 162, 2):
        v += 2*y**j/j
    return v, v + 2*y**163/(163*(1-y*y))


LOG2 = log_interval(TWO)


def in_bits(a):
    assert a[0] > 0 and LOG2[0] > 0
    return a[0]/LOG2[1], a[1]/LOG2[0]


def g(m):
    a = ((1+m)/2)**3
    b = ((1-m)/2)**3
    return in_bits(plus(scale(a, log_interval((a+b)/a)),
                        scale(b, log_interval((a+b)/b))))


def endpoints():
    assert F(2, 3) < LOG2[0] < LOG2[1] < F(7, 10)
    z = F(37, 100)
    assert F(3, 2)*(F(7, 10)+F(3, 2)*z*z) < F(9, 4)*(1-z*z)/(1+3*z*z)
    assert (1-z)/(1+z) < LOG2[0]
    x = F(14, 100)
    assert F(36, 100) < (R+x)/(1+R*x) < z
    assert x < R
    gr = g(R)
    assert F(20496, 100000) < gr[0] < gr[1] < F(20497, 100000)
    assert g(F(36, 100))[1] < F(157, 1000)
    assert (F(1, 4)+F(157, 1000))/2 < gr[0]
    p = (1+R)/2
    entropy = in_bits(plus(scale(-p, log_interval(p)),
                           scale(p-1, log_interval(1-p))))
    rate = plus(gr, plus(ONE, scale(-1, entropy)))
    assert F(40672, 10000) < 1/rate[1] < 1/rate[0] < F(40673, 10000)
    # Three standard deviations for the auxiliary information.
    ratio = in_bits(log_interval(p/(1-p)))
    assert 9*p*(1-p)*ratio[1]**2 < F(11, 10)**2
    beta = in_bits(log_interval(F(8, 7)))
    assert F(155726, 10000) < 3/beta[1] < 3/beta[0] < F(155727, 10000)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this check")
    endpoints()
    print("Certified intervals for lower and upper coefficients:",
          "(4.0672,4.0673) and (15.5726,15.5727)")
