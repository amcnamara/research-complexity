"""Adverse two-site roots, random projection tails and full parity experiment."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def roots():
    # Only two unreliable devices, with d_i=n^(-4). A=n^(-8).
    m = (256*9)**2
    for exponent in (25, 35, 63, 128):
        n = 2**exponent
        d = F(1, n**4)
        u = 1-d
        def T(z):
            return 1-2*u*z+u*u*z*(n*z-1)/(n-1)
        r = 1-F(m, n)
        assert T(r) > 0 > T(1-F(1, 2*n))
        assert T(1) == d*d
        # T/(1-uz)^2 - 1 = -u^2 z(1-z)/((n-1)(1-uz)^2).
        assert 2*u*u/((n-1)*(1-u*r)) < F(1, 6)
        for k in (0, 1, n//2, n-2, n-1, n):
            assert T(F(k, n)) == (comb(n-k, 2)+d*k*(n-k)+d*d*comb(k, 2))/comb(n, 2)
    print("real poles strictly inside the unit disk in four profiles")


def projection():
    count = 0
    for n in range(2, 9):
        columns = [sum((-1)**((x&s).bit_count()) for s in range(1 << n)
                       if s.bit_count() == k) for k in range(n+1)
                   for x in range(1 << n)]
        ways = [1]+[0]*n
        for t in range(12):
            for m in range(1, n):
                untouched = sum(ways[:n-m+1])
                assert untouched <= comb(n, m)*(n-m)**t
                c = [0]*(1 << n)
                for k in range(n-m+1):
                    for x in range(1 << n):
                        c[x] += k**t*columns[(k << n)+x]
                # Common denominator 2^n n^t for the translated columns.
                assert sum(map(abs, c)) <= (1 << n)*untouched*(1+sum(comb(n, j) for j in range(m)))
                count += 1
            ways = [j*w+(ways[j-1]*(n-j+1) if j else 0) for j,w in enumerate(ways)]
            assert sum(ways) == n**(t+1)
    print(count, "projection bounds")


def parity():
    count = 0
    for n in range(2, 6):
        q = [F(i, 2*n) for i in range(n)]
        A = prod(1-2*x for x in q)
        for j in range(2):
            for y in product((0, 1), repeat=n):
                expected = (1+(-1)**(sum(y)+j)*A)/2**n
                for shift in range(n):
                    value = sum(prod(q[i] if x[i] != y[(i+shift)%n] else 1-q[i]
                                     for i in range(n)) for x in product((0, 1), repeat=n)
                                if sum(x)%2 == j) / 2**(n-1)
                    assert value == expected
                    count += 1
    print(count, "full shifted likelihoods")


if __name__ == "__main__":
    roots()
    projection()
    parity()
