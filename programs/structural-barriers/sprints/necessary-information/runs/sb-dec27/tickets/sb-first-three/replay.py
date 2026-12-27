"""Exhaustive small checks of the projected four-element list and the label test."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

WEIGHTS = [5] * 5 + [13] * 3
KEEP = F(31, 32)


def label_law():
    # Direct enumeration with four slots and a fifth location for the nonmember.
    assert sum(WEIGHTS) == 64
    passed = [0] * 5
    uniform = [Counter() for _ in range(5)]
    mass = 0
    for assignment in product(range(8), repeat=5):
        weight = prod(WEIGHTS[x] for x in assignment)
        mass += weight
        for i, sent in enumerate(assignment):
            count = assignment[:4].count(sent)
            passed[i] += weight * (count >= (1 if sent < 5 else 2))
            uniform[i][count] += 1
    assert mass == 64**5
    member, outsider = F(passed[0], mass), F(passed[4], mass)
    assert passed[:4] == [passed[0]] * 4
    assert member == F(11603827, 16777216)
    assert outsider == F(59487183, 268435456)
    print("Five label positions:", 8**5, "assignments. Raw pass:", member, outsider)

    # Even allowing randomized thresholds, select member mass by least cost first.
    yes, no = uniform[0], uniform[4]
    assert all(counts == yes for counts in uniform[:4])
    remaining, cost = F(2, 3), F()
    for count in sorted(yes, key=lambda c: F(no[c], yes[c])):
        ratio = F(no[count], yes[count])
        assert ratio == F(1, 2 * count)
        take = min(remaining, F(yes[count], 8**5))
        remaining -= take
        cost += ratio * take
    assert remaining == 0 and cost == F(3037, 12288)
    assert F(1, 6) + F(3, 4) * cost == F(17303, 49152) > F(1, 3)
    print("Uniform count control, minimum rank-one false:", F(1, 6) + F(3, 4) * cost)
    return member, outsider


def dot(a, b):
    return (a & b).bit_count() % 2


def rank(rows):
    pivots = {}
    for x in rows:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    return len(pivots)


def geometry(member, outsider):
    # Both domain and output have dimension three. Translate the true map to zero.
    # For each restriction difference use its two columns in a basis of H.
    space = range(8)
    histogram, cases, degenerate = Counter(), 0, 0
    for normal in range(1, 8):
        h = [z for z in space if dot(normal, z) == 0]
        x, y = h[1:3]
        assert set(h) == {0, x, y, x ^ y}
        extensions = {}
        for a, b in product(space, repeat=2):
            restriction = tuple((dot(a, z), dot(b, z)) for z in (x, y))
            extensions.setdefault(restriction, set()).add((a, b))
        assert len(extensions) == 16 and all(len(v) == 4 for v in extensions.values())
        for dx, dy in product(space, repeat=2):
            r = rank([dx, dy])
            yes = 0
            for l1, l2 in product(space, repeat=2):
                restriction = tuple((dot(l1, z), dot(l2, z)) for z in (dx, dy))
                proposed = extensions[restriction]
                yes += (0, 0) in proposed
                cases += 1
                degenerate += rank([l1, l2]) < 2
            assert F(yes, 64) == F(1, 4**r)
            rate = KEEP * (yes * member + (64 - yes) * outsider) / 64
            histogram[r, rate] += 1
            assert (rate >= F(2, 3) if r == 0 else rate <= F(1, 3))
            for hbit, vbit in product(range(2), repeat=2):
                output_one = rate * hbit * vbit
                answer = int(r == 0) * hbit * vbit
                assert abs(output_one - answer) <= F(1, 3)
    assert cases == 28672 and degenerate == 9856
    print("Projection cases:", cases, "including", degenerate, "dependent functional pairs")
    for (r, rate), num in sorted(histogram.items()):
        print("Rank", r, "restrictions", num, "acceptance", rate)


def small_evaluations():
    # All linear and quadratic squarefree monomials with the constant term.
    def evaluations(x):
        bits = [(x >> i) & 1 for i in range(4)]
        terms = [1] + bits + [i * j for i, j in combinations(bits, 2)]
        return sum(b << k for k, b in enumerate(terms))

    cases = 0
    for length in range(1, 6):
        for points in combinations(range(16), length):
            assert rank(map(evaluations, points)) == length
            cases += 1
    print("Full evaluation rank on", cases, "sets of up to five four-bit inputs")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    geometry(*label_law())
    small_evaluations()
