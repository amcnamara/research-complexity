"""Rational controls for the growing-block obstruction in contrast.md."""
from fractions import Fraction as F
from math import isqrt, comb


def check(n):
    assert n >= 64 and isqrt(n)**2 == n
    c = F(n-9, n+9)
    s = F(6*isqrt(n), n+9)
    assert s*s + c*c == 1
    cos2 = c*c - s*s
    assert 0 <= cos2 <= c**4
    assert c**(n//2) < F(1, 8000)
    assert c**(4*n) < F(1, 10000)
    si, co = {0: F(0)}, {0: F(1)}
    x, y = F(1), F(0)
    for j in range(1, n+1):
        x, y = c*x - s*y, s*x + c*y
        si[j], si[-j], co[j], co[-j] = y, -y, x, x
    first, second = 0, 0
    for k in range(n+1):
        # Independent direct average on the unfixed signs by their count.
        # Test every prescribed count via the sine addition rule.
        r = n-k
        sr = sum(comb(r, j)*si[2*j-r] for j in range(r+1)) / 2**r
        cr = sum(comb(r, j)*co[2*j-r] for j in range(r+1)) / 2**r
        assert sr == 0 and cr == c**r
        for fixed in range(-k, k+1, 2):
            if k <= n//2:
                assert abs(si[fixed]*cr) <= F(1, 8000)
            first += 1
        # With k erased, use the visible count to sum the tilted statistic.
        e = sum(comb(r, j) * si[2*j-r] * (1 + c**k*si[2*j-r])
                for j in range(r+1)) / 2**r
        assert e == c**k*(1-cos2**r)/2
        assert 2*e >= F(9999, 10000)*F(r, n) - 18*F(k, n)
        second += 1
    # Tilted energy, using that the imaginary part selects the odd degrees.
    weighted = 1 + sum(comb(n, j)*2**j*s**(2*j)*c**(2*(n-j))
                       for j in range(1, n+1, 2))
    assert weighted <= 1 + (1+s*s)**n
    print(f"block length={n} prescribed counts={first} erased counts={second}")


def constants():
    assert F(8001, 8000)**1000 < 2 and F(1, 250) + F(1, 1000) < F(1, 128)
    eta = F(1, 10000)
    assert ((1-2*eta)*F(9999, 10000)-36*eta)/2 > F(49, 100)
    assert F(1, 32) < F(1, 18) and F(1000**1000,999**999) < 2**12
    assert 1 - F(12,1000) - eta > F(9,10)
    # A scale at which the union estimate over all patterns is nonvacuous.
    m = 4096
    assert 2**(m//32) > 2 * 2**(2*m//128) * 2*m*m
    print("constants and finite union estimate passed")


if __name__ == "__main__":
    constants()
    for size in (64, 100, 144):
        check(size)
