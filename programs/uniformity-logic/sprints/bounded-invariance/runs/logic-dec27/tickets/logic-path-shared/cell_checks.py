"""Check membership, part size, and exact sampling multiplicities."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations
from math import factorial, prod

import cells as C


def classify(u, g, width):
    a = C.rows(u, g)
    return C.full(a, g, width) or C.partial(a, g, width)


def exhaustive(u, width):
    members = defaultdict(set)
    for g in range(1 << (u*u)):
        c = classify(u, g, width)
        if width == min(4, u):
            assert C.cell(u, g) == c
        members[c].add(g)
    for c, group in members.items():
        assert c.rep in group and len(group) == c.size
        lifted = Counter(C.lift(u, c, i) for i in range(factorial(u)))
        assert set(lifted) == group and set(lifted.values()) == {factorial(u)//len(group)}
        orbit = {C.relabel(u, c.rep, a) for a in permutations(range(u))}
        assert (group == orbit if not c.prefix else group <= orbit)
    print(f"u={u}, width={width}, cells by prefix {dict(Counter(c.prefix for c in members))}")


def examples():
    # At the true width four, move a single loop among the suffix labels.
    c = C.cell(8, 1)
    assert c.prefix == c.size == 4 and c.counts == (3, 1)
    histogram = Counter(C.lift(8, c, i) for i in range(factorial(8)))
    assert len(histogram) == 4 and set(histogram.values()) == {10080}
    assert all(C.cell(8, g) == c for g in histogram)
    # Check the whole source orbit, including the four loop positions on anchors.
    cells = Counter(C.cell(8, 1 << (9*i)) for i in range(8))
    assert sorted(cells.values()) == [1, 1, 1, 1, 4]
    assert all(k.size == n for k, n in cells.items())
    print("single-loop orbit splits into sizes", sorted(cells.values()))
    # Reduced width. First column is constant, the second separates two groups.
    x = sum(1 << (99-(10*i+1)) for i in range(2, 6))
    c = classify(10, x, 1)
    assert c.prefix == 2 and c.counts == (4, 4) and c.size == 70
    pieces = {C.lift(10, c, i) for i in range(c.size)}
    assert len(pieces) == 70 and x in pieces
    assert all(classify(10, y, 1) == c for y in pieces)
    assert classify(10, 0, 1) == C.Cell(10, 0, 1, ())
    print("stable tied suffix, failed first block, and no regular block verified")


def factorials():
    # Expose two tag classes of size two, then enumerate the entire free square.
    # In each pair, two binomial counts match independently with chance 3/8 each.
    tag = {i: (i//2,) for i in range(4)}
    total = 0
    for x in range(1 << 16):
        colors = C.colors(C.rows(4, x), range(4), tag)
        total += prod(factorial(n) for n in Counter(colors.values()).values())
    assert Q(total, 1 << 16) == (1+Q(3, 8)**2)**2
    print("mean stabilizer of the row colors", Q(total, 1 << 16))


if __name__ == "__main__":
    exhaustive(2, 2)
    exhaustive(3, 3)
    exhaustive(4, 1)
    examples()
    factorials()
