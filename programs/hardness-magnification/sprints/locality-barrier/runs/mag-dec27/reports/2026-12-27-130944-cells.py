"""Exact controls for the promise and reweighting steps in cells.md."""

from itertools import combinations, product
from math import comb


def masks(n, k):
    return [x for x in range(1 << n) if x.bit_count() <= k]


def sign(x, a):
    return (-1) ** ((x & a).bit_count() % 2)


def tilt(n, k):
    # Remove zero. On the remaining cube G = (2^n I - J)/(2^n-1).
    # Integer numerators for the corrected weights with denominator 2^n(2^n-D).
    family = masks(n, k)
    d, m = len(family), 1 << n
    assert 2 * d < m
    assert d == sum(comb(n, i) for i in range(k + 1))
    denominator = m * (m - d)
    weights = {x: m - d + sum(sign(x, a) for a in family) for x in range(1, m)}
    assert min(weights.values()) > 0
    assert sum(weights.values()) == denominator
    for a in family[1:]:
        assert sum(sign(x, a) for x in weights) == -1
        assert sum(v * sign(x, a) for x, v in weights.items()) == 0
    cells = 0
    for a in family:
        mass = {}
        for x, v in weights.items():
            mass[x & a] = mass.get(x & a, 0) + v
        assert len(mass) == 1 << a.bit_count()
        assert all(v * len(mass) == denominator for v in mass.values())
        cells += len(mass)
    return cells


def alternatives(n, b):
    # Values of a and c encode sets of raw positions used by a word.
    options = masks(n, b)
    families = [(a,) for a in options] + list(combinations(options, 2))
    tested = 0
    for left, right in product(families, repeat=2):
        budget_gap = n - min((a | c).bit_count() for a in left for c in right)
        for j in range(1 << n):
            forced = sum(all(a & j for a in f) for f in (left, right))
            assert j.bit_count() <= budget_gap + b * forced
            tested += 1
    return tested


def parity_promise():
    # One query can read either of two equal bits on each of two disjoint pairs.
    rows = [0, 3, 12, 15]
    for x in rows:
        assert (x & 1) == ((x >> 1) & 1)
        assert ((x >> 2) & 1) == ((x >> 3) & 1)
    choices = [a | b for a in (1, 2) for b in (4, 8)]
    assert min(v.bit_count() for v in choices) == 2
    assert all(any(not (v & (1 << j)) for v in choices) for j in range(4))


if __name__ == "__main__":
    print("exact cells", tilt(7, 2))
    print("choice and target cases", alternatives(4, 2))
    parity_promise()
    print("interchangeable coordinates checked")
