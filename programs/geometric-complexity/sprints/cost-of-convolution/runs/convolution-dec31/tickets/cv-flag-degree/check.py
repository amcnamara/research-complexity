"""Exact checks of the two supplied square controls. Coordinates are in quarter units."""

from itertools import combinations, product
from math import prod

EDGES = range(4)  # left, right, bottom, top
CORNERS = set(product((0, 4), repeat=2))
VERTICES = [(x, y, 0, t) for x, y in CORNERS for t in (0, 4)]
VERTICES += [(2, 2, 2, t) for t in (0, 4)]
SIDE = [{u for u in CORNERS if u[e // 2] == 4 * (e % 2)} for e in EDGES]


def sublists(items, limit):
    for n in range(limit + 1):
        yield from map(frozenset, combinations(items, n))


def values(point, marks):
    x, y, w, t = point
    slack = (x, 4 - x, y, 4 - y)
    level = (t, 4 - t)
    return (w, *(s - w for s in slack), *level,
            *(slack[e] + level[i] for e, i in marks))


def check(paths, length, m):
    if paths:
        marks = [(e, i) for e in EDGES for i in (0, 1) if e < 2 or i == e % 2]
    else:
        marks = [(e, int(e < 2)) for e in EDGES]
    sizes = [length * m] + [m] * 6 + [2 * m] * len(marks)
    a = sum(sizes)
    assert a + 4 == m * (length + (18 if paths else 14)) + 4
    blocks = [frozenset(range(sum(sizes[:j]), sum(sizes[:j+1])))
              for j in range(len(sizes))]
    labels = frozenset(range(a))
    assert frozenset.union(*blocks) == labels

    # An interior point with all slacks positive permits one specified zero
    # in any nonsingleton block. For singleton blocks test a strict facet point.
    assert min(values((2, 2, 1, 2), marks)) > 0
    singles = [(1, 2, 1, 2), (3, 2, 1, 2), (2, 1, 1, 2), (2, 3, 1, 2),
               (2, 2, 1, 0), (2, 2, 1, 4)]
    for j, point in enumerate(singles, 1):
        slacks = values(point, marks)
        assert slacks[j] == 0 and all(s > 0 for k, s in enumerate(slacks) if k != j)

    active = {}
    for point in VERTICES:
        row = values(point, marks)
        assert min(row) >= 0
        active[point] = {j for j, v in enumerate(row) if v == 0}

    def image(full):
        return {(x, y) for (x, y, w, t), tight in active.items() if full <= tight}

    def completed(rows):
        return frozenset(j for j, block in enumerate(blocks) if block <= rows)

    # All physical lists, grouped by completed blocks. A partial block may
    # contribute any proper subset. The all-complete part alone gives a lower
    # bound on every list length in the group.
    degree = (length + 1) * m
    classified = 0
    for full in sublists(range(len(blocks)), len(blocks)):
        classified += prod(2**size - 1 for j, size in enumerate(sizes) if j not in full)
        if sum(sizes[j] for j in full) >= degree:
            continue
        visible = image(full)
        if not visible:
            continue
        has_mark = any(j >= 7 for j in full)
        assert any(visible <= edge for edge in SIDE) == has_mark
        if not has_mark:
            center = (2, 2, 0 if 0 in full else 2, 4 if 6 in full else 0)
            assert all(values(center, marks)[j] == 0 for j in full)
    assert classified == 2**a

    for e in EDGES:
        # Base and upper give the full inverse side at the claimed price.
        assert len(blocks[0] | blocks[e+1]) == degree
        assert {p for p in VERTICES if {0, e+1} <= active[p]} == {
            p for p in VERTICES if p[:2] in SIDE[e]}
    for j, (e, i) in enumerate(marks, 7):
        assert {p for p in VERTICES if j in active[p]} == {
            (*u, 0, 4*i) for u in SIDE[e]}

    # Test the two lists in every directed edge-to-endpoint flag.
    local = 2*m if paths else 2*m + (m+1)//2
    for e, f in product(EDGES, repeat=2):
        if e // 2 == f // 2:
            continue
        if paths:
            level = max(e, f) % 2
            first = blocks[7 + marks.index((e, level))]
            second = blocks[7 + marks.index((f, level))]
        else:
            common = blocks[7 + e]
            extra = sorted(blocks[1 + f])
            first = common.union(extra[:m//2])
            second = common.union(extra[m//2:])
        assert max(len(first), len(second)) == local
        assert 1 <= len(second - first) <= local
        assert image(completed(first)) == SIDE[e]
        assert image(completed(first | second)) == SIDE[e] & SIDE[f]
        assert image(completed(second)) <= (SIDE[f] if paths else SIDE[e])

    # Just below the claimed local price, all possible eligible lists are
    # supersets of a layered edge block by the preceding classification.
    smaller = [block | tail for block in blocks[7:]
               for tail in sublists(labels - block, local - 1 - len(block))]
    for first, second in product(smaller, repeat=2):
        assert len(image(completed(first | second))) != 1
    return 2**len(blocks), len(smaller)**2


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python with assertions enabled.")
    results = [check(*case) for case in product((True, False), (3, 6), range(1, 5))]
    print("controls", len(results), "flags", 8*len(results),
          "completed block patterns", sum(x for x, _ in results),
          "shorter ordered pairs", sum(y for _, y in results))
