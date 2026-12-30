"""Integer checks of the two five-choice displays in matching.md. No packages."""
from itertools import combinations, product

LABEL = range(6)
BASE = range(5)
BLOCK = (0, 1, 1, 2, 2)
UNIT = 48
ID = tuple(LABEL)
# The four crossing constraints point outwards from vertex 0.
ACTIONS = (
    ((1, 0, 3, 2, 4, 5), (2, 3, 0, 1, 4, 5)),
    ((1, 0, 2, 3, 5, 4), (0, 1, 3, 2, 5, 4)),
)


def compose(p, q):
    return tuple(p[i] for i in q)


def fixed(p):
    return {a for a in LABEL if p[a] == a}


def generators(perms):
    for i, a in product(BASE, LABEL):
        x, y = [0]*5, [[0]*6 for _ in range(3)]
        x[i] = y[BLOCK[i]][a] = UNIT
        yield x, y, (i, a)
    for j, a, b in product(range(1, 5), LABEL, LABEL):
        if perms[j][a] == b:
            continue
        x, y = [0]*5, [[0]*6 for _ in range(3)]
        x[0] = x[j] = UNIT // 2
        for block, label in [(0, a), (BLOCK[j], b)]:
            y[block] = [30*int(c == label) - 1 for c in LABEL]
        yield x, y, (j, a, b)


def test_display(left, right):
    perms = (None, ID, left, ID, right)
    points = list(generators(perms))
    assert len(points) == 150
    endpoints = {tag: y for _, y, tag in points if len(tag) == 2}
    for x, y, tag in points:
        assert sum(x) == UNIT and min(x) >= 0
        t = [x[0], sum(x[1:3]), sum(x[3:])]
        for total, row in zip(t, y):
            assert sum(row) == total
            assert 24 * min(row) >= max(-total, total - UNIT)
        if len(tag) == 3:
            j, a, b = tag
            for block, label in [(0, a), (BLOCK[j], b)]:
                for c in LABEL:
                    # Five times the joining midpoint equals four times the
                    # extra point plus the average of the fiber barycenters.
                    assert 5*endpoints[(0 if not block else j, label)][block][c] // 2 == (
                        4*y[block][c] + UNIT//12)
        for j, a in product(range(1, 5), LABEL):
            b, block = perms[j][a], BLOCK[j]
            h = UNIT - y[0][a] - y[block][b] + 4*(UNIT - x[0] - x[j])
            assert (h == 0) == (tag in [(0, a), (j, b)])
            for group, label in [(0, a), (block, b)]:
                for c in LABEL:
                    assert abs(y[group][c] - t[group]*(c == label)) <= 4*h

    # Every nonempty subset of the five projected vertices is a tied face.
    return [sorted(tuple(x) for x, _, _ in points if sum(x[i] for i in face) == UNIT)
            for size in range(1, 6) for face in combinations(BASE, size)]


def test_regions():
    # Test every possible overlap on a common grid in the five-choice simplex.
    scale = 12
    count = 0
    for cuts in combinations(range(scale + 4), 4):
        ends = (-1, *cuts, scale + 4)
        x = [b-a-1 for a, b in zip(ends, ends[1:])]
        if max(x) == scale:
            continue
        count += 1
        assert sum(scale-x[0]-x[j] < min(x[0], x[j]) for j in range(1, 5)) <= 1
    return count


if __name__ == "__main__":
    for (p, q), expected in zip(ACTIONS, [2, 0]):
        assert compose(p, q) == compose(q, p)
        for r in (p, q, compose(p, q)):
            assert compose(r, r) == ID and len(fixed(r)) == 2
        assert len(fixed(p) & fixed(q)) == expected
    assert test_display(*ACTIONS[0]) == test_display(*ACTIONS[1])
    print("2 vs 0 common labels, 150 points each, 31 faces,",
          test_regions(), "nonvertex grid points")
