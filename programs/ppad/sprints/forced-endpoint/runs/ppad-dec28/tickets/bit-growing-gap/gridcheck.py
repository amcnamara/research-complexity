"""Small explicit lists as an oracle for the compressed grouping argument."""

from functools import cache
from itertools import product


def start(g):
    axis = (tuple(range(1 << g)),)
    return axis, axis, frozenset({(0, 0)})


def cells(rows, cols):
    return frozenset(product(range(len(rows)), range(len(cols))))


def size(axis):
    return sum(map(len, axis))


def shape(state):
    rows, cols, live = state
    return tuple(map(len, rows)), tuple(map(len, cols)), live


def expand(state):
    rows, cols, live = state
    return {(r, c) for i, j in live for r in rows[i] for c in cols[j]}


def adjacent(u, v):
    return u[0] != v[0] and u[1] != v[1]


@cache
def active(live):
    return frozenset(u for u in live if any(adjacent(u, v) for v in live))


def halve(group):
    if len(group) == 1:
        return (group,)
    k = len(group) // 2
    return group[:k], group[k:]


def split(rows, cols, live):
    index = max(range(len(rows)), key=lambda i: len(rows[i]))
    assert len(rows[index]) >= 2
    new = rows[:index] + halve(rows[index]) + rows[index+1:]
    return new, cols, frozenset((i, j) for i, j in cells(new, cols)
                                if (i - int(i > index), j) in live)


def centered(axis, index):
    outside = tuple(x for i, group in enumerate(axis) if i != index for x in group)
    return halve(axis[index]) + (outside,)


def step(state):
    rows, cols, live = state
    if min(size(rows), size(cols)) <= 2:
        return "list", None
    if len(rows) < 3:
        return "split", split(*state)
    if len(cols) < 3:
        transposed = frozenset((j, i) for i, j in live)
        a, b, flags = split(cols, rows, transposed)
        return "split", (b, a, frozenset((j, i) for i, j in flags))
    isolated = live - active(live)
    assert len(isolated) <= 1
    if isolated:
        (i, j), = isolated
        if len(rows[i]) > 1 or len(cols[j]) > 1:
            a, b = centered(rows, i), centered(cols, j)
            return "center", (a, b, cells(a, b) - {(len(a) - 1, len(b) - 1)})
    return "ready", None


def delete(state, u):
    rows, cols, live = state
    assert u in active(live)
    keep = live - {u}
    rs = sorted({i for i, _ in keep})
    cs = sorted({j for _, j in keep})
    return (tuple(rows[i] for i in rs), tuple(cols[j] for j in cs),
            frozenset((rs.index(i), cs.index(j)) for i, j in keep))


def locate(state, pair):
    def group(axis, x):
        return next(i for i, part in enumerate(axis) if x in part)
    return group(state[0], pair[0]), group(state[1], pair[1])


def counterexample():
    state = start(3)
    square = list(product(range(2), repeat=2))
    for u in square + [(0, 2), (1, 2)] + square:
        while True:
            kind, nxt = step(state)
            if kind == "ready":
                break
            assert kind in ("split", "center")
            if kind == "center":
                old = state
            state = nxt
        state = delete(state, u)
    assert step(state)[0] == "center"
    assert shape(old)[:2] == ((2, 2, 4), (2, 2, 4))
    assert shape(state)[:2] == ((2, 2, 4), (1, 1, 2))
    for grid in (old, state):
        assert grid[2] - active(grid[2]) == {(2, 2)}
    assert set(state[0][2]).isdisjoint(old[0][2])
    assert size(old[0]) == size(state[0]) == 8
    assert set(state[1][2]).issubset(old[1][2])
    assert expand(state) <= expand(old)
    return size(state[0]), len(old[0][2]), size(old[0])


def enumerate_shapes(g):
    # List lengths and incidences suffice for the future choices. Retain
    # one actual list realization on first visit to test set preservation.
    counts = {}
    visiting = set()
    stats = dict(deletions=0, centers=0, splits=0, pair_checks=0)

    def visit(state):
        key = shape(state)
        if key in counts:
            return counts[key]
        assert key not in visiting
        visiting.add(key)
        rows, cols, live = state
        assert all(len({x for block in axis for x in block}) == size(axis)
                   for axis in (rows, cols))
        relation = expand(state)
        kind, nxt = step(state)
        if kind == "list":
            out = (0, 0, 0)
        elif kind == "ready":
            fine = {p for p in relation if any(adjacent(p, v) for v in relation)}
            act = active(live)
            represented = {(r, c) for i, j in act for r in rows[i] for c in cols[j]}
            assert fine == represented
            stats["pair_checks"] += len(relation)
            children = []
            for u in act:
                child = delete(state, u)
                assert expand(child) == relation - set(product(rows[u[0]], cols[u[1]]))
                children.append(visit(child))
                stats["deletions"] += 1
            a, b, c = map(max, zip(*children))
            out = a, b, c + 1
        else:
            assert expand(nxt) == relation
            stats["centers" if kind == "center" else "splits"] += 1
            a, b, c = visit(nxt)
            out = a + (kind == "center"), b + 1, c
        visiting.remove(key)
        counts[key] = out
        return out

    maxima = visit(start(g))
    assert all(actual <= limit * g for actual, limit in zip(maxima, (31, 240, 2200)))
    return len(counts), maxima, stats


if __name__ == "__main__":
    print("retained projection, old center, old projection", counterexample())
    for gap in (2, 3):
        print(gap, enumerate_shapes(gap))
