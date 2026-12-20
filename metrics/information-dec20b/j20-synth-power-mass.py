"""Exact arithmetic after dividing the coefficients by I_0."""
from fractions import Fraction as F
from itertools import product


def cheb(kmax):
    a, b = [1], [1, -2]
    yield a
    yield b
    for k in range(2, kmax+1):
        c = [0]*(k+1)
        for i, t in enumerate(a):
            c[i] -= t
        for i, t in enumerate(b):
            c[i] += 2*t
            c[i+1] -= 4*t
        assert (c[0], c[1], c[2]) == (1, -2*k*k, 2*k*k*(k*k-1)//3)
        a, b = b, c
        yield b


def dot(a, x):
    y = 0
    for c in reversed(a):
        y = x*y+c
    return y


def check_null(p):
    # Fair private sign groups on a null cell, normalized variance 1/4.
    n = len(p)-1
    second = F(0)
    for signs in product((F(1, 2), F(-1, 2)), repeat=n):
        z, y = 1, 0
        for c, sign in zip(p[1:], signs):
            z *= sign
            y += c*z
        second += y*y
    assert second/2**n == sum(c*c*F(1, 4)**j for j, c in enumerate(p))
    return 2**n


def check(g, polynomials):
    kmax = len(polynomials)-1
    b = [F(2)]
    for k in range(kmax):
        b.append(b[-1]*(k-g)/(k+1+g))
    # Ordinary and k^2-weighted tails before the indicated index.
    def tail(k):
        return abs(b[k])*(k+g)/(2*g)
    def weighted(k):
        return b[k]*(k+g)*k*(k-1)/(2*g-2)
    p = [F(0)]
    paths, tests = 0, 0
    nodes = [F(0), F(1, 2**60), F(1, 100), F(1, 3), F(1, 2), F(9, 10), F(1)]
    for k in range(1, kmax):
        p.append(F(0))
        for i in range(1, k+1):
            p[i] += b[k]*polynomials[k][i]
        assert p[0] == 0 and sum(map(abs, p)) <= (2 if g > 1 else 1)*7**k
        if k <= 8:
            paths += check_null(p)
        if k == 1:
            continue
        assert tail(k)-tail(k+1) == abs(b[k])
        if g > 1:
            assert weighted(k)-weighted(k+1) == k*k*b[k]
            assert p[2] > 0
        for x in nodes:
            c = dot(polynomials[k], x)
            assert 0 <= 1-c <= 2*min(1, k*k*x)
            tests += 1
    return paths, tests


if __name__ == "__main__":
    polynomials = list(cheb(48))
    gammas = [F(1, 100), F(1, 2), F(99, 100), F(101, 100), F(5, 4),
              F(3, 2), F(7, 4), F(199, 100)]
    results = [check(g, polynomials) for g in gammas]
    print("exponents", len(gammas), "null sign paths", sum(p for p, _ in results),
          "shifted basis checks", sum(t for _, t in results))
