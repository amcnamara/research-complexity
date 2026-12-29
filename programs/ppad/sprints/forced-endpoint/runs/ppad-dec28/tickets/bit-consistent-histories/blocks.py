"""Finite controls for the independent-row and independent-visit models.

Only specified synthetic graphs and finite tables appear here.
"""
from itertools import combinations, product, permutations


def inner(r):
    """Canonical strict instance. A tag is part of each key, ignored here."""
    m = 2**r
    red = 2 * m
    s = list(range(4 * m))
    p = s.copy()
    s[0] = red
    p[red] = 0
    for j in range(1, m, 2):
        s[red+j], p[red+j+1] = red+j+1, red+j
    assert p[0] == p[s[0]] == 0 != s[0]
    forward = {x for x in range(len(s)) if p[s[x]] != x}
    reverse = {x for x in range(1, len(s)) if s[p[x]] != x}
    assert forward ^ reverse == forward | reverse == set(range(red, red+m+1))
    shifts = {(w-red) % m for w in forward | reverse}
    assert shifts == set(range(m))
    return shifts


def table(m, gains):
    """Each red block has four phases. The only variable arc is 0 to 1."""
    d = len(gains)
    red = 4 * d * m
    s = list(range(2 * red))
    p = s.copy()
    s[0], p[1] = 1, 0
    for q, gain in enumerate(gains):
        for phase, u in product(range(4), range(m)):
            x = red + (4*q+phase)*m + u
            v = u ^ gain if phase == 0 else u
            y = red + (4*q+(phase+1) % 4)*m + v
            s[x], p[y] = y, x
    return tuple(zip(s, p))


def imbalance(rows, x):
    y, z = rows[x]
    return (rows[y][1] == x) != (rows[z][0] == x)


def controls():
    # Previous within-evaluation example. A cache forces the blue edge.
    assert {int(u != v) for u, v in product((4, 5, 6), repeat=2)} == {0, 1}
    assert {int(u != u) for u in (4, 5, 6)} == {0}
    # Fresh calls on equal names can split tests even when no single
    # function, including every fixed-per-name mixture, can do so.
    a = [(1, 0), (1, 0), (2, 2), (3, 3)]
    b = [(1, 0), (1, 0), (3, 3), (2, 2)]
    for rows in product(*map(set, zip(a, b))):
        assert [x for x in range(1, 4) if imbalance(rows, x)] == [1]
    y, z = b[2]
    assert y == z == 3 and a[y][1] != 2 and b[z][0] == 2
    print("Cache inside a call, fresh calls and fixed rows distinguished")


def compare(r, k):
    d, m = 2**k, 2**r
    shifts = inner(r)
    tables = {g: table(m, g) for g in product(sorted(shifts), repeat=d)}
    red = d * 4 * m
    for rows in tables.values():
        assert rows[0] == (1, 0) and rows[1][1] == 0
        assert [x for x in range(1, 2*red) if imbalance(rows, x)] == [1]
    edges = 0
    for a, b in combinations(tables, 2):
        q = next(i for i in range(d) if a[i] != b[i])
        x = red + 4*q*m
        rows = list(tables[a])
        y, z = rows[x]
        assert len({x, y, z}) == 3
        rows[y] = tables[b][y]
        assert rows[y][1] != x and rows[z][0] == x and imbalance(rows, x)
        edges += 1
    assert edges == len(tables)*(len(tables)-1)//2
    print(f"{d} keys, {m} shifts, {len(tables)} tables, {edges} conflicting pairs")


def boxes(m):
    # Every nonempty subset of partners is allowed per row. A correct
    # box has only one matching, possibly other than a uniform translation.
    options = [tuple(i for i in range(m) if mask >> i & 1)
               for mask in range(1, 2**m)]
    safe = set()
    for rows in product(options, repeat=2*m):
        if all(rows[other*m+y] == (x,)
               for side, other in [(0, 1), (1, 0)]
               for x in range(m) for y in rows[side*m+x]):
            safe.add(rows)
    expected = {tuple((x,) for x in perm + tuple(perm.index(i) for i in range(m)))
                for perm in permutations(range(m))}
    assert safe == expected
    print(f"{m} partners, {len(options)**(2*m)} boxes, {len(safe)} safe")


if __name__ == "__main__":
    controls()
    compare(1, 1)
    compare(2, 1)
    compare(1, 3)
    boxes(2)
    boxes(3)
