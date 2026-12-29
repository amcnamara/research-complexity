"""Exact small controls for winner mass and the width loss."""

from fractions import Fraction as F
from itertools import product
from math import prod


def one_cell(rows, colors, winners):
    """The rows have mass one per sign, and one bit mask per label."""
    universe = range(len(winners))
    signs = [colors[w] for w in winners]
    if len(set(signs)) < 2:
        return 0
    mass = [F(1, signs.count(v)) for v in signs]
    eps = max(abs(sum(signs[i]*mass[i] for i in universe if bits >> i & 1))
              for bits in rows)
    attained = sorted(set(winners))
    runs = []
    for l in attained:
        if not runs or colors[runs[-1][0]] != colors[l]:
            runs.append([])
        runs[-1].append(l)
    tail, factor = 0, 1
    for run in reversed(runs):
        sign = colors[run[0]]
        mult = [sum(rows[l] >> i & 1 for l in run) for i in universe]
        own = sum(mass[i] for i in universe if winners[i] in run)
        hit = sum(sign*signs[i]*mass[i]*mult[i] for i in universe)
        assert hit <= len(run) * eps
        leak = sum(mass[i]*mult[i] for i in universe if signs[i] != sign)
        larger = sum(mass[i] for i in universe if signs[i] != sign
                     and winners[i] > max(run))
        assert leak <= len(run)*larger
        b = leak/larger if larger else 0
        assert own <= hit + leak and own <= len(run)*eps + b*tail
        tail += own
        factor *= 1+b
    assert tail == 2
    assert 2 <= factor*eps*len(attained)
    assert 2 <= eps*(prod(1+len(run) for run in runs)-1)
    return 1


def enumerate_lists():
    checked = 0
    for bits in product(range(8), repeat=4):
        rows = (7,) + bits
        winners = [max(l for l, row in enumerate(rows) if row >> i & 1)
                   for i in range(3)]
        for signs in product((-1, 1), repeat=4):
            checked += one_cell(rows, (-1,) + signs, winners)
    return checked


def steep(m, r):
    # Level zero wins by default. Each other level i has m equiprobable
    # subtypes. Each hits its own subtype and all of level i-1.
    w = [0] + [m**(r-i) for i in range(1, r+1)]
    w[0] = sum((-1)**(i-1)*w[i] for i in range(1, r+1))
    assert sum(w[::2]) == sum(w[1::2]) and w[0] > 0
    den = sum(w[1::2])
    dist = [F(x, den) for x in w]
    bias = [dist[i]/m-(dist[i+1] if i < r else 0)
            for i in range(1, r+1)]
    assert not any(bias[:-1])
    assert 0 < bias[-1] <= F(1, m**r)
    assert 2 <= bias[-1]*(2*(m+1)**r-1)


def last_error():
    # A and B are incomparable. Two earlier answers are both right.
    words = [(1, 0), (0, 1)]
    pos = [True, False]
    rows = [(lambda x: x[0], True), (lambda x: x[0], True),
            (lambda x: x[1], False), (lambda x: x[1], False),
            (lambda _: 1, True)]
    for x, y in zip(words, pos):
        votes = [v for f, v in rows if f(x)]
        assert len(votes) == 3 and all(z == y for z in votes[:-1])
        assert (votes[-1] == y) == y
    assert any(all(f(x) for f, _ in rows[-3:]) for x in words)


if __name__ == "__main__":
    print(enumerate_lists(), "two-sign lists on three words")
    for width in range(2, 33):
        for length in range(1, 51):
            steep(width, length)
    last_error()
    print("1550 exact biased tails and an incorrect final vote")
