"""Rational and numerical controls for independent site dephasing."""
from fractions import Fraction as F
from math import asin, comb, cos, exp, expm1, fsum, log, sin, sqrt


def coefficient_test(T, d):
    # Majorize (3) by replacing K with its sup bound T and signs by plus.
    u = F(1, 128*T)
    c = [F(comb(2*i, i), 4**i*(2*i+1)) for i in range(d)]
    a = [F(0)]
    b = [F(0)]
    for k in range(1, d+1):
        a.append(sum(c[i]*c[k-1-i] for i in range(k)))
        assert a[k] == F(4**k, 2*k*k*comb(2*k, k))
        b.append(2*T*a[k]+4*T*sum(a[j]*b[k-j] for j in range(1, k)))
    assert T*sum(x*u**k for k, x in enumerate(a)) <= F(1, 32)
    assert sum(x*u**k for k, x in enumerate(b)) <= F(1, 14)


def probability(p, t):
    a = asin(sqrt(p))**2
    disc = 1-16*a
    if abs(disc) < 1.e-14:
        return (1-(1+t/2)*exp(-t/2))/2
    if disc < 0:
        w = sqrt(-disc)
        return (1-exp(-t/2)*(cos(t*w/2)+sin(t*w/2)/w))/2
    w = sqrt(disc)
    slow = 8*a/(1+w)
    fast = (1+w)/2
    return (slow*expm1(-fast*t)-fast*expm1(-slow*t))/(2*w)


def grid():
    tested = 0
    for p in [0., .5, .2, sin(.25)**2]+[2.**(-j) for j in range(2, 46)]:
        for t in [1, 2, 3, 10, 100, 1000]+[2**j for j in range(1, 50, 2)]:
            q = probability(p, t)
            assert 0 <= q <= min(1, 8*p*t)
            assert abs(q-2*p*t) <= 8*p+64*(p*t)**2
            tested += 1
    return tested


def partials():
    # Track the absolute error divided by p in (5).
    gaps = []
    for p in [.5, .2, sin(.25)**2]+[2.**(-j) for j in range(2, 21)]:
        total = 0.
        for t in range(1, 2**14+1):
            total += probability(p, t)/(2*t*t)
            if t & (t-1) == 0:
                gaps.append(abs(total/p-log(min(t, 1/p))))
    assert max(gaps) < 3
    return len(gaps), max(gaps)


def populations():
    checks = 0
    for n in [16, 64, 256, 1024, 4096]:
        for m in [int(sqrt(n)), n//2, n]:
            p = 1/m
            entropy = -log(p)-(m-1)*log(1-p)
            for J in [int(sqrt(n)), n]:
                L = fsum(1/t for t in range(1, J+1))
                trunc = fsum(m*probability(p, t)/(2*t*t) for t in range(1, J+1))
                variance = fsum((L/(2*t))**2*(m*q*(1-q)+(m*q)**2)/(L*t)
                                for t in range(1, J+1) for q in [probability(p, t)]) - trunc**2
                assert 0 <= variance <= 18*L**2
                assert -4 <= entropy-trunc <= log(1+n/J)+4
                checks += 1
    return checks


if __name__ == "__main__":
    for duration in [1, 3, 31, 512, 2**30, 2**90]:
        coefficient_test(duration, 32)
    print("6 rational majorants of degree 32")
    print(grid(), "time tests, truncated errors", partials(), "population tests", populations())
