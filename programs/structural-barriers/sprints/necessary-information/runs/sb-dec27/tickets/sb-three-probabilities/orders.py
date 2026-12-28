"""Rational controls on the two count orders in size.md and ranges.md.
The first route uses conditional success on the common rank. The second uses
the support-size multiplicities of characters on the whole matrix.
"""
from fractions import Fraction as F
from functools import cache
from math import comb, factorial, prod

from discount import pair, s


@cache
def d(m, h):
    return prod(2**(m-i)-1 for i in range(h))


@cache
def rank_count(m, k, h):
    if h > min(m, k):
        return 0
    # Choose an h-space, then an onto map to it.
    spaces, rem = divmod(d(k, h), d(h, h))
    assert not rem
    return spaces * d(m, h) * 2**comb(h, 2)


@cache
def support(m, k, h):
    # Inclusion-exclusion removes the zero rows.
    return sum((-1)**(m-j)*comb(m, j)*rank_count(j, k, h) for j in range(h, m+1))


@cache
def on_rows(k, a, b, j):
    return pair(a, b, k, j)


def control(n, k):
    counts = range(k, n+1)
    c = {}
    for a in counts:
        for b in range(a, n+1):
            x = sum(comb(a, j)*comb(n-a, b-j)*on_rows(k, a, b, j)
                    for j in range(max(1, a+b-n), a+1)) / comb(n, b)
            y = sum(F(comb(a, u)*comb(b, u), comb(n, u)) *
                    sum(F(support(u, k, h), d(a, h)*d(b, h))
                        for h in range(1, min(k, u)+1))
                    for u in range(1, a+1))
            assert x == y and x >= 1/s(n, k)-1
            c[a, b] = c[b, a] = x
    assert c[n, n] == 1/s(n, k)-1
    for b in counts:
        for a in range(k, n):
            assert c[a, b] >= c[a+1, b]
            assert c[a, b]*s(a, k)/a <= 2*c[a+1, b]*s(a+1, k)/(a+1)
    return len(c)


def constants():
    for k, cap in [(6, F(7, 4)), (80, F(4, 3))]:
        x = F(127, 100*(k-1))
        excess = sum(x**i / factorial(i) for i in range(1, 5))
        assert k * (excess + x**5 / (120*(1-x/6))) < cap
    assert 3*F(7, 4) <= 80*F(66, 1000)
    assert 4 <= 26*F(154, 1000)
    for n in range(13, 101):
        for k in range(6, n-3):
            assert (F(1, k)+F(1, n-k))*F(127, 100) < F(46, 100)


if __name__ == "__main__":
    constants()
    print("ordered pairs", sum(control(n, k)
          for n in range(13, 21) for k in range(6, n-3)))
