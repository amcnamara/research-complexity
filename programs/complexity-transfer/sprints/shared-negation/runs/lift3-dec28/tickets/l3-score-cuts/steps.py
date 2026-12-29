"""Exact integer and rational controls of the two-scale staircase approximation."""

from fractions import Fraction
from math import lcm


def ceil_log2(x):
    num, den = x.numerator, x.denominator
    return ((num + den - 1) // den - 1).bit_length()


def odd_sine(n):
    # Polynomial sin(n arcsin t)/t in t^2 by the two-step recurrence.
    assert n % 2 == 1 and n >= 3
    a, b = [1], [3, -4]
    for _ in range(5, n+1, 2):
        d = [0]*(len(b)+1)
        for i, v in enumerate(b):
            d[i] += 2*v
            d[i+1] -= 4*v
        for i, v in enumerate(a):
            d[i] -= v
        a, b = b, d
    assert b[0] == n and sum(b) == (-1)**(n//2)
    assert sum(map(abs, b)) <= n*3**n
    return b


def power(a, p):
    # Coefficient recurrence from A (A^p)' = p A' (A^p).
    out = [a[0]**p]
    for j in range(1, (len(a)-1)*p+1):
        val = sum(((p+1)*k-j)*a[k]*out[j-k] for k in range(1, min(j+1, len(a))))
        q, r = divmod(val, j*a[0])
        assert r == 0
        out.append(q)
    assert sum(out) == sum(a)**p
    return out


def antiderivative(n, m):
    c = power(odd_sine(n), 2*m)
    den = lcm(*range(1, 2*len(c), 2))
    v = [x*(den//(2*i+1)) for i, x in enumerate(c)]
    total = sum(v)
    assert total > 0 and 2*total*n*4**m >= den*n**(2*m)
    # Lower integration limit -1, normalized at +1.
    def coarse(t):
        a, b = t.numerator, t.denominator
        num, scale = 0, 1
        for x in reversed(v):
            num = num*a*a + x*scale
            scale *= b*b
        return Fraction(1, 2) + Fraction(num*a, 2*total*(scale//b))
    return coarse


def check(T, J):
    D = 2*(T+1)
    H = Fraction(T+1, J)
    m = ceil_log2(128*H)
    n = 32*J+1
    coarse = antiderivative(n, m)
    dyadic = [Fraction(2**i, 2*D) for i in range(ceil_log2(8*H)+1)]
    z = 2*H/D
    def local(t):
        u = Fraction(1)
        for r in dyadic:
            u *= t+r
        return u**(2*m)

    errors = {}
    for j in range(T):
        x = Fraction(2*j+1, 2)
        t = x/D
        q = coarse(t)
        assert 0 <= q <= 1 and coarse(-t) == 1-q
        if x >= H:
            assert 1-q <= (H/x)**2/4**m
        u, v = local(t), local(-t)
        if x <= 4*H:
            assert v*9**m <= u
        den = (z**(2*m)+t**(2*m))*(u+v)
        assert den >= t**(2*m*(len(dyadic)+1))
        combined = (z**(2*m)*u+t**(2*m)*(u+v)*q)/den
        err = 1-combined
        assert 0 <= err <= min(1, (4*H/x)**2)*2/4**m
        errors[x] = err
    # The sum over ALL shifts bounds the error for any subset of shifts.
    for a in range(T+1):
        err = sum(errors[abs(Fraction(2*a-2*s+1, 2))] for s in range(1, T+1))
        assert err < Fraction(1, 8)
    return T*(T+1), 2*m*(n-1)+1


if __name__ == "__main__":
    cases = [(1, 1), (2, 1), (3, 2), (4, 3), (5, 5), (8, 1), (13, 3), (17, 2),
             (20, 2), (32, 1)]
    totals = [check(T, J) for T, J in cases]
    print("parameter choices, shifts and positions, largest coarse degree",
          len(cases), sum(t[0] for t in totals), max(t[1] for t in totals))
