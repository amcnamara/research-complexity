"""Disallow false balance on local changes preserving the input promise."""
from arms import (all_starts, cubic, edge, fixture, make, reader,
                  small_full)
from caps import is_cap, long_cycles


def narrow(short):
    # The new cap has height 3 and eleven vertices in place of fifteen.
    g = [set()]
    for _ in range(2):
        z = len(g)
        g.extend([{v+z for v in row} for row in short])
        edge(g, 0, z)
    assert is_cap(g, 3, 3) and len(g) == 11
    return g


def budgets():
    fix = fixture(3)
    p, short, big = fix
    small = narrow(short)
    wide = small_full(3, 2)
    assert len(wide) == len(short)+2 and len(big) == len(small)+4
    shrink = {(0, 2, 2): small}
    grow = {(0, 2, 1): wide, (0, 3, 1): wide}
    for i, change in enumerate([shrink, grow, shrink | grow]):
        g, (c,) = make(fix, [0], [0], [0], change, seed=491+i)
        _, weak, checked = reader(g, p)
        assert set(checked(c.x).values()) == {c.x}
        assert len(weak(c.x).points) == len(g)
        hits = all_starts(g, p)
        # Every permitted position actually votes, yet the graph fails.
        assert hits == {x: c.x for x in c.votes}
        assert len(g)-2*len(hits) == (4, 4, 8)[i]
        if i == 2:
            assert len(g) == p.C
        print("size change", len(g)-p.C, "starts", len(g), "true", len(hits))
    g, cells = make(fix, [0, 0], [0, 1], [0, 1], shrink | grow)
    hits = all_starts(g, p)
    assert len(g) == 2*p.C and len(g)-2*len(hits) == 8
    print("damaged beside correct", len(g), "true", len(hits))


def swap(g, a, b, x, y, girth):
    for u, v in ((a, b), (x, y)):
        g[u].remove(v)
        g[v].remove(u)
    edge(g, a, x)
    edge(g, b, y)
    assert cubic(g) and long_cycles(g, girth)


def changed():
    p, short, big = fix = fixture(4)
    # Move the code on the vertical internal arm by one site while
    # retaining all intended heights, then damage it on just one side.
    h = [0]
    shift = {(0, 6, 6): short, (0, 6, 6+p.a): big}
    g, (c,) = make(fix, [0], h, h, shift)
    _, weak, _ = reader(g, p)
    assert weak(c.x).label == 1
    hits = all_starts(g, p)
    assert hits == {u: c.x for u in weak(c.x).votes}
    assert 2*len(hits) == len(g) and set(hits) != c.votes
    g, _ = make(fix, [0], h, h, {(0, 6, 6): short})
    assert not all_starts(g, p)
    total = 2*p.C-(len(big)-len(short))

    # Cross the two permutation types.
    g, (c,) = make(fix, [1], h, h)
    swap(g, c.tips[2], c.tips[3], c.tips[4], c.tips[5], 4)
    assert not all_starts(g, p)
    total += len(g)

    # Join caps by an extra pair of edges while keeping every degree.
    g, (c,) = make(fix, [0], h, h)
    a, b = c.records[1, 1][1][:2]
    x, y = c.records[3, 5][1][:2]
    swap(g, a, b, x, y, 4)
    assert not all_starts(g, p)
    total += len(g)

    # A separate 3-regular triangle-free component with no eligible sites.
    g, (c,) = make(fix, [0], h, h)
    n = len(g)
    g.extend([set() for _ in range(6)])
    for i in range(n, n+3):
        for j in range(n+3, n+6):
            edge(g, i, j)
    hits = all_starts(g, p)
    assert hits == {u: c.x for u in c.votes} and len(g)-2*len(hits) == 6
    print("offset edits, crossed tips, cross-linked caps, extra component", total+len(g))


if __name__ == "__main__":
    budgets()
    changed()
