"""Finite checks for the colour-target argument and exact cost ledger."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def predictions():
    # After fixing all other colours, each unowned slot is constant or a
    # signed copy of a coordinate of this field's owned target.
    w = 5
    templates = count = 0
    for n in range(w+1):
        for owned in combinations(range(w), n):
            other = [i for i in range(w) if i not in owned]
            choices = list(product((-1, *owned), (0, 1)))
            for reads in product(choices, repeat=len(other)):
                hist = [0]*(w-n+1)

                def encode(x):
                    return x ^ sum(((s if j == -1 else ((x >> j & 1) ^ s)) << k)
                                   for k, (j, s) in zip(other, reads))

                for x in range(1 << w):
                    z = encode(x)
                    assert encode(z) == x
                    hist[sum((z >> i) & 1 for i in other)] += 1
                    count += 1
                assert hist == [2**n * comb(w-n, j) for j in range(w-n+1)]
                templates += 1
    print('colour templates', templates, 'target words', count)


def budget():
    # Normalize counts of bits by m*w, fields and records by m.
    d = F(399999, 100000)
    high = F(402001, 100000)
    private = 2*d-high
    kept = private-(high-private)/99
    assert kept > F(39795, 10000)
    records = 5*(4-F(39795, 10000))
    assert records <= F(1025, 10000)
    selected = F(502, 100)-F(39795, 10000)+F(1, 10000)
    visible = 2*selected-1+F(1, 10000)
    assert visible <= F(1082, 1000)
    core = F(1082, 1000)
    # One port forbidden per visible field. One offset absent per .79w
    # visible private digits. Reject both-offset failures only in pairs.
    damage = F(1001, 1000)*(2*F(103, 1000)+core+core*F(50, 79))
    remain = F(1995, 1000)-damage
    assert remain > F(20, 1000)
    print('kept at least', kept, 'visible at most', visible,
          'surviving fraction of m times degree at least', remain)


if __name__ == '__main__':
    predictions()
    budget()
