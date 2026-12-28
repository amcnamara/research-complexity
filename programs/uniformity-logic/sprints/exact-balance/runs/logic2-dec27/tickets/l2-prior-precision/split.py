"""Exact four-name vote control for the split comparison in sources.md."""
from fractions import Fraction
from itertools import product


def delete(table, i):
    smaller = {}
    for a, p in table.items():
        key = a[:i] + a[i + 1:]
        smaller[key] = smaller.get(key, 0) + p
    return smaller


def check(n, sign):
    # The first two positions have signs -1, +1, which cancel in the sum.
    size = n - 2
    w = Fraction(size - 4, size - 1)
    law = {a: w / 4 if sum(a) == 2 * sign else (1 - w) / 6 if sum(a) == 0 else 0
           for a in product((-1, 1), repeat=4)}
    assert min(law.values()) >= 0 and sum(law.values()) == 1
    # Restrictions depend only on the number of remaining free positions.
    for length in range(4, 0, -1):
        smaller = delete(law, 0)
        assert all(delete(law, i) == smaller for i in range(length))
        if length == 2:
            diag = size
            pair = sum(x * y * p for (x, y), p in law.items())
            square = diag + size * (size - 1) * pair
        if length == 1:
            mean = size * sum(x * p for (x,), p in law.items())
        law = smaller
    assert law == {(): 1}
    assert square == 0 and mean == sign * size * w / 2
    assert sign * (square + mean) > 0
    print(n, sign, "g", mean, "Q", square, "P", square + mean)


if __name__ == "__main__":
    for order in (18, 50, 98):
        for direction in (-1, 1):
            check(order, direction)
