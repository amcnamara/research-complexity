"""Exact empty-row charges for two integral expansions. Ratios printed as decimals."""

from fractions import Fraction as F
from math import comb, erf, exp, isqrt, pi, sqrt


def integral(n, b, R=0):
    # (1-v)^(n-1) times sum_j binom(b,j) c^j v^j (1+v)^(n-2j).
    # R=0 denotes the upper integral.
    c = F(4) - (F(8, R) if R else 0)
    coefficients = [0]*(n+1)
    for j in range(b+1):
        base = comb(b, j) * c**j
        binom = 1
        for k in range(n-2*j+1):
            coefficients[k+j] += base*binom
            binom = binom*(n-2*j-k)//(k+1)
    beta = F(1, n)
    total = 0
    for i, a in enumerate(coefficients):
        total += beta*a
        beta *= F(i+1, n+i+1)
    return 2*n*total


def alternate(n, b, R):
    # Direct termwise integral in x, using x^2 + lambda*(1-x).
    lam = F(8*(R-1), R)
    coefs = [F(1)]
    for factor in [(2, -1)]*(n-2*b)+[(lam, -lam, 1)]*b:
        out = [F(0)]*(len(coefs)+len(factor)-1)
        for i, a in enumerate(coefs):
            for j, z in enumerate(factor):
                out[i+j] += a*z
        coefs = out
    return 2*n*sum(a/(n+i) for i, a in enumerate(coefs))


if __name__ == "__main__":
    cases = 0
    for n in range(2, 22, 2):
        for b in range(n//2):
            R = (n+2*b-2)//b if b else 4
            assert R >= 4 and 2*n-1-b*R >= n-2*b+1
            lo = integral(n, b, R)
            assert lo == alternate(n, b, R)
            assert integral(n, b, 4) <= lo <= integral(n, b)
            cases += 1
    print("Exact integrals in both variables", cases)
    for n in (64, 256, 1024):
        b = isqrt(n)//2
        R = (n+2*b-2)//b
        asymptotic = sqrt(pi*n)*exp(4*b*b/n)*(1+erf(2*b/sqrt(n)))
        lo, hi = integral(n, b, R), integral(n, b)
        print(f"n={n} b={b} R={R} lower/upper={float(lo/hi):.8f} "
              f"upper/asymptotic={float(hi)/asymptotic:.8f}")
