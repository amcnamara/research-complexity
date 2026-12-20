"""Deterministic checks of the independent product variance bound and scales."""
from fractions import Fraction as F
from itertools import product
from math import log


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def exact(alpha):
    p = (F(0), F(1, 100), F(1, 4), F(74, 100))
    ii = range(4)
    beta = alpha / 4
    law = {tuple(t/beta for t in z): (1 + beta*dot(p, z))/16
           for z in product((-1, 1), repeat=4)}
    assert sum(law.values()) == 1
    e = lambda f: sum(w*f(y) for y, w in law.items())
    assert tuple(e(lambda y: y[i]) for i in ii) == p
    # Raw covariance of averages over m independent reports
    m = 97
    v = 1/(beta**2*m)
    c = [[(e(lambda y: y[i]*y[k])-p[i]*p[k])/m for k in ii] for i in ii]
    assert c[1][3] < 0 and c[1][3]**2 > 0
    count = 0
    for pilot in law:
        t = [F(int(u > 0)) for u in pilot]  # independent single report clipped
        for large in (False, True):
            a = [F((-1)**i*(i+1)) * (bool(t[i]) == large) for i in ii]
            q = [p[i]-t[i] if large else p[i] for i in ii]
            for d in range(1, 4 if large else 12):
                actual = sum(a[i]*a[k]*((c[i][k]+q[i]*q[k])**d
                                         - (q[i]*q[k])**d) for i in ii for k in ii)
                bound = sum(a[i]**2*((v+q[i]**2)**d-q[i]**(2*d)) for i in ii)
                assert 0 <= actual <= bound
                count += 1
    return count


def scales():
    cnt = 0
    for s in (289, 1024, 65536, 10**8):
        h = s*log(2)
        degree = int(h/100)
        assert h/200 <= degree <= h/100
        # S=2^s, alpha=2^-a, n=2^(b+2a); near threshold and extreme N.
        for b, a in product((2*s+s.bit_length(), 4*s, 10**60), (1, 10**9)):
            N_log = ((b+2*a)-2*a)*log(2)
            assert N_log >= 2*h+log(h)
            neg_log_R = (N_log-log(h))/2 - log(1000)
            assert 0 <= neg_log_R <= 1+N_log-h
            assert 64*degree <= 10**6*h
            assert 2*log(h)+degree*log(10)-h/2 < 0
            # Check the log bound after removing R^2 and dividing the
            # remaining exponent by x^2, via log(100*x^2)/x^2 ≤ 5.
            assert 5*degree - 10**6*h/2048 <= -20*h
            cnt += 1
    return cnt


if __name__ == "__main__":
    print(sum(exact(F(1, 2**a)) for a in (1, 64)), "conditional variances",
          scales(), "scale checks")
