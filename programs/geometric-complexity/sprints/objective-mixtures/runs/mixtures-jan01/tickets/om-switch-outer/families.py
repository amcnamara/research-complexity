"""Exact one-row estimates for families.md on the specified mask layers."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt


def layers():
    cases = 0
    for r in (4, 5, 9, 10, 16):
        t = isqrt(r)
        n = 2*r+t
        w = [0]*n
        total = 0
        for a in combinations(range(n), t):
            b = sum(i+1 for i in a)
            total += b
            for i in a:
                w[i] += b
        assert total == t*(n+1)*comb(n, t)//2
        for i in range(n):
            assert F(w[i], total) <= F(2*t, n)
            if i:
                assert w[i]-w[i-1] == comb(n-2, t-1)
            cases += 1
    return cases


def large(r):
    t = isqrt(r)
    n, k = 2*r+t, 3*r
    C = 32*comb(k, 2)*(12*r+2)**2+2
    u = t//16
    cross = F(2*t*u*(t-1), n)
    err = F(12*k+3*k*k, C)
    price = 1+F(2*t*(t-1)*comb(u, 2), n*(n-1)) + F(36+12*k+3*k*k, C)
    assert cross <= F(t, 16) and err <= F(t, 16) and price <= F(9, 8)
    assert F(3*t, 4)-cross-err > t*price/2
    assert F(comb(n-2, t-1), t*(n+1)*comb(n, t)//2) > F(6, C)
    # A fixed size within a constant factor of the layer in the proof.
    m = t*r.bit_length()
    assert 7*n//8 + u <= 15*n//16
    assert 2*m < n
    v = 15*n//16
    assert comb(n-u, m-u)*n**u <= comb(n, m)*m**u
    assert comb(v, m)*16**m <= comb(n, m)*15**m
    assert comb(7*n//8, t//2) >= t**(t//2)


if __name__ == "__main__":
    print("outside marginals", layers())
    for i in range(16, 53):
        large(i*i)
    print("37 growing layers")
