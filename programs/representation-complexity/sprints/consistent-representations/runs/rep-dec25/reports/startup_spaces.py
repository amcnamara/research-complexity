"""Exact checks for the four-bit control in the opening decision."""

from fractions import Fraction as F
from itertools import product


def check():
    grid = tuple(F(i + j, 2) for i, j in product(range(2), repeat=2))
    weights = (3, -4, -4, 6)
    cells = tuple(product(range(4), repeat=2))
    test = {(i, j): weights[i] * weights[j] for i, j in cells}
    table = {}
    for i, j in cells:
        t, s = grid[i], grid[j]
        table[i, j] = 1 + t**2 + s**2 - t**2 * s**2
        assert table[i, j] == (1 + s**2) + t**2 * (1 - s**2)
        assert table[i, j] == (1 + t**2) + s**2 * (1 - t**2)
        assert 0 <= t <= 1 and 0 <= s <= 1
    assert table[0, 0] * table[3, 3] - table[0, 3] * table[3, 0] == -2
    z = sum(table.values())
    assert z == F(103, 4)
    assert (min(test.values()), max(test.values())) == (-24, 36)
    mean = sum(table[c] * test[c] for c in cells) / z
    assert mean == F(-28, 103) and -mean / 60 == F(7, 1545)

    # The signed quadratic form on the entire bilinear basis is rank one.
    basis = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for (a, b), (c, d) in product(basis, repeat=2):
        moment = sum(
            test[i, j] * grid[i] ** (a + c) * grid[j] ** (b + d)
            for i, j in cells
        )
        assert moment == 2 ** (a + b) * 2 ** (c + d)
    print("16 entries, two minimal factorizations, 16 Gram entries, TV gap", -mean / 60)


if __name__ == "__main__":
    check()
