"""Exact, independent Wirtinger check. Run with python3 braid.py (assertions on)."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product

POINTS = range(5)
P = list(permutations(POINTS))
G = range(len(P))
INDEX = {p: i for i, p in enumerate(P)}
ONE = INDEX[tuple(POINTS)]
MUL = [[INDEX[tuple(p[i] for i in q)] for q in P] for p in P]
INV = [row.index(ONE) for row in MUL]
# C[h][x] = h^-1 x h
C = [[MUL[MUL[INV[h]][x]][h] for x in G] for h in G]
MOVED = [sum(p[i] != i for i in POINTS) for p in P]


def power(x, n):
    out = ONE
    for _ in range(n):
        out = MUL[out][x]
    return out


def closed(top):
    """Two positive crossings per round, repeated five times."""
    a, b, c = top
    for _ in range(5):
        a, b, c = C[a][b], C[a][c], a
    return (a, b, c) == top


def longitude(top):
    """Record corrected underpasses per strand, then follow the closure from slot 0."""
    slots = list(enumerate(top))
    words = [ONE] * 3
    for i in (0, 1) * 5:
        over, h = slots[i]
        under, x = slots[i + 1]
        words[under] = MUL[words[under]][MUL[INV[x]][h]]
        slots[i], slots[i + 1] = (under, C[h][x]), (over, h)
    assert tuple(x for _, x in slots) == top
    end = {start: j for j, (start, _) in enumerate(slots)}
    assert len({0, end[0], end[end[0]]}) == 3
    ell = MUL[MUL[words[0]][words[end[0]]]][words[end[end[0]]]]
    assert C[top[0]][ell] == ell
    return ell


def subgroup(gens):
    elements = {ONE}
    stack = [ONE]
    while stack:
        current = stack.pop()
        for gen in gens:
            y = MUL[current][gen]
            if y not in elements:
                elements.add(y)
                stack.append(y)
    return elements


def cap_table():
    by_meridian = defaultdict(dict)
    for top in product(G, repeat=3):
        if closed(top):
            by_meridian[top[0]][top] = longitude(top)
    assert set(by_meridian) == set(G)
    print("All closed triples:", sum(map(len, by_meridian.values())))
    for a, rows in by_meridian.items():
        if MOVED[a] != 4 or MUL[a][a] != ONE:
            continue
        assert rows[a, a, a] == ONE
        # Independent indexing by five-cycles with the two transposed pairs adjacent.
        expected = {r for r in G if r != ONE and power(r, 5) == ONE
                    and MOVED[MUL[r][a]] == 3}
        observed = []
        for top, ell in rows.items():
            if top == (a, a, a):
                continue
            _, b, c = top
            assert ell == a and len(subgroup(top)) == 60
            r = power(MUL[c][MUL[b][a]], 2)
            u = MUL[r][a]
            assert (b, c) == (C[u][a], C[INV[u]][a])
            observed.append(r)
        assert len(observed) == len(expected) == 8 and set(observed) == expected
        assert {C[h][observed[0]] for h in G if C[h][a] == a} == expected
    return by_meridian


def response(longitudes):
    # Work in eighths for all coordinates until the last step.
    singles = tuple(2 * MOVED[x] for x in longitudes)
    pairs = tuple(MOVED[x] + MOVED[y] - MOVED[MUL[x][INV[y]]]
                  for x, y in combinations(longitudes, 2))
    assert all(t in (0, 8) for t in singles + pairs)
    return tuple(t // 8 for t in singles + pairs)


def check_filling(table, n):
    accepted = {}
    intransitive = []
    for a, rows in table.items():
        for action in product(rows, repeat=n + 1):
            ells = tuple(rows[top] for top in action)
            total = ONE
            for ell in ells:
                total = MUL[total][ell]
            if MUL[a][power(total, 15)] != ONE:
                continue
            image = subgroup({x for top in action for x in top})
            if len({P[g][0] for g in image}) != 5:
                intransitive.append(action)
                continue
            accepted[action] = response(ells[:-1])
    assert intransitive == [((ONE,) * 3,) * (n + 1)]
    labeled = len(accepted)
    counts = Counter()
    while accepted:
        action = next(iter(accepted))
        vector = accepted[action]
        orbit = {tuple(tuple(conj[x] for x in top) for top in action) for conj in C}
        assert len(orbit) == len(G)
        for other in orbit:
            actual = accepted.pop(other)
            assert actual == vector
        counts[vector] += 1
    predicted = {}
    for x in product(range(2), repeat=n):
        w = sum(x) | 1
        predicted[x + tuple(i * j for i, j in combinations(x, 2))] = 8 ** (w - 1)
    assert counts == predicted
    print(f"n={n}: {labeled} transitive, {sum(counts.values())} orbits,"
          f" {len(counts)} vectors, fiber size frequencies {dict(sorted(Counter(counts.values()).items()))}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are required")
    table = cap_table()
    for n in range(1, 4):
        check_filling(table, n)
