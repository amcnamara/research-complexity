"""Exact tests of the residual comparison. No fitting, sampling or external data."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def balance():
    checks = 0
    for x, y, z in product((-90, -3, 0, 1, 20, 85), repeat=3):
        # Log base two. z is the reference residual increment.
        r = F(2)**(x+z)
        s = F(2)**(y-z)
        p0 = 1/(1+r*s)
        p1 = 1-p0
        assert p0*s/(1+s)*r/(1+r) == p1/(1+s)/(1+r)
        checks += 1
    print(f"{checks} bounded edge identities")


def example():
    n = 10
    d = 5
    def weight(t):
        return F(3, 2) if t == (1, 0, 0, 0, 0) else (
            F(1, 2) if t == (0, 1, 0, 0, 0) else F(1))
    blocks = list(product((0, 1), repeat=d))
    for s in range(d+1):
        assert sum(weight(x) for x in blocks if sum(x) == s) == comb(d, s)
    odds = prod(weight(t)**((-1)**(d-sum(t))) for t in blocks)
    assert odds == F(3, 4)
    values = set()
    hist = defaultdict(F)
    bin_sums = defaultdict(int)
    for x, y in product(blocks, repeat=2):
        s = sum(x+y)
        offset = sum(v*F(1, 2**i) for i, v in enumerate(x+y, 1))
        theta = s+offset
        assert s <= theta < s+1
        hist[s] += weight(x)*weight(y)
        values.add(theta)
        bin_sums[int(theta*4)] += 1
    assert len(values) == 2**n
    assert list(sorted(hist.items())) == [(s, comb(n, s)) for s in range(n+1)]
    assert len(bin_sums) <= 4*(n+1)
    print(f"{len(values)} distinct weighted sums in {len(bin_sums)} coarse cells")


def activation():
    # An uncomputed common offset can be arbitrarily large. A nonzero
    # correction between contexts still has to match both odds ratios.
    checks = 0
    for d in (3, 4, 5):
        for exponent in (-500, 0, 500):
            weight = F(2)**exponent
            contexts = list(product((0, 1), repeat=d-1))
            target = {y: F(2)**(sum(y)+3*prod(y)) for y in contexts}
            a, b = weight/(1+weight), 1/(1+weight)
            values = []
            coarse = []
            for y in contexts:
                raw = weight*target[y]
                p0, p1 = 1/(1+raw), raw/(1+raw)
                correction = target[y]/(1+target[y])
                assert correction*p0*a == (1-correction)*p1*b
                sign = (-1)**(d-1-sum(y))
                values.append(target[y]**sign)
                coarse.append((p1/p0)**sign)
                checks += 1
            assert prod(values) == prod(coarse) == 8
    print(f"{checks} context balances including extreme offsets")


if __name__ == "__main__":
    balance()
    example()
    activation()
