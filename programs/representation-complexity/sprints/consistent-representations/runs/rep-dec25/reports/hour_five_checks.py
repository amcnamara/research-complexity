"""Finite controls for the unequal, overlapping checks in the fifth review."""

from collections import Counter
from itertools import combinations
from math import comb, prod


def parity(x):
    return x.bit_count() % 2


def planes():
    return {frozenset((x, x ^ u, x ^ v, x ^ u ^ v))
            for u, v in combinations(range(1, 16), 2) for x in range(16)}


def main():
    flats = planes()
    assert len(flats) == 140
    lines = list(combinations(range(16), 2))
    for line in lines:
        # TV in quarter units, by overlap of the two uniform laws.
        assert min(4 - len(p.intersection(line)) for p in flats) == 2

    # The basis in physical coordinates is (1111, 0010, 0100, 1000).
    # In this basis there are four primary types and two extra types.
    cols = [1] * 4 + [2] * 2 + [4] * 2 + [8] * 2 + [3, 6]
    r = [4, 2, 2, 2]
    n = len(cols)
    size = 1 << n
    primary = sum(r)
    labels = []
    for x in range(size):
        y = 0
        for j, col in enumerate(cols):
            if x >> j & 1:
                y ^= col
        labels.append(y)
    for a in range(0, size, 1 << primary):
        assert labels[a:a + (1 << primary)] == [
            y ^ labels[a] for y in labels[:1 << primary]]
        assert set(Counter(labels[a:a + (1 << primary)]).values()) == {64}

    # All reduced pairs of binary row functionals. Integer count tuples
    # must refine the affine event even when rows share physical sites.
    found = set()
    for a in range(1, 16):
        for b in range(1, 16):
            i, j = a & -a, b & -b
            if i >= j or a & j:
                continue
            masks = [sum(parity(row & c) << k for k, c in enumerate(cols))
                     for row in (a, b)]
            for mask, pivot in zip(masks, (i, j)):
                count = r[pivot.bit_length() - 1]
                assert count <= mask.bit_count() <= 15 * count
            cells = [set() for _ in range(4)]
            counts = Counter()
            for x, y in enumerate(labels):
                u, v = ((mask & x).bit_count() for mask in masks)
                rhs = parity(a & y) + 2 * parity(b & y)
                assert rhs == u % 2 + 2 * (v % 2)
                cells[rhs].add(y)
                counts[rhs] += 1
            assert set(counts.values()) == {size // 4}
            found.update(map(frozenset, cells))
    assert found == flats

    # Check the summed version of (A) without rounding sqrt(R - 1).
    # Integer weights are unnormalized exponentials, with interactions
    # between the fixed and free coordinates in the restriction.
    tests = 0
    for distance in (1, 3, 5):
        f = [1 << sum((x >> i & 1) * (x >> ((i + distance) % n) & 1)
                      for i in range(n)) for x in range(size)]
        for cap in (1, 8, 64, 512):
            clipped = Counter()
            for y, mass in zip(labels, f):
                clipped[y] += min(cap, mass)
            bound = (1 << (n - primary)) * 16 * cap * prod(
                comb(k, k // 2) for k in r)
            for region in [*lines, *flats, (0, 1, 2, 4, 8, 15)]:
                peak = max(len(p.intersection(region)) for p in flats)
                gap = 4 * sum(clipped[y] for y in region) - peak * sum(f)
                assert max(gap, 0) ** 2 <= (peak * bound) ** 2 * (primary - 1)
                tests += 1
    for m in range(4, 10):
        for scale in (2, 3, 10, 100):
            sizes = [scale ** 3] + [scale] * (m - 1)
            assert prod(sizes[:-2]) == scale * prod(sizes[1:])
    print(len(found), "planes,", len(lines), "lines,", tests, "clipping checks")


if __name__ == "__main__":
    main()
