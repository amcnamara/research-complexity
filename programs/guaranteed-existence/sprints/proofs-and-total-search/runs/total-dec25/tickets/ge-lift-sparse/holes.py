"""Exact controls for the local obstruction in neighborhood.md."""

from fractions import Fraction
from itertools import product
from math import comb, prod


def falling_ratio(n, c, h):
    return prod((c - j) / (2 * n - j) for j in range(h))


def mass(n, c, h):
    return sum((-1) ** j * comb(h, j) * falling_ratio(n, c, j) for j in range(h + 1))


def report(a, b, ports, x):
    """One permanent row, targets each of degree b with terminal off.
    x lists row prefixes and the target prefixes and edges. Each target
    has one row edge at the given port. All other incident bits are free.
    """
    step = (b - 1) + b
    reads = set()

    def bit(i):
        reads.add(i)
        return x[i]

    def prefix(u, j):
        if not j:
            return 0
        if u < 0:
            return 1 if j == a else bit(j - 1)
        return 0 if j == b else bit(a - 1 + u * step + j - 1)

    def edge(u, j):
        if u < 0:
            return edge(j - 1, ports[j - 1])
        return bit(a - 1 + u * step + (b - 1) + j - 1)

    def change(u, lo, hi, initial):
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if prefix(u, mid) == initial:
                lo = mid
            else:
                hi = mid
        return hi

    u = -1
    j = change(u, 0, a, 0)
    if edge(u, j):
        u = j - 1
        j = ports[u]
        if prefix(u, j):
            j = change(u, j, b, 1)
    failure = prefix(u, j) - prefix(u, j - 1) - edge(u, j)
    assert failure != 0
    return tuple((i, x[i]) for i in sorted(reads)), (u, j)


def exhaust(a, b):
    # This permits more assignments than a complete instance would need.
    # In particular the two copies of a flag have independent prefixes.
    size = a - 1 + a * (2 * b - 1)
    max_depth = leaves = cases = 0
    for ports in product(range(1, b + 1), repeat=a):
        cells = {}
        for x in product((0, 1), repeat=size):
            cell, lbl = report(a, b, ports, x)
            old, k = cells.get(cell, (lbl, 0))
            assert old == lbl
            cells[cell] = (old, k + 1)
            cases += 1
        for cell, (_, k) in cells.items():
            assert k == 1 << (size - len(cell))
            max_depth = max(max_depth, len(cell))
        leaves = max(leaves, len(cells))
    assert max_depth <= (a - 1).bit_length() + (b - 1).bit_length() + 4
    return cases, leaves, max_depth


def numerical(r):
    n = 2**r
    d = n // 4
    q = 2 * (4 * n - 1).bit_length() + 4
    delta = Fraction(2, n**n)
    count = 0
    for i in (0, 1, n * r - 2):
        c = n + Fraction(1, 1 << (i + 1))
        for h in {0, 1, 2, d, max(0, d - q - 3)}:
            actual = mass(n, c, h)
            assert actual == falling_ratio(n, 2 * n - c, h) >= Fraction(1, 4**h)
            if h + q + 3 <= d:
                assert (1 << q) * 8 * n ** (2 * (h + q + 3)) * delta < Fraction(1, 4**h)
                count += 1
    return d, q, max(0, d - q - 2), count


if __name__ == "__main__":
    for a, b in ((1, 1), (2, 2), (3, 2), (2, 3), (4, 2), (1, 6), (5, 1)):
        print("row, target, assignments, max leaves, depth", a, b, *exhaust(a, b))
    for r in range(5, 9):
        print("r, D, q, minimum distinct flags, tests in range", r, *numerical(r))
