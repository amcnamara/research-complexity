"""Reproducible finite controls for log spectrum. No numerical Fourier inversion."""
from fractions import Fraction as F
from math import asin, comb, sin


def frequencies(d, root):
    # Laurent polynomial in exp(2i angle) for sin^(2j).
    coeff = {0: 1}
    tests = 0
    for j in range(1, d+1):
        coeff = {k: 2*coeff.get(k, 0)-coeff.get(k-1, 0)-coeff.get(k+1, 0)
                 for k in range(-j, j+1)}
        assert sum(coeff.values()) == 0
        for k, c in coeff.items():
            assert c == (-1 if k % 2 else 1)*comb(2*j, j+k)
            for t in range(1, root+1):
                omega = F(2*k*t, root)
                assert abs(omega) <= 2*d < 2*d+1
                tests += 1
    return tests


def phase(L):
    # Taylor series of exp(X*(asin(sqrt v)/sqrt v - 1)) in v, coefficients
    # indexed by powers of X. Degree bound ensures only finite Fourier jets enter.
    H = [F(comb(2*j, j), 4**j*(2*j+1)) for j in range(L+1)]
    coeff = [[F(1)]]
    for j in range(1, L+1):
        row = [F(0)]*(j+1)
        for k in range(1, j+1):
            for a, b in enumerate(coeff[j-k]):
                row[a+1] += k*H[k]*b/j
        assert row[0] == 0 and row[1] == H[j] and row[-1] == coeff[-1][-1]/(6*j)
        assert max(a+2*j for a, b in enumerate(row) if b) <= 3*j
        coeff.append(row)
    return L


def correction(R):
    # Two compact bumps with distinct second moments U,V. Surrogate rational
    # common tail and signed tail sizes check the correction linear system.
    U, V = F(9, 4), F(25, 4)
    def solve(mass, second):
        b = (second-U*mass)/(V-U)
        a = mass-b
        assert a+b == mass and U*a+V*b == second
        return a, b
    eps = F(1, R**12)
    plus, minus = [solve(F(1, R**3)+s*eps, F(1, R)-s*eps) for s in (-1, 1)]
    assert max(abs(x) for x in plus+minus) <= F(1, R)
    assert max(abs(x-y) for x, y in zip(plus, minus)) <= 4*eps


def exponents(A):
    d = 8*(A+4)
    assert 1-F(7*(d+1), 16) < -A
    assert 2-F(d+1, 8) < -A
    # Rational exponent tests for design, Bernstein error and short times.
    r, degree = F(1, 32), F(1, 5)
    assert 3*r+3*degree < 1 and 2*r < degree/2 and r < degree
    assert F(1, 2)+2*r-1 == -F(7, 16)
    return d


def variance(root):
    # Actual principal angle, at upper and lower endpoints of the variance band.
    tests = 0
    for t in range(1, root+1):
        for x in [.25, .375, .5]:
            q = sin(t*asin(x/root))**2
            assert q*(1-q) >= .02*(t/root)**2
            tests += 1
    return tests


if __name__ == "__main__":
    print("frequencies", sum(frequencies(exponents(A), 17) for A in (0, 2, 5)))
    print("phase jets", phase(18))
    for i in range(2, 67):
        correction(2**i)
    print("65 paired moment corrections")
    print("variance probes", sum(variance(root) for root in (2, 17, 64, 256, 1024)))
