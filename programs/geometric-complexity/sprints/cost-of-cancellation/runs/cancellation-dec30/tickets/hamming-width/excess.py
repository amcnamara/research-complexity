"""Exact checks of the prefix bound for affine zero faces.

All nonempty groups of three-bit strings, all partial assignments, and
a multiply covered three-state example. No floating point logarithms.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def prefix_law(group):
    n = len(group[0])
    counts = Counter(x[:i] for x in group for i in range(n+1))
    return {x: [F(counts[x[:i+1]], counts[x[:i]]) for i in range(n)] for x in group}


def check_pattern(law, pattern):
    n = len(pattern)
    active = {x for x in law if all(p is None or x[i] == p for i, p in enumerate(pattern))}
    saved = {x: prod(1/law[x][i] for i in range(n) if pattern[i] is not None)
             for x in active}
    forced = {x: prod(law[x][i] for i in range(n) if pattern[i] is None)
              for x in active}
    assert all(saved[x] == len(law)*forced[x] for x in active)
    assert sum(forced.values()) <= 1
    return saved


def check():
    cube = list(product(range(2), repeat=3))
    groups = patterns = exact = 0
    for mask in range(1, 1 << len(cube)):
        group = [x for i, x in enumerate(cube) if mask >> i & 1]
        law = prefix_law(group)
        assert all(prod(row) == F(1, len(group)) for row in law.values())
        groups += 1
        for pattern in product((None, 0, 1), repeat=3):
            saved = check_pattern(law, pattern)
            patterns += 1
            exact += sum(saved.values()) == len(group)

    # A face group may have three of four points. For each point take
    # q copies of the zero face fixing both coordinates and excluding
    # every other point. This exceeds a putative 1/2 in base-two logs.
    three = [(0, 0), (1, 0), (0, 1)]
    law = prefix_law(three)
    for q in range(1, 9):
        slots = [check_pattern(law, pattern) for pattern in three*q]
        for x in three:
            assert prod(s.get(x, 1) for s in slots) == len(three)**q
        assert len(three)**(2*q) > 2**len(slots)
    print(f"{groups} groups, {patterns} prefix tests, {exact} equalities, "
          "8 three-state multiplicities")


if __name__ == "__main__":
    check()
