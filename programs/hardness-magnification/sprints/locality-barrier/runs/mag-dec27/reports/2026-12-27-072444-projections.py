"""Hour four. Finite checks of projection loss and conditional independence."""
from collections import Counter
from itertools import product
from math import log2


def drop(points, i):
    return {(x[:i] + x[i+1:]) for x in points}


def loss(points, i):
    return len(points) - len(drop(points, i))


def compress(points, i):
    fibers = Counter(x[:i] + x[i+1:] for x in points)
    return {x[:i] + (j,) + x[i:] for x, size in fibers.items()
            for j in range(size)}


def test_grid(axes):
    grid = list(product(*(range(k) for k in axes)))
    n = len(axes)
    for mask in range(1 << len(grid)):
        old = {x for k, x in enumerate(grid) if (mask >> k) & 1}
        new = old
        for i in range(n):
            new = compress(new, i)
        assert len(new) == len(old)
        charge = 0.
        for i in range(n):
            assert compress(new, i) == new
            r = sum(x[i] != 0 for x in new)
            assert r == loss(new, i) >= loss(old, i)
            if r:
                charge += r / (1 + log2(r))
        assert charge <= len(old) + 1e-9
    print(axes, 1 << len(grid))


def test_overlap():
    # Two high incidence labels are fixed in all four possible ways.
    # No equality class contains both. Each remaining label is used by one test.
    classes = [[(0, 2, 3), (1, 4)], [(0, 5), (6, 7)], [(1, 8, 9)]]
    for high in product((0, 1), repeat=2):
        dist = Counter()
        for fresh in product((0, 1), repeat=8):
            x = high + fresh
            hits = tuple(all(len({x[i] for i in c}) == 1 for c in tests)
                         for tests in classes)
            dist[hits] += 1
        for outcome in product((False, True), repeat=3):
            expected = 256
            for hit, tests in zip(outcome, classes):
                f = 2**sum(len(c)-1 for c in tests)
                expected *= (1 if hit else f-1) / f
            assert dist[outcome] == expected
    # A class joining both fixed labels would fail for unequal values.
    assert not all(x[0] == x[1] for x in product((0, 1), repeat=2))
    print("overlap", 4 * 256)


if __name__ == "__main__":
    test_grid((4, 4))
    test_grid((2, 2, 3))
    test_grid((8, 2))
    test_overlap()
