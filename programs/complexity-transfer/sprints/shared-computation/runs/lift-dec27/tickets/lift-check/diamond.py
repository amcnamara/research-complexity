"""Independent, explicit rectangle certificate for the frozen four-row test."""
from collections import Counter
from graphlib import TopologicalSorter
from itertools import product

# A row string selects a subset of Alice's four rows. A condition (i,j,v)
# requires table i at the one-based address j to have value v.
rows = dict(zip("abcd", [(1, 1, 1), (1, 2, 3), (1, 3, 1), (2, 2, 2)]))
tables = list(product((0, 1), repeat=9))
X, Y, T = range(3)
boxes, edges, labels = {}, {}, {}


def bit(b, i, j):
    return b[3 * i + j - 1]


def box(name, group, tests, *, children=(), output=None):
    assert name not in boxes and (len(children), output is None) in [(2, True), (0, False)]
    columns = [b for b in tables if all(bit(b, i, j) == v for i, j, v in tests)]
    boxes[name] = set(product(group, columns))
    assert boxes[name]
    edges[name] = children
    if output is not None:
        labels[name] = output


# Root of the search, then the two signed unit clauses on y.
box("root", "abcd", [], children=("y1", "rest"))
box("rest", "bcd", [], children=("y2", "y3"))
for j, group in [(1, "a"), (2, "bd"), (3, "c")]:
    box(f"y{j}", group, [], children=((j, 0), (j, 1)))
for v in (0, 1):
    box((2, v), "bd", [(Y, 2, v)], children=((2, v, 1), (2, v, 2)))
    for j, k, group in [(1, 1, "a"), (2, 1, "b"), (3, 1, "c"), (2, 2, "d")]:
        parent = (j, v, k) if j == 2 else (j, v)
        leaf = ("xy", j, v, k)
        box(parent, group, [(Y, j, v)], children=(f"x{k}", leaf))
        box(leaf, group, [(Y, j, v), (X, k, 1)], output=v)

# Unit x has only two entries regardless of the preceding y address or bit.
box("x1", "abc", [(X, 1, 0)], children=("t1", "t3"))
for k, j, group in [(1, 1, "ac"), (1, 3, "b"), (2, 2, "d")]:
    parent = f"t{j}" if k == 1 else "x2"
    box(parent, group, [(X, k, 0)], children=(("xt", j, 0), ("xt", j, 1)))
    for v in (0, 1):
        box(("xt", j, v), group, [(X, k, 0), (T, j, v)], output=2 + v)


def uncovered(rectangles):
    return {u: len(missing) for u, kids in edges.items() if kids
            and (missing := rectangles[u].difference(*(rectangles[c] for c in kids)))}


def p(*coords):
    return len({tuple(a[i] for i in coords) for a in rows.values()})


def check():
    assert boxes["root"] == set(product(rows, tables))
    assert not uncovered(boxes)
    incoming = Counter(c for kids in edges.values() for c in kids)
    # Child-first topological order must exist, with a single source.
    assert set(TopologicalSorter(edges).static_order()) == set(boxes)
    assert set(boxes) - incoming.keys() == {"root"}
    assert {u: n for u, n in incoming.items() if n > 1} == {"x1": 6, "x2": 2}
    for sink, label in labels.items():
        for r, b in boxes[sink]:
            x, y, t = (bit(b, i, j) for i, j in enumerate(rows[r]))
            assert not ((not x or y), (not x or not y), (x or t), (x or not t))[label]
    sinks = 2 * (p(X, Y) + p(X, T))
    derived = 2 * p(Y) - p() + 2 * (2 * p(Y, X) - p(Y)) + 2 * p(X, T) - p(X)
    assert (len(labels), len(boxes) - len(labels)) == (sinks, derived) == (14, 19)
    print(f"{len(boxes['root'])} pairs, {derived} internal, {sinks} sinks, {len(boxes)} total")

    # Mutation: retain only the part of the shared entry reached from y1=0.
    bad = dict(boxes, x1=boxes["x1"] & boxes[1, 0])
    failures = uncovered(bad)
    assert len(failures) == 5 and set(failures.values()) == {128}
    print(f"Retaining one history breaks {len(failures)} covers, 128 pairs each")


if __name__ == "__main__":
    check()
