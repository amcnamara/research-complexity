"""Adverse gluing and cyclic covers, always preserving cubicity."""
from itertools import permutations
from blocks import cost, cubic, edge, make, parts, voters
from decoder import all_starts


def unjoin(g, u, v):
    g[u].remove(v)
    g[v].remove(u)


def check(g, expected, bip=True):
    assert cubic(g) and (parts(g) is not None) == bip
    hits = all_starts(g, 1)
    assert hits == expected, (len(g), len(hits), len(expected))
    return len(hits)


def joins():
    # All pairings of four external tips. The third input is a
    # negative control for the bipartite promise.
    g, (c,) = make(1, [0], [0], [0])
    a, b, x, y = [c.tips[i] for i in (2, 3, 4, 5)]
    expected = {u: c.x for u in c.eligible}
    assert 2*check(g, expected) == cost(1)
    unjoin(g, a, x)
    unjoin(g, b, y)
    edge(g, a, y)
    edge(g, b, x)
    check(g, {})
    unjoin(g, a, y)
    unjoin(g, b, x)
    edge(g, a, b)
    edge(g, x, y)
    check(g, {}, bip=False)

    # Flip one component's colors. Matching the outgoing pair and the
    # incoming pair across components is globally bipartite but illegal.
    g, (u, v, w) = make(1, [0]*3, [0, 1, 2], [0, 1, 2])
    for c in (u, v):
        unjoin(g, c.tips[2], c.tips[4])
    for i in (2, 4):
        edge(g, u.tips[i], v.tips[i])
    z = check(g, {i: w.x for i in w.eligible})
    print("tip matchings and wrong orientation", 6*cost(1), "starts, mixed true", z)

    # All directed pairings between two cells. Exactly the four
    # type-preserving assignments describe two permutations.
    g, cells = make(1, [0, 0], [0, 1], [0, 1])
    left = [c.tips[i] for c in cells for i in (2, 3)]
    right = [c.tips[i] for c in cells for i in (4, 5)]
    for a, b in zip(left, right):
        unjoin(g, a, b)
    planned = {u: c.x for c in cells for u in c.eligible}
    balanced = total = 0
    for p in permutations(range(4)):
        changed = [row.copy() for row in g]
        for i, j in enumerate(p):
            edge(changed, left[i], right[j])
        valid = all(i % 2 == j % 2 for i, j in enumerate(p))
        assert parts(changed) is not None
        hits = all_starts(changed, 1)
        assert hits.items() <= planned.items()
        assert (hits == planned) == valid
        balanced += valid
        total += len(g)
    assert balanced == 4
    print("all 24 directed tip pairings", total, "starts, balanced", balanced)


def reversed_or_split():
    g, (c,) = make(1, [0], [0], [0])
    planned = set(c.eligible)
    for code in range(1, 7):
        path = c.units[code, code]
        a, b, x, y = (path[i][0] for i in (0, 1, -2, -1))
        unjoin(g, a, b)
        unjoin(g, x, y)
        edge(g, a, x)
        edge(g, b, y)
        reverse = [path[0]]+path[1:-1][::-1]+[path[-1]]
        planned.difference_update(voters(path))
        planned.update(voters(reverse))
    assert len(planned ^ c.eligible) == 12
    z = check(g, {f: c.x for f in planned})
    assert 2*z == len(g)

    # Two detours now land at the wrong unit, leaving all degrees,
    # sizes and the original global coloring unchanged.
    row, other = c.units[2, 1], c.units[2, 3]
    a, b, x, y = row[0][0], row[1][0], other[0][0], other[1][0]
    unjoin(g, a, b)
    unjoin(g, x, y)
    edge(g, a, y)
    edge(g, x, b)
    check(g, {})
    print("complete reversals and split detours", 2*len(g), "starts, reversed true", z)


def lift(g, r, oriented):
    n = len(g)
    lifted = [set() for _ in range(r*n)]
    for x, row in enumerate(g):
        for y in row:
            if x < y:
                offset = int((x, y) in oriented)-int((y, x) in oriented)
                for i in range(r):
                    edge(lifted, n*i+x, n*((i+offset) % r)+y)
    assert cubic(lifted) and parts(lifted) is not None
    return lifted


def covers():
    g, (c,) = make(1, [0], [0], [0])
    path = c.units[2, 2]
    p, z, a, b, s = (path[i][0] for i in (0, 1, 2, 3, -1))
    tip = c.tips[2], c.tips[4]
    cases = [({tip}, True), ({(p, s), (p, z)}, True),
             ({(p, s)}, False), ({(p, z)}, False), ({(a, b)}, False)]
    for r in (2, 3, 4):
        counts = []
        for twist, valid in cases:
            lifted = lift(g, r, twist)
            hits = all_starts(lifted, 1)
            assert (2*len(hits) == len(lifted)) == valid
            if valid:
                assert set(hits) == {x+i*len(g) for i in range(r) for x in c.eligible}
            counts.append(len(hits))
        print("sheets", r, "starts", len(cases)*r*len(g), "hits", counts)


if __name__ == "__main__":
    reversed_or_split()
    covers()
    joins()
