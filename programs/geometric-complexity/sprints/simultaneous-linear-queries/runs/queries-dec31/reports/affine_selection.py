"""Exact controls for the supervisor's bound on affine selections."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def atoms(layers):
    # The two columns (1,2) and (2,1) are independent when both are present.
    t = len(layers)
    counts = Counter({(0, 0): 1})
    for vectors in layers:
        for a, b in vectors:
            counts += Counter({(i + a, j + b): m for (i, j), m in counts.items()})
    top = Fraction(max(counts.values()), counts.total())
    load = sum(map(len, layers))
    central = Fraction(comb(t, t // 2), 2**t)
    assert top**t <= central**load
    return top, central


def det(rows):
    if not rows:
        return 1
    return sum((-1)**j * value * det([r[:j] + r[j+1:] for r in rows[1:]])
               for j, value in enumerate(rows[0]))


def run():
    v, w = (1, 2), (2, 1)
    cases = 0
    for t in (2, 4, 6, 8):
        for layer_sizes in product((1, 2), repeat=t):
            top, central = atoms([(v, w)[:i] for i in layer_sizes])
            if min(layer_sizes) == 2:
                assert top == central**2
            cases += 1
        # One bit reused in all layers invalidates the independent-layer bound.
        assert Fraction(1, 2) > central or t == 2
    # A variable diagonal pencil can double its maximum Boolean rank.
    assert [int(x != 0) + int(1-x != 0) for x in (0, 1, 2)] == [1, 1, 2]
    # A one-label parity rule has no nonzero affine section.
    for parity in (0, 1):
        rows = [(1,) + x for x in product((0, 1), repeat=3) if sum(x) % 2 == parity]
        assert abs(det(rows)) == 2
    print(cases, "layer profiles, four equality cases, dependent bits, rank jump, two parity tests")


if __name__ == "__main__":
    run()
