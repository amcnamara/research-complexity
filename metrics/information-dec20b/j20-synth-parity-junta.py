"""Exact cell averages and positive pinning for a two-query tree."""
from collections import defaultdict
from fractions import Fraction as F


def check(n):
    words = range(1 << n)
    density, projected, mixture = {}, {}, defaultdict(F)
    cells = defaultdict(list)
    raw = F()
    for x in words:
        j = 1 + (x & 1)
        read = (x >> j) & 1
        sign = (-1)**read
        f = F(7*sign + (-1)**(x >> (n-1)), 8)
        parity = (-1)**x.bit_count()
        density[x] = 1 + parity*f/2
        # Deliberate overshoot beyond the permitted density interval.
        g = F(17*sign, 16)
        raw += (f-g)**2 / (1 << n)
        cells[j, read, x.bit_count()].append(x)
    assert raw <= F(1, 16)
    for (j, read, h), cell in cells.items():
        total = sum(density[x] for x in cell)
        avg = total/len(cell)
        assert F(1, 2) <= avg <= F(3, 2)
        for x in cell:
            projected[x] = avg
        def cost(x):
            return ((x & 1) != j-1) + (((x >> j) & 1) != read) + (x.bit_count()-h)**2
        weights = [F(1, 1 << ((n+4)*cost(x))) for x in words]
        z = sum(weights)
        assert z-len(cell) <= F(1, 16)
        for x in words:
            mixture[x] += total * weights[x]/z
    assert sum(mixture.values()) == sum(density.values()) == 1 << n
    assert all(mixture[x] > 0 for x in words)
    assert 4*sum((density[x]-projected[x])**2 for x in words) <= raw*(1 << n)
    assert sum(abs(density[x]-mixture[x]) for x in words) <= (1 << n)//4
    print(n, len(cells), 'cells')


if __name__ == '__main__':
    for size in range(4, 9):
        check(size)
