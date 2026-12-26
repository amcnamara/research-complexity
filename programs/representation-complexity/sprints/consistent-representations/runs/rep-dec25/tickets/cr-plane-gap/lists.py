"""Exact small finite quadratic mixtures for the witness and equation controls."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, prod


def pair(a, b):
    rows = [v for v in range(1, 8) if (v & (a ^ b)).bit_count() % 2 == 0]
    assert len(rows) == 3
    return (a, b), tuple(rows[:2])


def compare(n, profile, pieces):
    """Use one paid index per group and count tuple. No count tail is omitted."""
    counts = tuple(product(range(n+1), repeat=3))
    mult = {x: prod(comb(n, i) for i in x) for x in counts}
    label = {x: sum((i % 2) << j for j, i in enumerate(x)) for x in counts}
    target = {x: Fraction(profile[label[x]], sum(profile) * 2**(3*n-3)) for x in counts}
    ideal = dict.fromkeys(counts, Fraction())
    finite = ideal.copy()
    total = Fraction()
    paid = 0
    for support, rows in pieces:
        values = {x: tuple(sum(c for j, c in enumerate(x) if r & (1 << j))
                           for r in rows) for x in counts}
        fibers = Counter()
        for x in counts:
            fibers[values[x]] += mult[x]
        selected = {values[x] for x in counts if label[x] in support}
        assert all((values[x] in selected) == (label[x] in support) for x in counts)
        denom = sum(fibers[t] for t in selected)*len(pieces)
        exact = {u: Fraction() for u in fibers}
        approx = exact.copy()
        for t in selected:
            alpha = Fraction(fibers[t], denom)
            total += alpha
            paid += 1
            exact[t] += alpha/fibers[t]
            # Strength (3n+9) log 2, with one common scaling per label.
            dist = {u: sum((i-j)**2 for i, j in zip(t, u)) for u in fibers}
            peak = max(dist.values())
            raw = {u: 1 << ((3*n+9)*(peak-v)) for u, v in dist.items()}
            norm = sum(raw[u]*fibers[u] for u in fibers)
            for u in fibers:
                approx[u] += alpha*raw[u]/norm
        for x in counts:
            ideal[x] += exact[values[x]]
            finite[x] += approx[values[x]]
    assert total == 1 and ideal == target
    assert sum(mult[x]*finite[x] for x in counts) == 1
    tv = sum(mult[x]*abs(target[x]-finite[x]) for x in counts)/2
    assert tv <= Fraction(1, 512) < Fraction(1, 100)
    return paid


if __name__ == "__main__":
    groups = tuple(pair(a, b) for a, b in zip((1, 1, 2, 2, 3), (3, 4, 5, 6, 7)))
    for n in range(1, 6):
        witness = compare(n, (0, 2, 2, 2, 1, 1, 1, 1), groups)
        redundant = compare(n, (1, 0, 0, 0, 0, 0, 0, 1), (((0, 7), (6, 3)),))
        independent = compare(n, (1, 0, 0, 0, 0, 0, 0, 0), (((0,), (6, 3, 7)),))
        print("n", n, "paid lengths", witness, redundant, independent, "TV <= 1/512")
