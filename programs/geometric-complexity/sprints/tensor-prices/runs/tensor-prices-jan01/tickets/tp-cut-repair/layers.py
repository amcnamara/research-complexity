"""Rational checks for the varying-size comparison of bad directions."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def coefficients(xs, values):
    """Line plus successive slope jumps, evaluated on the positive parts."""
    slopes = [(y-x)/(b-a) for x, y, a, b in zip(values, values[1:], xs, xs[1:])]
    jumps = [0]+[b-a for a, b in zip(slopes, slopes[1:])]+[0]
    return [values[0]-xs[0]*slopes[0], slopes[0]]+jumps


def fixture(r):
    k = 3*r
    d = comb(k, 2)
    n = comb(k, r)
    eta = F(1, 64*n*factorial(d))
    h = (-eta, F(1, 2)+2*eta, F(1, 2)-eta)
    sizes = list(range(r, 2*r))
    xs = [-F(3, 2*s) for s in sizes]
    rows = []
    classes = 0
    for s, x in zip(sizes, xs):
        t = k-s
        a, b = -x, F(2*r-3, 2*t)
        ii, io, oo = ((1-2*eta)/(s*(s-1)), (3*r-5+4*eta)/(2*s*t),
                      ((r-2)**2-2*eta)/(t*(t-1)))
        assert 0 < a < b < 1 and all(0 < c < 1 for c in (ii, io, oo))
        assert s*a+t*b == r
        assert ((s-1)*ii+t*io)/(r-1) == a
        assert (s*io+(t-1)*oo)/(r-1) == b
        for numerator, denom, val in (
                ([comb(j, 2) for j in range(3)], comb(s, 2), ii),
                ([j*(r-j) for j in range(3)], s*t, io),
                ([comb(r-j, 2) for j in range(3)], comb(t, 2), oo)):
            assert sum(w*p for w, p in zip(h, numerator))/denom == val
        rows.append([b, ii, io, oo])
        bad = []
        for i, j in product(range(s+1), range(t+1)):
            f = 1-i*a-j*b+comb(i, 2)*ii+i*j*io+comb(j, 2)*oo
            if f <= 0:
                bad.append((i, j, f))
            classes += 1
        assert bad == [(s, 0, -eta)]
    coefs = [coefficients(xs, ys) for ys in zip(*rows)]
    lipschitz = max(sum(abs(v) for v in c[1:]) for c in coefs)
    radius = eta/(128*k*k*(1+lipschitz))
    assert (1+lipschitz)*radius*(k+k*k) < eta/4

    def predict(coords):
        return [sum(a*b for a, b in zip(c, coords)) for c in coefs]

    pairs = 0
    for i, x in enumerate(xs):
        for h0 in (-radius, 0, radius):
            u = x+h0
            vals = predict([1, u]+[max(0, u-a) for a in xs])
            assert all(abs(b-c) <= lipschitz*abs(h0) for b, c in zip(vals, rows[i]))
        # Use rational convex combinations of any two size levels.
        for j, y in enumerate(xs):
            for w in (F(0), F(1, 8), F(1, 2), F(1)):
                u = w*x+(1-w)*y
                z = [w*max(0, x-a)+(1-w)*max(0, y-a) for a in xs]
                assert all(p >= max(0, u-a) for p, a in zip(z, xs))
                assert predict([1, u]+z) == [w*a+(1-w)*b for a, b in zip(rows[i], rows[j])]
                gap = w*x*x+(1-w)*y*y-max(2*u*a-a*a for a in xs)
                assert gap >= 0 and (gap == 0) == (i == j or w in (0, 1))
                pairs += 1
    count = sum(comb(k, s) for s in sizes)
    assert (2**k-count)*4**r <= 2*27**r
    print(r, len(sizes), classes, pairs, count)


if __name__ == "__main__":
    print("r, sizes, word classes, two-level mixtures, contacts")
    for size in (6, 7, 9, 12):
        fixture(size)
