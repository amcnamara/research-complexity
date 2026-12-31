"""Finite structural checks for the sparse single-hit rank obstruction."""
from itertools import combinations, product


def subsets(items, limit):
    for size in range(limit + 1):
        for x in combinations(sorted(items), size):
            yield frozenset(x)


def check_rows():
    # Two independent groups per label with four free coordinates each.
    # The active group has endpoints 0,2. The selected anchor is 8.
    # Evaluate every subset on the free group, including the two joint tests
    # on the signs of the off-diagonal entries. Disjoint losses need not agree.
    tags = range(3)
    bits = frozenset(range(9))
    anchor = 8
    active = frozenset((0, 2))
    selected = active | {anchor}
    other = bits - selected
    groups = ((0, 1, 2, 3), (4, 5, 6, 7))
    edges = [(t, i, j) for t in tags for g in groups for i in g[:2] for j in g[2:]]
    checked = nonconstant = subset_checks = 0
    for a, c, b1, b3 in product(range(1, 5), range(1, 10), range(-4, 5), range(-4, 5)):
        b = {i: (b1 if i == 1 else b3 if i == 3 else 0) for i in other}

        def loss(t, B):
            hits = len(B & (selected if t == 0 else {anchor}))
            return (1 - hits) * (a + sum(b.get(i, 0) for i in B)) + c * (hits * (hits - 1) // 2)

        # Check the sparse premise directly up to size four. Other labels
        # have just the anchor selected. Bits with b=0 do not affect the test.
        if any(loss(t, B) < int(not (B & (selected if t == 0 else {anchor})))
               for t in (0, 1) for B in subsets(range(4), 4)):
            continue
        for t in tags:
            for B in subsets(bits, 4):
                h = len(B & (selected if t == 0 else {anchor}))
                v = loss(t, B)
                assert v >= 0 and (h != 0 or v > 0) and (h != 1 or v == 0)
        row = [loss(t, {i, j}) - loss(t, {i}) - loss(t, {j}) + loss(t, set())
               for t, i, j in edges]
        assert row[:4] == [c, -b3, -b1, 0] and not any(row[4:])
        assert sum(map(abs, row[1:])) < row[0]
        assert max(abs(x) for x in b.values()) < c
        for J in subsets([1, 2, 3], 3):
            s = sum(row[i] for i in J)
            T = {d for i, d in [(1, 3), (2, 1)] if i in J}
            assert 0 < a - s == loss(0, T)
            assert 0 <= c - a + s == loss(0, active | T)
            subset_checks += 1
        checked += 1
        nonconstant += int(b1 != 0 or b3 != 0)
    assert nonconstant > 0
    return len(edges), checked, nonconstant, subset_checks


def check_shared():
    # Check every edge weighting with magnitudes 0,1,2 on five positions.
    # This uses only the derived necessary conditions, with ties retained.
    bits = range(5)
    edges = tuple(map(frozenset, combinations(bits, 2)))
    sets = [A for A in subsets(bits, 5) if len(A) >= 2]
    masks = [(A, [i for i, e in enumerate(edges) if e <= A],
              [i for i, e in enumerate(edges) if e.isdisjoint(A)],
              [i for i, e in enumerate(edges) if len(e & A) == 1]) for A in sets]
    checked = pairs = 0
    for w in product(range(3), repeat=len(edges)):
        valid = [A for A, inside, outside, cross in masks if not any(w[i] for i in outside)
                 and min(w[i] for i in inside) > max((w[i] for i in cross), default=0)]
        for A, B in combinations(valid, 2):
            assert (A < B or B < A) and len(A ^ B) == 1
            pairs += 1
        assert len(valid) <= 2
        checked += 1
    assert pairs > 0
    return checked, pairs


if __name__ == "__main__":
    print("edges, rows, nonconstant rows, subset tests", check_rows())
    print("magnitude arrays, two-mask cases", check_shared())
