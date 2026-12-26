"""Exact promise identities by row multisets. No linear optimization."""

from fractions import Fraction as F
from functools import cache, reduce
from itertools import combinations_with_replacement
from math import comb, factorial, prod
from operator import or_


def split(mark, n):
    full = (1 << n)-1
    value = 0
    for side in range(1 << n):
        # The actual four literal cubes on this row.
        value += 1 - (side & mark == 0) - ((side ^ full) & mark == 0) + (mark == 0)
    return F(2*value, 1 << n)


def rows(n):
    for mark in range(1 << n):
        r = mark.bit_count()
        if r <= 2:
            assert split(mark, n) == max(0, r-1)
        # Compare both row polynomials after clearing the denominator x.
        for a in range(1, n+3):
            x = F(a, n+2)
            avoid = sum((1-x)**s.bit_count()*x**(n-s.bit_count())
                        for s in range(1 << n) if not s & mark)
            assert avoid == x**r
            assert avoid-1+(1-x)*bool(mark) == x*(x**max(0, r-1)-1)


@cache
def multiplier(n, z, e, level):
    # Signed expansion by empty masks and subsets of the actual doubles.
    return sum(F((-1)**(j+h)*comb(e, j)*comb(z, h), n*comb(n+j+h, n))
               for j in range(min(level, e)+1) for h in range(z+1))


@cache
def orbits(n, k):
    def copies(w):
        return factorial(k)//prod(factorial(w.count(x)) for x in set(w))
    return [(w, copies(w)) for w in combinations_with_replacement(range(1 << n), k)
            if all(x.bit_count() <= 2 for x in w)]


def boards(n):
    m = 2*n
    two = single = total = tested = 0
    row_price = [split(x, n) for x in range(1 << n)]
    for k in range(m+1):
        counted = 0
        for good in combinations_with_replacement(range(1 << n), m-k):
            copies = factorial(m-k)//prod(factorial(good.count(x)) for x in set(good))
            for plain, freq in orbits(n, k):
                w = good + plain
                z = n-reduce(or_, w, 0).bit_count()
                # Sum first-mark counts on all holes and functional rows only.
                excess = sum(max(0, sum((r >> j) & 1 for r in w)-1) for j in range(n))
                B = excess + w.count(0) - sum(max(r.bit_count()-1, 0) for r in good)
                e = sum(row_price[x] for x in plain)
                assert e == int(e)
                e = int(e)
                assert B*multiplier(n, z, e, e) == 1
                residual = 1-B*multiplier(n, z, e, 1)
                assert residual == F(e*(e-1), (n+z)*(n+z+1))
                counted += copies*freq
                tested += 1
                if e <= 1:
                    single += copies*freq
                if e == 2:
                    assert residual > 0
                    two += copies*freq
        assert counted == (2**n)**(m-k)*(1+n+comb(n, 2))**k
        total += counted
    print(f"n={n} orbits={tested} boards with designated cut={total} "
          f"level one valid={single} two doubles={two}")


if __name__ == "__main__":
    for n in range(2, 7):
        rows(n)
    for n in (2, 3):
        boards(n)
