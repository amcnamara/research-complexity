"""One bit can give a projection-rich advice class with no global witness.

Check a genuine full-product K4 reduction, without enumerating the same
host word once for every row and table pair realizing it.
"""
from collections import Counter, defaultdict
from itertools import combinations, product

V = range(4)
E = list(combinations(V, 2))
ROWS = list(product(range(3), repeat=6))
ROOT = ()
ZERO = ROWS[0]
HOST = defaultdict(set)


def link(a, b):
    assert a != b and b not in HOST[a]
    HOST[a].add(b)
    HOST[b].add(a)


def build():
    for depth in range(6):
        for prefix in product(range(3), repeat=depth):
            for i in range(3):
                link(prefix, prefix + (i,))
    for x in ROWS:
        for v, w in E:
            link(node(x, v), node(x, w))
    assert len(HOST) == 3280 and max(map(len, HOST.values())) == 4
    print("host vertices, edges:", len(HOST), sum(map(len, HOST.values())) // 2)


def node(row, v):
    return row if v == 0 else row + (v,)


def source(bits):
    defects = {0}
    for b, edge in zip(bits, E):
        if b:
            defects.symmetric_difference_update(edge)
    return defects


def prefix(row):
    return [(row[:i], row[:i + 1]) for i in range(6)]


def evaluate(ones):
    bad = {ROOT}
    for a, b in ones:
        assert b in HOST[a]
        bad.symmetric_difference_update((a, b))
    return bad


def forced(tables):
    # Return the first vertex with all incident tables flat and wrong.
    for v in V:
        incident = [t for e, t in zip(E, tables) if v in e]
        if all(t in (0, 7) for t in incident):
            if sum(t == 7 for t in incident) % 2 != (v == 0):
                return v
    return None


def verify():
    # Ordinary branch. For every row and selected word, the enabled edges
    # carry exactly the selected bits in that copy and one tree path.
    for x in ROWS:
        for z in product(range(2), repeat=6):
            ones = prefix(x) + [(node(x, u), node(x, v))
                                for selected, (u, v) in zip(z, E) if selected]
            assert evaluate(ones) == {node(x, v) for v in source(z)}
    # Forced branch. Both slots carry the same fixed path indicator.
    for v in V:
        path = prefix(ZERO) + ([(ZERO, node(ZERO, v))] if v else [])
        assert evaluate(path) == {node(ZERO, v)}
    print("ordinary row/word cases, forced paths:", len(ROWS) * 64, 4)

    # Count the advice classes and test the projection witness explicitly.
    # The large-graph argument in tests.md works for arbitrary fixed widths.
    hist, projections = Counter(), defaultdict(set)
    for tables in product(range(8), repeat=6):
        v = forced(tables)
        hist[v] += 1
        if v is not None:
            fixed = [t for e, t in zip(E, tables) if v in e]
            assert set(fixed) <= {0, 7}
            assert (sum(t == 7 for t in fixed) % 2) != (v == 0)
            for i, t in enumerate(tables):
                projections[i].add(t)
    assert all(projections[i] == set(range(8)) for i in range(6))
    print("histogram (no forced vertex, then first forced name):",
          [hist[k] for k in [None, *V]])
    print("forced branch: complete one-table projections:", len(projections))
    # For difference zero there can be no single repaired input-independent
    # edge word valid for all sole defects, even in this tiny example.
    singleton_words = [set(source(z)) for z in product(range(2), repeat=6)
                       if len(source(z)) == 1]
    assert {next(iter(s)) for s in singleton_words} == set(V)
    assert not set.intersection(*singleton_words)


if __name__ == "__main__":
    build()
    verify()
