"""Replay algebraic and analytic controls. Python 3.13 standard library."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from math import comb
from itertools import product


def poly_multiply(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def blaschke():
    # Numerator of the annihilated part P(z)*L F(z), with repeated exact zeros.
    tests = 0
    for powers in product((1, 2, 16), repeat=3):
        rates = [F(k, 256) for k in powers]
        poly = [F(1)]
        for s in rates:
            for _ in range(5):
                poly = poly_multiply(poly, [-s, 1])
        for s in set(rates):
            for k in range(5*rates.count(s)):
                assert sum(c*comb(j, k)*s**(j-k) for j, c in enumerate(poly) if j >= k) == 0
                tests += 1
        # Telescoping bound and exact unit modulus at imaginary arguments.
        for w in (F(1, 1024), F(1, 17), F(1), F(17)):
            re, im = F(1), F(0)
            for s in rates*5:
                u, v = (w*w-s*s)/(w*w+s*s), 2*s*w/(w*w+s*s)
                re, im = re*u-im*v, re*v+im*u
            assert re*re+im*im == 1
            assert (1-re)**2+im**2 <= (10*sum(rates)/w)**2
            tests += 1
    return tests


def distant(d, P):
    # Invert using Lagrange polynomials at distinct normalized nodes. Point
    # masses replace bumps in this test of the signed moment equations.
    ys = [F(d+2+j, d+2) for j in range(d+1)]
    def original(k):
        return (1-(F(1, 4)**k+F(7, 4)**k)/2)/4
    assert original(0) == original(1) == 0
    weights = []
    for y in ys:
        poly = [F(1)]
        for z in ys:
            if z != y:
                poly = poly_multiply(poly, [-z/(y-z), 1/(y-z)])
        weights.append(-sum(c*original(k)/P**k for k, c in enumerate(poly)))
    for k in range(d+1):
        assert original(k)+sum(w*(P*y)**k for w, y in zip(weights, ys)) == 0
    return sum(abs(w)*(1+P*y) for w, y in zip(weights, ys))


def truncated(n, x, t):
    # Each entry stores the evaluated monomial coefficient times p^k. Keep the
    # slow Laplace exponential outside the power series as in (9).
    d = 48
    one = [D(1)] + [D(0)]*d
    p = D(x)/n
    a = [D(0)] + [D(4)**k*p**k/(2*k*k*comb(2*k, k)) for k in range(1, d+17)]
    r = [D(0)]
    inv = [D(1)]
    for k in range(1, d+1):
        r.append(4*a[k]+sum(r[j]*r[k-j] for j in range(1, k)))
        inv.append(2*sum(r[j]*inv[k-j] for j in range(1, k+1)))

    def mul(a, b):
        return poly_multiply(a, b)[:d+1]

    def exp_zero(h):
        assert h[0] == 0
        out = [D(1)]
        for k in range(1, d+1):
            out.append(sum(j*h[j]*out[k-j] for j in range(1, k+1))/k)
        return out

    fast = mul(mul(r, inv), exp_zero([t*v for v in r]))
    slow = mul(mul([u-v for u, v in zip(one, r)], inv),
               exp_zero([D(0), D(0)]+[-t*v for v in r[2:]]))
    q = [(u+D(-t).exp()*v-(-4*t*p).exp()*w)/2 for u, v, w in zip(one, fast, slow)]
    root = (1-(1-16*sum(a)).sqrt())/2
    z = ((1-root)*(-root*t).exp()-root*((root-1)*t).exp())/(1-2*root)
    exact = (1-z)/2
    q2 = mul(q, q)
    q4 = mul(q2, q2)
    q8 = mul(q4, q4)
    q16 = mul(q8, q8)
    q40 = mul(q8, mul(q16, q16))
    for j, coeff in ((1, q), (2, q2), (8, q8), (40, q40)):
        assert abs(sum(coeff)-exact**j) < D('1e-80')
    return 4


if __name__ == "__main__":
    print("exact product tests", blaschke())
    for degree in (4, 8, 16):
        p = 10**50
        assert distant(degree, 2*p) < F(51, 100)*distant(degree, p) < F(1, 1000)
    print("distant corrections", [4, 8, 16])
    with localcontext() as ctx:
        ctx.prec = 112
        print("Laplace extraction checks",
              sum(truncated(2**k, x, t) for k in (32, 64, 96)
                  for x in (D(1)/11, D(1), D(2)**(k//32))
                  for t in (1, 3, 2**(k//2), 2**k//7, 2**k)))
