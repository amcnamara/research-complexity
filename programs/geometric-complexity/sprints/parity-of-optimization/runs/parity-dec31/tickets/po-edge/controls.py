"""Exact checks of fixed wall certificates only. No price input or solver."""
from itertools import combinations, permutations
from math import factorial


def words(n):
    # Coordinates as subsets of size one or two. Bit 1 has mask 1.
    return {x: frozenset(i for i in range(1, 1 << n)
                         if i.bit_count() <= 2 and i & x == i)
            for x in range(1 << n)}


def singleton(n):
    points = words(n)
    eligible = {(x, y) for x, y in permutations(points, 2)
                if points[x] - points[y] == {1}}
    assert eligible == {(1, y) for y in range(0, 1 << n, 2)}
    count = 0
    for x, y in eligible:
        positive = points[y]
        # w_1 = |positive|. Every other coordinate has sign fixed.
        # Check the strict inequalities for all third vertices.
        k = len(positive)
        for z, support in points.items():
            rest = support - {1}
            score = k * (1 in support) + len(rest & positive) - (k + 1)*len(rest - positive)
            if z in (x, y):
                assert score == k
            else:
                assert score < k
                count += 1
        assert points[x] ^ points[y] == positive | {1}
    return len(eligible), count


def matching(m):
    diag = frozenset((i, i) for i in range(m))
    labels = set()
    matchings = [frozenset(enumerate(p)) for p in permutations(range(m))]
    for rest in permutations(range(1, m)):
        cycle = (0, *rest)
        other = frozenset(zip(cycle, cycle[1:] + (0,), strict=True))
        assert diag.isdisjoint(other)
        # Exactly two matchings can avoid all negative coordinates.
        allowed = diag | other
        assert {p for p in matchings if p <= allowed} == {diag, other}
        assert len(diag) == len(other) == m
        labels.add(diag ^ other)
    assert len(labels) == factorial(m-1)
    return len(labels)


def hidden():
    # One-dimensional exposed endpoints with interior padding.
    for w in range(-10, 11):
        assert max(0, w, 2*w) == 2*max(0, w)
    for gap in range(1, 32, 2):
        endpoints = (0, gap + 2)
        interior = (1, gap + 1)
        assert set(endpoints).isdisjoint(interior) and sum(endpoints) == sum(interior)
    return 16


if __name__ == "__main__":
    print("n, sign-compatible pairs, strict third-word tests")
    for n in range(1, 9):
        print(n, *singleton(n))
    print("m, distinct alternating-cycle walls")
    for m in range(2, 8):
        print(m, matching(m))
    print("padding gaps", hidden())
