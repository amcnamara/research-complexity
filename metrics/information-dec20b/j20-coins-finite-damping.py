"""Exact interpolation, mass normalization and high-precision alignment controls."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import comb, lcm

getcontext().prec = 160
getcontext().Emin = -999999999


def product(a, b):
    out = [F(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def interpolate(x, f):
    # Newton form, using differences even on nearly coincident nodes.
    y = [f(a) for a in x]
    basis, answer = [F(1)], [F(0)]*len(x)
    for k in range(len(x)):
        for i, b in enumerate(basis):
            answer[i] += y[0]*b
        y = [(b-a)/(x[i+k+1]-x[i]) for i, (a, b) in enumerate(zip(y, y[1:]))]
        basis = product(basis, [-x[k], 1])
    return answer


def endpoint():
    # Smooth proxy with same endpoint constraints, evaluated at a fixed degree.
    # Bernstein y-coefficients cancel at 1, even on a coalescing damping grid.
    cases = 0
    degree = 7
    for bits in [6, 12, 60, 120]:
        for k in range(1, 9):
            x = [F(1, 2)+F(i, 2**bits) for i in range(k)]
            def term(i, v):
                y = F(i, degree)
                return (y + y*(1-y)*v**2)/(4*v**2)
            samples = [interpolate(x, lambda v: term(i, v)) for i in range(degree+1)]
            powers = [[sum(comb(degree, j)*comb(j, i)*(-1)**(j-i)*samples[i][d]
                           for i in range(j+1)) for d in range(k)] for j in range(degree+1)]
            assert not any(powers[0])
            assert max(abs(c) for row in powers for c in row) < 10**10
            for v in x:
                assert sum(c*v**(d+1) for row in powers for d, c in enumerate(row)) == 1/(4*v)
                cases += 1
    return cases


def alignment():
    total = 0
    for r in [F(1, 32), F(1, 2**20), F(1, 2**50)]:
        for v in [F(1, 2), F(3, 5), F(1)]:
            a = (1-r*v)/(1-2*r*v)
            for j in range(1, 25):
                extracted = sum(comb(j, i)*(-1)**(j-i)*a**(i+1) for i in range(j+1))
                assert extracted == (r*v)**j * a/(1-2*r*v)**j
                total += 1
    return total


def transients():
    checks = 0
    for k in [1, 2, 3]:
        length = lcm(*range(1, 2*k+2))
        n = 10**15
        for v in [D('.5'), D('.5')+D(2)**-120, D(1)]:
            for r in [D(1)/n, D('1e-9'), D('1e-8')]:
                g = 1/v
                a = (1-r*v)/(1-2*r*v)
                for t0 in [10**5, 10**9, n]:
                    t = t0//length*length
                    def z(power):
                        assert t % power == 0
                        time = D(t//power)
                        return (a*(-time*r).exp() - (a-1)*(-time*(g-r)).exp())**power
                    for j in range(1, 2*k+1):
                        aligned = sum(comb(j, i)*(-1)**(j-i)*z(i+1) for i in range(j+1))
                        target = a*(a-1)**j * (-t*r).exp()
                        assert abs(aligned-target) < D('1e-145')
                        val = (t**(j-1))*aligned
                        proxy = r*v**j*(r*t)**(j-1)*(-t*r).exp()
                        assert abs(val-proxy) < 1000*r*r
                        checks += 1
    return checks


if __name__ == "__main__":
    print("exact endpoints", endpoint())
    print("exact amplitude polynomials", alignment())
    print("numerical aligned full powers", transients())
