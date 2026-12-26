"""Exact finite checks of the product strip and small alphabet estimates."""

from collections import Counter
from fractions import Fraction
from itertools import product


def distribution(size, mode):
    # Unequal factors, zeros, repeated atoms and a singleton are allowed.
    return {
        x: (1, (x + 2) % 5, (x.bit_count() + 1) ** 2, int(x == 0))[mode]
        for x in range(size)
    }


def check_rectangles(j, first, second, copies):
    size = 1 << j
    full = size - 1
    row = distribution(size, first)
    col = distribution(size, second)
    r, c = sum(row.values()), sum(col.values())
    # Integer weights of the possible unions of independent row samples.
    unions = Counter({0: 1})
    for _ in range(copies):
        more = Counter()
        for u, n in unions.items():
            for a, count in row.items():
                more[u | a] += n * count
        unions = more
    assert sum(unions.values()) == r**copies
    inside = [sum(n for a, n in row.items() if not a & ~u) for u in range(size)]
    outside = [sum(n for b, n in col.items() if not b & u) for u in range(size)]
    passes = sum(row[u] * outside[u] for u in range(size))
    common = sum(n * outside[u] for u, n in unions.items())
    assert common == sum(n * inside[full ^ b] ** copies for b, n in col.items())
    assert common * c ** (copies - 1) >= passes**copies
    gamma = Fraction(1, 4)
    bad = sum(n for u, n in unions.items() if inside[u] < gamma * r)
    assert bad <= size * (gamma * r) ** copies
    for u, n in unions.items():
        assert n <= inside[u] ** copies
        small = min((u, full ^ u), key=int.bit_count)
        assert 2 * small.bit_count() <= j
        for a, b in product(row, col):
            if (small == u and a & ~u == 0) or (small != u and b & u == 0):
                assert a & b == a & b & small


def check_slots():
    # For nonempty I, after dividing by the exact one-group acceptance
    # probability the factor is largest at the smallest failure rate.
    checked = 0
    for bits in range(1, 9):
        B = 1 << bits
        for count in range(1, B + 1):
            for q in (Fraction(1, 32 * B), Fraction(1, B)):
                factor = Fraction(count, B) * (1 - q) ** (count - 1)
                assert factor <= Fraction(128, 129)
                checked += 1
    return checked


if __name__ == "__main__":
    trials = 0
    for args in product(range(1, 6), range(4), range(4), (2, 3)):
        check_rectangles(*args)
        trials += 1
    print("union and halving checks", trials)
    print("normalized slot bounds", check_slots())
