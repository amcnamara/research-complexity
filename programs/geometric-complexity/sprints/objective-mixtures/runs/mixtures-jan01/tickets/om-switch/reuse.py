"""Exact checks for the two independent sets of words in reuse.md."""
from collections import Counter
from itertools import combinations, product
from math import comb

from matches import identify, shift, tight
from replay import g, subsets


def selectors(m):
    reference = None
    for j in range(m):
        counts = Counter()
        for i, s in product(range(m), (1, -1)):
            l, sign = shift(i, j, m)
            pair = [("X", i, s), ("Z", l, -s * sign)]
            counts.update(pair)
            # The remaining positions are zero on the old match words.
            assert [a for a in range(m)
                    if tight([identify(label, a, m) for label in pair], 0)] == [j]
        if reference is None:
            reference = counts
        assert counts == reference and set(counts.values()) == {1}
    return 2 * m * m


def check(m):
    r = 8 * m
    size = 3 * r - 6 * m - 1
    small = m // 2
    k = 3 * small
    d = k + 2
    w = m
    pin = 2 * (d + w)
    zeros = range(pin + 1, size)
    width = r - 1
    assert len(zeros) >= width + 2
    # Common original pin is omitted. The new pin is in the filler bank.
    def pad(labels, skip=()):
        rest = [i for i in zeros if i not in labels and i not in skip]
        return frozenset(list(labels) + rest[:width - len(labels)])

    base = pad([pin])
    z = zeros[-1]
    moves = {}
    for i in range(size - 1):
        stable = [0, 1] if i == pin else [pin]
        old = pad([*stable, z], [i])
        moves[i] = old, old - {z} | {i}

    def change(mask):
        delta = Counter({mask: 1, base: -1})
        for i, (a, b) in moves.items():
            delta[a] += int(i in mask) - int(i in base)
            delta[b] -= int(i in mask) - int(i in base)
        assert delta.total() == 0 and all(len(a) == width for a in delta)
        freq = Counter()
        for a, value in delta.items():
            freq.update({i: value for i in a})
        assert not any(freq.values())
        return {a: value for a, value in delta.items() if value}

    masks = [(set(a), change(pad([*(2 * i for i in a), 2 * k, 2 * k + 2])))
             for a in combinations(range(k), small)]
    probes = [(a, change(pad([2 * (d + i) for i in a]))) for a in subsets(range(w))]

    def displayed(x, y):
        high = set(x) | {d + i for i in y}
        # The final coordinate of the child is t, encoded by its complement.
        high ^= {k + 1}
        return {pin} | {2 * i + int(i not in high) for i in range(d + w)}

    entries = 0
    readings = {}
    for x in subsets(range(d)):
        direct = [g(len(x & a) + int(k in x) + int(k+1 not in x))
                  for a, delta in masks]
        for y in subsets(range(w)):
            word = displayed(x, y)
            assert len(word) == d + w + 1
            vals = [sum(c * g(len(word & a)) for a, c in delta.items())
                    for _, delta in masks + probes]
            assert vals == direct + [g(len(y & a)) for a, _ in probes]
            entries += len(vals)
            if not y:
                readings[x] = vals

    # A basis of moments uses singleton words and doubletons minus
    # their two singletons. Test the pullback on every such coordinate.
    empty = readings[frozenset()]
    assert empty == [0] * len(masks) + [1] * len(probes)
    unit = [[v - c for v, c in zip(readings[frozenset({i})], empty)] for i in range(d)]
    for i in range(d):
        assert unit[i] == [int(i == k + 1) for _ in masks] + [0] * len(probes)
    for i, j in combinations(range(d), 2):
        actual = [v - c - a - b for v, c, a, b in
                  zip(readings[frozenset({i, j})], empty, unit[i], unit[j])]
        # In the direct loss both ordinary labels give +1, s gives +1
        # against an ordinary label, t gives -1 against any other bit.
        expected = [int(i in a | {k} and j in a | {k, k+1}) *
                    (-1 if j == k + 1 else 1) for a, _ in masks]
        assert actual == expected + [0] * len(probes)
    # Symmetric full-support perturbation: the sum for a fixed number
    # of fillers is independent of the subset of activated filler labels.
    active = d + w + 1
    for h in range(r + 1):
        exact = sum(comb(active, j) * comb(size - active, h-j) * g(j)
                    for j in range(h+1))
        expected = comb(size, h)
        if h >= 1:
            expected -= active * comb(size-1, h-1)
        if h >= 2:
            expected += comb(active, 2) * comb(size-2, h-2)
        assert exact == expected
    print("match size", m, "selector pairs", selectors(m), "entries", entries,
          "basis readings", (d + comb(d, 2)) * len(empty))


if __name__ == "__main__":
    check(2)
    check(4)
