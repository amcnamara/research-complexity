"""Finite controls for one oriented cut. Python 3.13 standard library."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt


def frame(t):
    return ((1-t*t)/(1+t*t), 2*t/(1+t*t))


def entries(v, e):
    x, y = v
    a, b = e
    return a*x*x+b*y*y, (a-b)*x*y, a*y*y+b*x*x


def root(a, b, depth, degree):
    # Both column factors have unit mass in this control.
    if a[0] < a[1]:
        a, b = a[::-1], b[::-1]
    if not a[0]:
        return 0.
    t = a[1]/a[0]
    if t <= Q(1, 2**depth):
        return sqrt(a[0]*b[0])
    u = Q(1)
    while 2*t <= u:
        u /= 2
    scale = b[0]+u*b[1]
    if not scale:
        return 0.
    s = float((u-t)*b[1]/scale)
    assert 0 <= s <= .5
    # Binomial coefficients in 1 - sqrt(1-s).
    v, c = 1., .5
    for j in range(1, degree+1):
        v -= c*s**j
        c *= (2*j-1)/(2*j+2)
    return sqrt(a[0]*scale)*v


def test():
    vals = [Q(0), Q(1, 2**64), Q(1, 512), Q(1, 3), Q(1)]
    axes = [frame(t) for t in (Q(0), Q(1), 1-Q(1, 2**48), Q(-2, 3))]
    rows = [(v, (1/(1+t), t/(1+t))) for v, t in product(axes, vals)]
    rows = [(v, (a/len(rows), b/len(rows))) for v, (a, b) in rows]
    # Pair each output axis with its perpendicular to make sum B = I.
    cols = [(w, e) for (x, y), e in rows for w in ((x, y), (-y, x))]
    count = 0
    for k in [3, 6, 12]:
        total = err = 0
        for (u, a), (v, b) in product(rows, cols):
            c, s = u[0]*v[0]+u[1]*v[1], u[0]*v[1]-u[1]*v[0]
            A, B = entries(u, a), entries(v, b)
            p = A[0]*B[0]+2*A[1]*B[1]+A[2]*B[2]
            x, y = a[0]*b[0]+a[1]*b[1], a[0]*b[1]+a[1]*b[0]
            assert p == x*c*c+y*s*s
            total += p
            err += (c*(sqrt(x)-root(a, b, 2*k, k)))**2
            err += (s*(sqrt(y)-root(a, b[::-1], 2*k, k)))**2
            count += 1
        assert total == 1
        assert err <= 2*((sqrt(2)+2)*2**(-k))**2
        print("degree", k, "Frobenius error", sqrt(err))
    print(count, "entry checks")


if __name__ == "__main__":
    test()
