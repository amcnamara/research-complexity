"""Exact intervals for a strictly positive product with constant side."""
from fractions import Fraction as F
from itertools import product


def power2(e):
    return F(2)**e


def bits(x):
    """Dyadic log2 interval from repeated squaring with outward rounding."""
    assert x > 0
    h = x.numerator.bit_length()-x.denominator.bit_length()
    if x < power2(h):
        h -= 1
    x /= power2(h)
    assert 1 <= x < 2
    unit = 1 << 160
    lo = x.numerator*unit//x.denominator
    hi = lo+1
    for _ in range(64):
        lo, hi = lo*lo//unit, (hi*hi+unit-1)//unit
        h *= 2
        if lo >= 2*unit:
            h += 1
            lo, hi = lo//2, (hi+1)//2
        else:
            assert hi < 2*unit
    return F(h, 2**64), F(h+1, 2**64)



def h(x):
    assert 0 < x < 1
    return tuple(x*a+(1-x)*b for a, b in zip(bits(1/x), bits(1/(1-x))))


def entropy():
    t, e = F(257, 1000), power2(-40)
    assert bits(F(5, 4))[1] < F(322, 1000)
    assert h(power2(-20))[1] < F(22, 10**6)
    f = h(t)[0]-h(2*t)[1]/2
    g = h(t)[0]-h(4*t-1)[1]/4
    assert f > F(3224, 10000) and g > F(7761, 10000)
    assert (g-h(power2(-20))[1])-bits(F(5, 4))[1] > F(454, 1000)
    assert 2*e < h(e)[0] and h(e)[1] < 42*e
    assert (1-42*e)/(F(1, 2)-e) > 2-F(1, 10**8)
    assert 1/(1+4*(1-F(1, 10**8))) < F(20001, 100000)
    assert 42*e+2*F(20001, 100000) < F(4001, 10000)
    assert F(4001, 10000)+F(1, 402) < F(403, 1000)
    p, first, last = F(12, 25), F(19, 40), F(1, 10)
    loss = h(last)[0]-201*(h(p)[1]-h(first)[0])
    assert loss > F(33, 100) and h(p)[0] > F(998, 1000)
    return float(f), float(g), float(loss)


def posterior():
    checked = 0
    for a, b in product(range(65), repeat=2):
        # Numerators of Pr(X=0|U) and Pr(Z=1|U) over 64.
        k = int(a <= b)
        miss = leak = 0
        for x, z in product(range(2), repeat=2):
            m = (a if x == 0 else 64-a)*(b if z == 1 else 64-b)
            z0 = x*z
            repaired = 0 if x == 0 else (1 if z0 else k)
            miss += m*(repaired != k)
            leak += m*(x == 0 and z == 1)
            assert z0 <= repaired <= x
        assert miss <= 64*min(a, b)
        assert miss**2 <= 64**2*leak
        checked += 1
    return checked


def controls():
    for x in range(2):
        e = power2(-40)
        y1 = F(x, 2)
        assert e*(1-y1)+(1-e)*y1 == (F(1, 2) if x else e)
        first = F(21 if x else 19, 40)
        assert (9*first+1-first)/10 == F(13 if x else 12, 25)
    # (d+7/2)/(d+8/7) compared with 7^(8/(7d+8)).
    for d in (3, 32):
        ratio = (d+F(7, 2))/(d+F(8, 7))
        assert (ratio**(7*d+8) > 7**8) == (d == 32)
        if d == 32:
            assert ratio == F(497, 464)


if __name__ == "__main__":
    controls()
    print("Conditional repairs:", posterior())
    print("Rational lower bounds, decimal display:", entropy())
