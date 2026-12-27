"""Finite controls for nested support, thinning and the truncated tail."""
from fractions import Fraction as F
from math import comb
from random import Random


def subsets(x):
    y = x
    while y:
        yield y
        y = (y-1) & x
    yield 0


def nested():
    rng = Random(181)
    checks = 0
    for width in (1, 2, 3):
        for _ in range(100):
            # A single bit per position. Every chosen mask is itself a row.
            rows = [rng.randrange(1, 1 << 10) for i in range(5)]
            closures = {}
            for indices in range(1 << len(rows)):
                span = {0}
                for i, row in enumerate(rows):
                    if (indices >> i) & 1:
                        span |= {x ^ row for x in span}
                for pick in (min, max):
                    deleted = 0
                    while True:
                        short = [x & ~deleted for x in span
                                 if 1 <= (x & ~deleted).bit_count() <= width]
                        if not short:
                            break
                        deleted |= pick(short)
                    assert deleted.bit_count() <= width * indices.bit_count()
                    assert deleted == closures.setdefault(indices, deleted)
                for sub in subsets(indices):
                    assert closures[sub] & ~deleted == 0
                    checks += 1
    print("nested closure comparisons", checks)


def transform():
    n = 3
    count = 0
    for truth in range(1 << (1 << n)):
        def f(i):
            return (truth >> i) & 1
        coeff = [sum((-1)**((t ^ y).bit_count()) * f(y) for y in subsets(t))
                 for t in range(1 << n)]
        assert all(abs(c) <= 2**t.bit_count() for t, c in enumerate(coeff))
        for z in (F(0), F(1, 8), F(2, 3), F(1), 0.25+0.125j):
            for x in range(1 << n):
                raw = sum(f(y) * z**y.bit_count() * (1-z)**(x ^ y).bit_count()
                          for y in subsets(x))
                direct = sum(coeff[t] * z**t.bit_count() for t in subsets(x))
                # The only complex case uses exactly representable dyadic parts.
                assert raw == direct
                if z == 1:
                    assert raw == f(x)
                count += 1
    print("thinning identities", count)


def tails():
    count = 0
    for theta in (F(1), F(1, 2), F(1, 5), F(1, 32)):
        for k in range(1, 17):
            previous = ((1+theta/2)/(1+theta))**k
            for s in range(k, 65):
                weights = [comb(s, j)*theta**j for j in range(k+1)]
                ratio = sum(c/2**j for j, c in enumerate(weights))/sum(weights)
                assert ratio <= previous
                previous = ratio
                # Ordered subset pairs, with possible overlap.
                pairs = sum(comb(s, j) for j in range(k+1))**2
                assert pairs <= sum(comb(s, j)*3**j for j in range(2*k+1))
                assert pairs <= (3/theta)**(2*k)*sum(
                    comb(s, j)*theta**j for j in range(2*k+1))
                count += 1
    print("tail and subset bounds", count)


if __name__ == "__main__":
    nested()
    transform()
    tails()
