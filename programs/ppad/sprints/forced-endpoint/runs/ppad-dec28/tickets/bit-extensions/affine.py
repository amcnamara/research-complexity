"""Finite checks for square interpolation and the block cutoff of parity masks."""
from fractions import Fraction as F
from math import factorial, prod


def grid():
    for h in (10, 20, 80):
        for t in (F(1, 2), F(1, 4), F(1, 128)):
            nodes = [i*i for i in range(h+1)]
            w = [prod((-t-b)/(a-b) for b in nodes if a != b) for a in nodes]
            assert w[0] == prod(1+t/a for a in nodes[1:])
            for j in range(1, h+1):
                ratio = F(2*factorial(h)**2, factorial(h-j)*factorial(h+j))
                assert abs(w[j]/w[0]) == t/(j*j+t)*ratio
            assert sum(map(abs, w)) <= w[0]*(1+4*t)
            assert all(sum(c*a**d for c, a in zip(w, nodes)) == (-t)**d
                       for d in range(h+1))
    print('square grids verified at degrees 10, 20, 80 and three displacements')


def blocks(u):
    return sum(1 << i for i in range(5) if (u >> (2*i)) & 3)


def pair(i):
    return 3 << (2*i)


def sign(mask, x):
    return 1 - 2*((mask & x).bit_count() % 2)


def density(x, inside):
    # Fourier truncation of (1-chi_2)(1+chi_0-chi_3-chi_4) on raw parities.
    total = 0
    for a, sa in ((0, 1), (pair(2), -1)):
        for b, sb in ((0, 1), (pair(0), 1), (pair(3), -1), (pair(4), -1)):
            if (blocks(a ^ b) & ~inside).bit_count() <= 1:
                total += sa*sb*sign(a ^ b, x)
    return total


def masks():
    # Test all lifted cubes containing either preimage of a z_2=0 violation.
    # The remaining four pairs can each be partly or fully read in either sign.
    short = pair(0)
    long = 1 ^ pair(2) ^ pair(3) ^ pair(4)
    words = (0, short, long, long ^ short)
    inside = 0
    for u in words:
        if (blocks(u) & ~inside).bit_count() <= 2:
            inside |= blocks(u)
    assert inside == 1
    assert all((blocks(u) & ~inside).bit_count() in (0, 3) for u in words)
    full = range(1 << 10)
    assert all(density(x, 31) == 0 for x in full if sign(pair(2), x) == 1)
    weights = [density(x, inside) for x in full]
    assert sum(weights) == 1024 and min(weights) < 0
    naive = F(sum(density(x, 0)*sign(short, x) for x in full if not x & pair(2)), 1024)
    assert naive == F(1, 4)
    sums = [[w*sign(u, x) for x, w in enumerate(weights)] for u in words]
    counts = [0, 0]
    peak = F(0)
    for fixed in range(1024):
        if fixed & pair(2) != pair(2):
            continue
        s = (blocks(fixed) & ~inside).bit_count()
        cells = [[0]*1024 for _ in words]
        for j, row in enumerate(sums):
            for x, value in enumerate(row):
                if sign(pair(2), x) == 1:
                    cells[j][x & fixed] += value
        for mask in range(1024):
            if mask & ~fixed or sign(pair(2), mask) != 1:
                continue
            counts[int(s > 1)] += 1
            for row in cells:
                v = abs(row[mask])
                if s <= 1:
                    assert v == 0
                else:
                    assert v << s <= 1024
                    peak = max(peak, F(v << s, 1024))
    assert sum(counts) == 2*3**8
    print('narrow and wide cubes', counts, 'characters', len(words),
          'wide scaled peak', peak, 'naive short test', naive)


if __name__ == '__main__':
    grid()
    masks()
