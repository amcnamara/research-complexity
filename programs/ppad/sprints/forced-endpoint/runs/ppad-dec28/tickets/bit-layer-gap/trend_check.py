"""Exact finite controls for the positive multiplier in trends.md."""

from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt, prod


def truncations():
    tested = 0
    for n in [1, 5, 35, 89, 128, 192, 255, 256, 257, 350]:
        d = 1+isqrt(n-1)
        denom = 1 << (d-1).bit_length()
        assert d <= denom < 2*d
        for k in range(n+1):
            target = (denom+1)**k
            value = sum(comb(k, i)*denom**(k-i) for i in range(min(8*d, k)+1))
            assert 0 <= target-value <= target*Q(3, 8)**(8*d)
            tested += 1
    return tested


def bias():
    count = 0
    for ps in product([Q(1, 4), Q(1, 2), Q(2, 3), Q(4, 5)], repeat=4):
        for z in [Q(7, 6), Q(3, 2), Q(2), Q(16)]:
            values = []
            for x in range(16):
                w = prod(p if x & (1 << i) else 1-p for i, p in enumerate(ps))
                values.append((w, z**x.bit_count()))
            ratio = sum(w*t*t for w, t in values)/sum(w*t for w, t in values)**2
            factored = prod(1+p*(1-p)*(z-1)**2/(1-p+p*z)**2 for p in ps)
            assert ratio == factored
            assert factored >= (1+Q(4, 25)*(1-1/z)**2)**len(ps)
            count += 1
    return count


def correction():
    count = 0
    for slopes in product([Q(1, 4), Q(2, 3), Q(1), Q(4, 3), Q(2)], repeat=4):
        # The slopes in this replay are exp(lambda).
        table = []
        for x in range(16):
            mult = prod(max(r, 1) if not x & (1 << i) else max(1/r, 1)
                        for i, r in enumerate(slopes))
            table.append(mult)
            trend = prod(r for i, r in enumerate(slopes) if x & (1 << i))
            assert mult >= 1 and mult*trend == prod(max(1, r) for r in slopes)
        for i in range(4):
            bit = 1 << i
            for j in range(16):
                if j & bit:
                    table[j] -= table[j ^ bit]
        assert sum(map(abs, table)) <= prod(max(r, 1/r)**2 for r in slopes)
        count += 1
    for p, r in product(range(-20, 21), range(21)):
        assert (2*p+1)*(2*r+1) == 2*(p+r+2*p*r)+1
    return count


if __name__ == "__main__":
    print("truncated totals", truncations())
    print("product laws and factors", bias(), "trend corrections", correction())
