"""Ordering primal, boundary pairs, and unequal-length count checks (integer/rational)."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

from source import direction


def cycles(vertices):
    """Potechin and Zhang, Theorem 32, transitivity terms only."""
    first, *middle, last = vertices
    if len(vertices) > 3:
        for term in cycles(vertices[:-1]):
            yield term | {(first, last)}
        for term in cycles(vertices[1:]):
            yield term | {(last, first)}
    for i in middle:
        rest = {(i, j) for j in middle if i != j}
        triangle = {(first, i), (i, last), (last, first)}
        yield rest | triangle
        yield rest | {(j, k) for k, j in triangle}


def ordering():
    y = direction()
    vertices = tuple(range(5))
    edges = list(combinations(vertices, 2))
    columns = [{(i, j) for j in vertices if i != j} for i in vertices]
    columns.extend(cycles(vertices))
    assert len(columns) == 27
    sums = [F(0) for _ in columns]
    for mask, weight in enumerate(y):
        graph = {
            (i, j) if (mask >> k) & 1 else (j, i) for k, (i, j) in enumerate(edges)
        }
        hits = [i for i, col in enumerate(columns) if col <= graph]
        assert len(hits) == 1
        sums[hits[0]] += weight
    assert set(sums) == {1}
    eps = F(1, 100)
    assert (27 * (1 - 16 * eps)) / (27 * 8 * F(9, 4)) == F(7, 150)
    print("Every tournament hits one column. All 27 columns saturate the signed test.")


def unequal(lengths):
    centers = [n // 2 for n in lengths]
    sizes = [range(n + 1) for n in lengths]
    weights = [[comb(n, k) for k in range(n + 1)] for n in lengths]
    n_cells = 2 ** len(lengths)
    words = 2 ** sum(lengths)
    own = prod(row[c] for row, c in zip(weights, centers))
    counts = []
    for diff in range(1, n_cells):
        vals = [i for i in range(len(lengths)) if diff & (1 << i)]
        outside = [i for i in range(len(lengths)) if i not in vals]
        size = 0
        for values in product(*sizes):
            dev = [k - c for k, c in zip(values, centers)]
            if any(dev[i] for i in outside) or len({dev[i] for i in vals}) != 1:
                continue
            parity = sum((k % 2) << i for i, k in enumerate(dev))
            assert parity in (0, diff)
            size += prod(row[k] for row, k in zip(weights, values))
        predicted = sum(
            prod(
                row[c + t] if i in vals else row[c]
                for i, (row, c) in enumerate(zip(weights, centers))
            )
            for t in range(
                -min(centers[i] for i in vals),
                1 + min(lengths[i] - centers[i] for i in vals),
            )
        )
        assert size == predicted and own <= size <= 2 * words // n_cells
        counts.append(size)
    assert counts[-1] == min(counts)
    shortest = min(lengths)
    assert F(counts[-1], own) <= F(2**shortest, comb(shortest, shortest // 2))
    return len(counts)


def balanced(profile, half):
    """Exact antipodal construction on a circle of 2*half equal arcs."""
    circle = [i for i, k in enumerate(profile) for _ in range(k)]
    assert len(circle) == 2 * half
    pairs = Counter(tuple(sorted((i, j))) for i, j in zip(circle[:half], circle[half:]))
    assert len(pairs) <= len(profile) and all(i != j for i, j in pairs)
    for i, k in enumerate(profile):
        assert sum(v for p, v in pairs.items() if i in p) == k


def boundary():
    total = 0
    for d in (2, 4, 8, 16):
        for half in range(1, 7):
            for profile in combinations_with_replacement(range(half + 1), d):
                if sum(profile) == 2 * half:
                    balanced(profile, half)
                    total += 1
    return total


if __name__ == "__main__":
    ordering()
    lengths_list = [
        lengths
        for r in range(1, 5)
        for lengths in combinations_with_replacement(range(1, 7), r)
    ]
    print(
        "length profiles",
        len(lengths_list),
        "nonempty differences",
        sum(unequal(x) for x in lengths_list),
    )
    print("balanced profiles", boundary())
