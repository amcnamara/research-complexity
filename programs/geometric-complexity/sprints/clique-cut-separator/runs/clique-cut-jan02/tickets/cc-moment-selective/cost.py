"""Small exact pullback of word evaluations to the unrestricted subset table."""
from itertools import combinations, product
from functools import lru_cache
from math import comb
from fractions import Fraction as F


def pullback(r):
    # The chosen r test labels, r filler labels and two unused labels are disjoint.
    assert 2*r+2 <= 3*r
    rows, cols = range(1 << r), range(1 << r)
    bad = (2*r, 2*r+1)

    def y(i, x):
        return (x >> i) & 1

    def term(edge, x):
        i, j = edge
        a, b = y(i, x), y(j, x)
        return 2*(2-r*(a+b)+r*(r-1)*a*b)

    assert all(-term(bad, x) == -4 for x in cols)
    zero, one = 0, 0
    for a in rows:
        mask = [i for i in range(r) if y(i, a)]
        mask.extend(range(r, 2*r-len(mask)))
        assert len(mask) == r
        es = list(combinations(mask, 2))
        for x in cols:
            j = (a & x).bit_count()
            actual = sum(term(e, x) for e in es)
            assert actual == r*(r-1)*(j-1)*(j-2)
            zero += j == 0
            one += j == 1
    assert (zero, one) == (3**r, r*3**(r-1))
    return 4**r


@lru_cache(None)
def extract(n, rows, cols):
    """Return the largest shared coordinate set from the three-way recursion."""
    if not n:
        return ([0], [0]) if rows and cols else ([], [])
    k = 1 << (n-1)
    def split(a):
        return frozenset(x for x in a if x < k), frozenset(x-k for x in a if x >= k)
    a0, a1 = split(rows)
    b0, b1 = split(cols)
    x, y = extract(n-1, a0 | a1, b0)
    left = ([i if i in a0 else i+k for i in x], y)
    x, y = extract(n-1, a0, b0 | b1)
    right = (x, [i if i in b0 else i+k for i in y])
    x, y = extract(n-1, a0 & a1, b0 & b1)
    joint = (x+[i+k for i in x], y+[i+k for i in y])
    return max([left, right, joint], key=lambda pair: len(pair[0]))


def rectangles(n):
    k = 1 << n
    all_sets = [frozenset(i for i in range(k) if (a >> i) & 1) for a in range(1 << k)]
    total = 0
    for rows, cols in product(all_sets, repeat=2):
        xx, yy = extract(n, rows, cols)
        count = sum(not (x & y) for x in rows for y in cols)
        assert bool(count) == bool(xx)
        if not xx:
            continue
        m = len(xx).bit_length()-1
        assert len(xx) == len(yy) == 1 << m
        assert set(xx) <= rows and set(yy) <= cols
        for a, x in enumerate(xx):
            for b, y in enumerate(yy):
                assert (x & y).bit_count() == (a & b).bit_count()
        assert count <= sum(comb(n, d)*2**(n-d) for d in range(m+1))
        for q in [F(1, 5), F(1, 2), F(9, 10)]:
            assert count*q**m <= (2+q)**n
        total += 1
    return len(all_sets)**2, total


if __name__ == "__main__":
    print("Rectangles, positive disjoint counts", rectangles(3))
    print("Exact table entries", sum(map(pullback, range(3, 8))))
