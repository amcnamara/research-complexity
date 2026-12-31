"""Exact checks of transverse exposed rays and selectable signed payments."""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def bits(x):
    return x.bit_count()


def rays(d):
    n = 2**d
    bound = 1+comb(d, 2)
    checks = 0
    for x in range(n):
        for y in range(n):
            dif = comb(bits(x), 2)-comb(bits(y), 2)
            gap = bound*bits(x ^ y)
            for sign in (-1, 1):
                assert (gap+sign*dif > 0) == (x != y)
                checks += 1
    return checks


def contacts(d, ell):
    sets = [frozenset(a) for a in combinations(range(d), ell)]
    scale = Fraction(2, ell*(ell-1))
    multiplier = 2*comb(ell, 2)*scale
    count = tied = 0
    for a, x in product(sets, repeat=2):
        t = len(a & x)
        gap = (1-t)**2
        for bit in ((0, 1) if t == 0 else (0,)):
            # Endpoints with heights 0, 1, lengths 1/4 and 3/4
            first = multiplier*bit*(Fraction(3, 4)-Fraction(1, 4))
            other = multiplier*bit*(Fraction(1, 4)-Fraction(3, 4))
            assert first == bit and other == -bit
            assert gap+first+other == gap
            if t == 1:
                assert gap == first == other == 0
                tied += 1
            count += 1
    return count, tied


def patterns():
    a = list(combinations(range(8), 4))
    x = list(combinations(range(8, 16), 4))
    n = len(x)
    r = (n//2).bit_length()-1
    assert all(set(u).isdisjoint(v) for u in a for v in x)
    entries = [[int(i < 2**r and j < r and i & (1 << j) != 0
                    or i >= n//2 and i == j)
                for j in range(n)] for i in range(n)]
    assert len({tuple(row[:r]) for row in entries[:2**r]}) == 2**r
    assert all(entries[i][j] == (i == j)
               for i in range(n//2, n) for j in range(n//2, n))
    return r, n-n//2


if __name__ == "__main__":
    print(sum(rays(d) for d in range(3, 9)), "perturbed price comparisons")
    tests, hits = zip(*(contacts(d, 2) for d in range(8, 13)))
    print(sum(tests), "admissible choices,", sum(hits), "singleton contacts")
    r, t = patterns()
    print(r, "shattered columns,", t, "by", t, "identity")
