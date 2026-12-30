"""Exact checks for the changed-line corner table and polynomial factors."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import ceil


def chebyshev(k, x):
    a, b = 1, x
    for _ in range(1, k):
        a, b = b, 2*x*b-a
    return b


@lru_cache(None)
def factor(k, s, h):
    assert 1 <= s <= k*k+1 and 0 <= h <= s
    if s == 1:
        return 1-h
    num = 1+chebyshev(k, F(s+1-2*h, s-1))
    den = 1+chebyshev(k, F(s+1, s-1))
    assert den >= 4
    f = num / den
    assert f == 1 if h == 0 else 0 <= f <= F(1, 2)
    return f


def table(k, m):
    bits = list(product((0, 1), repeat=m))
    width = k*k+1
    groups = [range(a, min(a+width, m)) for a in range(0, m, width)]
    assert len(groups) == ceil(m/width)
    for z in bits:
        # Missing bits z. A cancelling sign costs z and a reversed sign
        # costs 2-z. A single factor is shared across each group.
        out = []
        for block in groups:
            f = factor(k, len(block), sum(z[b] for b in block))
            for b in block:
                r = 2*(1-f)-z[b]
                assert r >= 0
                assert sum(z) or (r == 0 and f == 1)
                out.append((z[b], 2*f+r))
        for R in bits:
            got = sum(row[flip] for row, flip in zip(out, R))
            need = m+sum((2*t-1)*(1-w) for w, t in zip(z, R))
            assert got == need
            assert (need == 0) == (not any(z) and not any(R))
    return len(bits)**2


def differences():
    n = 0
    for k in range(1, 11):
        for s in range(1, k*k+2):
            values = [factor(k, s, h) for h in range(s+1)]
            n += len(values)
            for _ in range(k+1):
                values = [b-a for a, b in zip(values, values[1:])]
            assert all(x == 0 for x in values)
    return n


if __name__ == "__main__":
    print("block values", differences())
    print("corner/word pairs", sum(table(k, m) for k in range(1, 5)
                                   for m in range(1, 9)))
