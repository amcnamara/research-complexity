"""Finite controls for the nonlinear comparison argument. No numerical proof."""
from fractions import Fraction as F
from itertools import product
from math import exp, sqrt, sin, fsum, pi


def test_lift():
    cases = 0
    for a in [(2, 2), (1, 2, 3), (0, -1, 2, 2), (5, -7, 10),
              (F(1, 2), F(1, 2)+F(1, 2**120), 3)]:
        d = len(a)
        for x in product([-1, 0, F(1, 3), F(2, 7)], repeat=d):
            u = -sum(b*y for b, y in zip(a, x))
            for i, b in enumerate(a):
                assert u+b*(sum(x)+2) == sum((b-a[j])*x[j] for j in range(d) if i != j)+2*b
                cases += 1
    return cases


def jet_coefficients(points):
    # Tiny analytic residual with arbitrary finite number of nearly equal queries.
    # e/z^2 corresponds to an already saturated high-frequency packet.
    e = F(1, 2**32)
    y = [e/x**2 for x in points]
    a = [F(0)]*len(points)
    b = [F(1)]
    for i, x in enumerate(points):
        for j, v in enumerate(b):
            a[j] += v*y[0]
        y = [(z-w)/(points[j+i+1]-points[j]) for j, (w, z) in enumerate(zip(y,y[1:]))]
        b = [u-x*v for u, v in zip([0]+b, b+[0])]
    assert sum(map(abs, a)) <= e*sum((i+1)*3**i for i in range(len(a)))
    for x in points:
        assert sum(v*x**j for j, v in enumerate(a)) == e/x**2
    return len(a)


def test_jets():
    return sum(jet_coefficients([1+F(i, 2**k) for i in range(d)])
               for k in [6, 32, 64, 120] for d in range(1, 10))


def test_scales():
    c = 0
    for u, m, k, lo, hi in product([F(1, 5), F(1, 4)], range(2, 11), range(10),
                                  [F(4, 5), F(1)], [0, F(1, 32)]):
        if k >= m:
            continue
        w = F(1, 4*m)
        rest = F(2, 3)
        val = u*lo+(1-u-w*m)*hi+w*(k+rest)
        assert val == hi+(u+k*w)*(lo-hi)+w*(rest+k*(1-lo)-(m-k)*hi)
        c += 1
    # Riemann control for the physical normalized plateau. Use a Gaussian
    # Schwartz profile instead of the sharp compact Fourier cutoff here.
    # Fourier transform -2*z^2 exp(-z^2) under cos(2zx).
    dx = 1/4000
    x = [(i+.5)*dx for i in range(32000)]
    f = [(4*y*y-2)*exp(-y*y)/sqrt(pi) for y in x]
    assert abs(fsum(y*y*v*dx for y, v in zip(x, f))-1) < 1.e-12
    for z in [.01, .1, 1, 2, 4, 30]:
        measured = fsum((sin(y*z)/z)**2*v*dx for y, v in zip(x, f))
        assert abs(measured-exp(-z*z)) < 1.e-12
        c += 1
    return c


def test_rounding():
    checks = 0
    for n in [3, 10, 100, 1000]:
        for t in [1, 7, 20, 51, 257]:
            # Uniform measure of noninteger mass on [0,1].
            mass = n+.25
            measured = sum(sin(t*i/mass)**2 for i in range(n))
            continuous = mass*(.5-sin(2*t)/(4*t))
            assert abs(measured-continuous) <= 1+t
            assert sum((i/mass)**2 for i in range(n)) <= mass/3
            checks += 1
    return checks


if __name__ == "__main__":
    print("omitted coordinate checks", test_lift())
    print("close jet checks", test_jets())
    print("scale and Fourier controls", test_scales())
    print("rounding tests", test_rounding())
