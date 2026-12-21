"""Envelope and phase controls for the geometric log grid."""
from fractions import Fraction as F
from math import comb, exp, floor, log, pi


def monomial(j):
    # sin^(2j)(u) = sum c_l (1-cos(2 l u)).
    coeff = [F(2*(-1)**(l+1)*comb(2*j, j-l), 4**j)
             for l in range(1, j+1)]
    assert sum(coeff) == F(comb(2*j, j), 4**j)
    # The quadratic coefficient determines sum of sinc weights.
    assert sum(c*2*l*l for l, c in enumerate(coeff, 1)) == int(j == 1)
    for k in range(2, j+1):
        lhs = sum(c*l**(2*k) for l, c in enumerate(coeff, 1))
        assert (lhs != 0) == (k == j)


def ln_lower(x):
    z = (x-1)/(x+1)
    return 2*(z+z**3/3+z**5/5)


def separation():
    assert 2*ln_lower(F(297, 200)) > F(77, 100)
    assert 2*ln_lower(F(200, 101)) > 1
    assert 2*max(F(100, 99)-1, F(101, 100)-1) < F(3, 100)
    assert F(5, 8)/4 + F(3, 8)*F(9, 4) == 1
    assert 201*(F(2, 1024)+F(3, 4096)) < 1


def grid(n):
    h = 1/200
    r = exp(h/2)
    b0 = log(n)/2-2*log(2)
    j = 0
    scales = []
    while b0+j*h < log(n)+8:
        j += 1
        scales.append(exp(-(b0+j*h)/2))
    for ell in [1, 17, 401]:
        a = pi*ell/128
        times = [floor(a/s+.5) for s in scales]
        assert min(times) >= 1
        assert sum(times) <= 2*a/scales[-1]/(1-1/r)
        assert sum(1/t for t in times) <= 2*scales[0]/a/(1-1/r)
    # Worst per-mode clipping loss, up to n modes.
    v = scales[-1]**2/exp(1)
    assert n*v*log(scales[-1]**2/v) <= exp(-9)*(1+1e-12)
    return j


if __name__ == "__main__":
    for j in range(1, 41):
        monomial(j)
    separation()
    print("40 Fourier monomials, exact separation and envelope")
    print("threshold counts", [grid(2**p) for p in (32, 48, 80, 144)])
