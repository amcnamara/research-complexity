"""Exact finite checks of the ordering review. Run with python3 check.py."""

from collections import Counter
from itertools import combinations, product
from math import comb


def events(vertices):
    for i in vertices:
        star = frozenset((i, j) for j in vertices if i != j)
        yield star, star
    for a, b, c in combinations(vertices, 3):
        triple = {a, b, c}
        cut = {(i, j) for i in triple for j in vertices - triple}
        cycle = frozenset(((a, b), (b, c), (c, a)))
        for oriented in (cycle, frozenset((j, i) for i, j in cycle)):
            yield oriented, oriented | cut


def assignments(edges, partial=False):
    choices = [(e, e[::-1], None) if partial else (e, e[::-1]) for e in edges]
    for row in product(*choices):
        yield frozenset(e for e in row if e is not None)


def mass(weights, pattern):
    return sum(w for x, w in weights.items() if pattern <= x)


def check(n):
    vertices = set(range(n))
    edges = list(combinations(sorted(vertices), 2))
    top = dict(events(vertices))
    m = n + 2 * comb(n, 3)
    assert len(top) == m
    private = {event: [] for event in top}
    counts = {}
    for x in assignments(edges):
        hits = [event for event in top if event <= x]
        v = len(hits)
        counts[x] = v
        if v == 1:
            private[hits[0]].append(x)
        h = sum(pattern <= x for pattern in top.values())
        assert v >= 1 and h <= 1
        for sign in (-1, 1):
            charge = (v - 1) * max(0, -sign)
            assert sign - charge <= v * sign
            assert 2 * sign - charge <= (v + h) * sign

    assert all(private.values())
    positive = {points[0]: 1 for points in private.values()}
    signed = positive.copy()
    if n >= 4:
        # Replace the natural order by two neighbors minus their common center.
        center = frozenset(edges)
        star = frozenset((0, j) for j in range(1, n))
        del signed[private[star][0]]
        signed[center] = -1
        for edge in ((1, 2), (2, 3)):
            signed[(center - {edge}) | {edge[::-1]}] = 1
    for weights in (positive, signed):
        assert sum(weights.values()) == m
        assert all(counts[x] == 1 for x in weights)
        assert all(mass(weights, event) == 1 for event in top)

    # Enumerate partial orientations independently of the witness construction.
    cubes = 0
    for pattern in assignments(edges, partial=True):
        if any(event <= pattern for event in top):
            cubes += 1
            assert 0 <= mass(positive, pattern) <= 1
            assert abs(mass(signed, pattern)) <= 1

    print(n, len(counts), sorted(Counter(counts.values()).items()), m, cubes)
    if n == 5:
        # Negative control: bare and singleton tests alone allow charged equality.
        x = max(counts, key=counts.get)
        bad = positive | {x: -1}
        for event in top:
            if event <= x:
                bad[private[event][1]] = 1
        assert all(abs(w) <= 1 for w in bad.values())
        assert all(mass(bad, event) == 1 for event in top)
        assert sum(bad.values()) == m + counts[x] - 1 > m
        assert max(mass(bad, pattern) for pattern in top.values()) == 2
        print("Rejected control: total", sum(bad.values()), "charge", counts[x] - 1)


if __name__ == "__main__":
    print("n tournaments (multiplicity, frequency) distinct_unit_rows distinct_cubes")
    for order in range(1, 6):
        check(order)
