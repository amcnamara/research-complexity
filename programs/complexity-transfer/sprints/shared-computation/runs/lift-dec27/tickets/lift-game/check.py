"""Finite checks of the full Index port maps, terminal refinements and budgets.

Python 3.12+, standard library. Each clause gives (variable, falsifying bit)
pairs. All tests are exhaustive on the stated finite domains.
"""

from itertools import combinations, product
from math import ceil


def subsets(universe):
    return tuple(frozenset(s) for n in range(1, len(universe) + 1)
                 for s in combinations(universe, n))


def blocks(m, size):
    return [range(i, min(m, i + size)) for i in range(0, m, size)]


def dictionary(m, d, size):
    parts = [s for block in blocks(m, size) for s in subsets(block)]
    return tuple(product(parts, repeat=d))


def row(a, c, box):
    return all(a[i] in p for (i, _), p in zip(c, box, strict=True))


def column(b, c, box):
    return any(b[i][u] != s for (i, s), p in zip(c, box, strict=True) for u in p)


def answers(a, b, clauses):
    return {j for j, c in enumerate(clauses) if all(b[i][a[i]] == s for i, s in c)}


def test_maps(m, clauses):
    n = max(i for c in clauses for i, _ in c) + 1
    rows = list(product(range(m), repeat=n))
    cols = list(product(product((0, 1), repeat=m), repeat=n))
    pairs = [(a, b, answers(a, b, clauses)) for a in rows for b in cols]
    assert all(good for _, _, good in pairs)
    wide = next(j for j, c in enumerate(clauses) if len(c) >= 2)
    for size in range(1, m + 1):
        ports = [(j, p) for j, c in enumerate(clauses)
                 for p in dictionary(m, len(c), size)]
        x = {a: {k for k, (j, p) in enumerate(ports) if row(a, clauses[j], p)}
             for a in rows}
        y = {b: {k for k, (j, p) in enumerate(ports) if column(b, clauses[j], p)}
             for b in cols}
        for a, b, good in pairs:
            assert {ports[k][0] for k in x[a] - y[b]} == good
        # Ordinary one-NOT separator on one block of singleton ports.
        test = {k for k, (j, p) in enumerate(ports)
                if j == wide and all(len(s) == 1 for s in p)}
        assert all(len(u & test) == 1 for u in x.values())
        assert all(len(v & test) != 1 for v in y.values())
        for k, (j, box) in enumerate(ports):
            singletons = {l for l, (h, small) in enumerate(ports)
                          if h == j and all(len(t) == 1 and t <= s
                                            for t, s in zip(small, box, strict=True))}
            for word in (*x.values(), *y.values()):
                assert (k in word) == bool(singletons & word)
    return len(pairs) * m


def test_rectangles(m, d):
    """All projected products, including ones with many distinct addresses."""
    patterns = list(product(range(m), repeat=d))
    total = 0
    for size in range(1, m + 1):
        parts = blocks(m, size)
        menu = set(dictionary(m, d, size))
        assert len(menu) == sum(2 ** len(b) - 1 for b in parts) ** d
        for p in dictionary(m, d, m):
            pieces = list(product(*[[s.intersection(b) for b in parts if s.intersection(b)]
                                     for s in p]))
            assert set(pieces) <= menu
            assert len(pieces) <= ceil(m / size) ** d
            for a in patterns:
                assert all(u in s for u, s in zip(a, p, strict=True)) == sum(
                    all(u in s for u, s in zip(a, t, strict=True)) for t in pieces)
            total += 1
    return total


def test_small_optimum(m, d):
    """Exact minima over every box dictionary containing the forced singletons."""
    points = list(product(range(m), repeat=d))
    masks = [sum(1 << points.index(v) for v in product(*p))
             for p in dictionary(m, d, m)]
    forced = [s for s in masks if s.bit_count() == 1]
    optional = [s for s in masks if s.bit_count() > 1]
    best = {}
    for flags in product((False, True), repeat=len(optional)):
        choices = forced + [s for s, flag in zip(optional, flags, strict=True) if flag]
        # Minimum number of OR inputs giving exactly each union. Arbitrary overlap.
        cost = {0: 0}
        for mask in choices:
            for old, r in list(cost.items()):
                cost[old | mask] = min(cost.get(old | mask, len(points) + 1), r + 1)
        size = len(choices)
        best[size] = min(best.get(size, len(points)), max(cost[p] for p in masks))
    return [best[i] for i in range(len(forced), len(masks) + 1)]


def test_ordinary():
    units = (((0, 0),), ((0, 1),))
    p = (frozenset({1}),)
    for u in (0, 1):
        b = ((u, 1),)
        assert not row((0,), units[0], p) and column(b, units[0], p)
        assert answers((0,), b, units) == {u}
    # All local bit maps on two rows and four columns, all pairs of decoders.
    cols = list(product((0, 1), repeat=2))
    sound = 0
    for x in product((0, 1), repeat=2):
        for y in product((0, 1), repeat=4):
            for labels in product((0, 1), repeat=2):
                if all(x[a] == y[t] or labels[x[a]] in answers((a,), (b,), units)
                       for a in range(2) for t, b in enumerate(cols)):
                    assert x[0] == x[1] == y[1] == y[2]
                    sound += 1
    return sound


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    square = tuple(tuple(enumerate(s)) for s in product((0, 1), repeat=2))
    chain = (((0, 0),), ((0, 1), (1, 0)), ((1, 1),))
    count = sum(test_maps(m, f) for m in (2, 3) for f in (square, chain))
    print("pair and block-size cases", count)
    count = sum(test_rectangles(m, d) for m, d in [(2, 2), (3, 3), (4, 2)])
    print("projected box and block-size cases", count)
    print("sound signed unit coordinates with decoder choices", test_ordinary())
    for m, d in [(3, 1), (2, 2)]:
        print("minimum refinements for increasing budgets", m, d, test_small_optimum(m, d))
