"""Exact checks of identities in the necessary mask estimate. No lift search."""
from fractions import Fraction as F
from itertools import product


def words(n):
    return list(product((-1, 1), repeat=n))


def conditional():
    n = 0
    # Independent laws on a mask bit and a pair of binary literals.
    for denominator in range(1, 9):
        for a in range(denominator + 1):
            for x in range(denominator + 1):
                for y in range(denominator - x + 1):
                    h = a * x + (denominator - a) * y
                    bias = abs(2 * a - denominator)
                    parity = abs(2 * (x + y) - denominator)
                    assert 2 * h - denominator**2 <= bias * parity
                    n += 1
    return n


def moments():
    n = 0
    for t, m in ((1, 3), (2, 2), (2, 3)):
        pairs = list(product(range(t), range(m)))
        for coeff in product((-1, 0, 1), repeat=t * m):
            fourth = sum(sum(a * x[h] * y[k] for a, (h, k) in zip(coeff, pairs))**4
                         for x in words(t) for y in words(m))
            assert fourth <= 9 * 2**(t+m) * sum(a*a for a in coeff)**2
            n += 1
    return n


def rectangles():
    n = 0
    # All nonempty rectangles. Use integer counts before normalizing.
    for p, t, m in ((1, 1, 2), (2, 1, 1)):
        rows = list(product(range(t), range(m), words(p)))
        cols = list(product(range(p), words(t), words(m)))
        for r in range(1, 1 << len(rows)):
            rt = [row for i, row in enumerate(rows) if r >> i & 1]
            a = [sum(mask[j] for u, v, mask in rt if (h, k) == (u, v))
                 for h, k, j in product(range(t), range(m), range(p))]
            for c in range(1, 1 << len(cols)):
                ct = [col for i, col in enumerate(cols) if c >> i & 1]
                b = [sum(x[h] * y[k] for l, x, y in ct if l == j)
                     for h, k, j in product(range(t), range(m), range(p))]
                area = len(rt) * len(ct)
                hits = sum(x[h] == y[k] == -mask[j] for h, k, mask in rt for j, x, y in ct)
                bound = sum(abs(ai * bi) for ai, bi in zip(a, b))
                assert 2 * hits - area <= bound
                assert bound**2 <= sum(ai*ai for ai in a) * sum(bi*bi for bi in b)
                assert bound**2 <= area * 2**(p+t+m)
                n += 1
    return n


def clipping():
    n = 0
    for size in range(1, 5):
        for u in product((0, 1, 2, 4), repeat=size):
            for v in ((0, 1, 3, 10000), (8, 4, 2, 1)):
                vals = [[F(r*c, 5) for c in v] for r in sorted(u, reverse=True)]
                levels = sorted({0, 1} | {z for row in vals for z in row if z < 1})
                total = 0
                for lo, hi in zip(levels, levels[1:]):
                    sets = [{j for j, z in enumerate(row) if z >= hi} for row in vals]
                    assert all(a >= b for a, b in zip(sets, sets[1:]))
                    total += (hi-lo) * sum(map(len, sets))
                assert total == sum(min(1, z) for row in vals for z in row)
                n += 1
    return n


if __name__ == "__main__":
    print(conditional(), "conditional laws")
    print(moments(), "fourth moments")
    print(rectangles(), "rectangles")
    print(clipping(), "clipping checks")
