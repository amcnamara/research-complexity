"""Finite checks of the protected core, independent of the host proof."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache


def span(vectors):
    data = {0}
    for v in vectors:
        data |= {w ^ v for w in data}
    return frozenset(data)


def powerset(values):
    values = list(values)
    for mask in range(1 << len(values)):
        yield frozenset(a for i, a in enumerate(values) if mask >> i & 1)


@lru_cache(None)
def directions(row):
    return span(a ^ b for a in row for b in row)


@lru_cache(None)
def hull(row):
    return frozenset(a ^ d for a in row for d in directions(row))


def local():
    lines = set()
    flats = set()
    for x in powerset(range(8)):
        space = directions(x)
        lines.add(space)
        flats.add(hull(x))
        short = {v for v in space if 1 <= v.bit_count() <= 2}
        if short:
            assert span(short) == space
    assert len(lines) == 16 and len(flats) == 52
    assert span([8, 7]) != span(z for z in span([8, 7]) if z.bit_count() <= 2)
    print("three-bit lists, spaces, hulls", 256, len(lines), len(flats))
    return lines, flats


def join(components, e, f):
    a, b = components[e], components[f]
    if a != b:
        for i, x in enumerate(components):
            if x == b:
                components[i] = a


def gate(rows, spaces, incident, mate, m):
    active = {v for v, s in enumerate(spaces)
              if any(1 <= a.bit_count() <= 2 for a in s)}
    for _ in range(len(rows)):
        active = {v for v in active if all(
            (1 << i) in spaces[v] or mate[v, e] in active
            for i, e in enumerate(incident[v]))}
    absent = [v for v, row in enumerate(rows) if 0 not in row]
    if len(absent) != 1 or absent[0] not in active:
        return True, False
    defect = absent[0]
    ground = m
    comp = list(range(m+1))
    for v, coords in enumerate(incident):
        for i, e in enumerate(coords):
            if (1 << i) in spaces[v]:
                join(comp, e, ground)
            for j in range(i):
                if 1 << i | 1 << j in spaces[v]:
                    join(comp, e, coords[j])
    for a in rows[defect]:
        parity = 0
        for i, e in enumerate(incident[defect]):
            if a >> i & 1:
                parity ^= 1 << comp[e]
        if not parity & ~(1 << comp[ground]):
            return True, True
    return False, True


def setup(edges, n):
    incident = [[] for _ in range(n)]
    mate = {}
    for e, (u, v) in enumerate(edges):
        incident[u].append(e)
        incident[v].append(e)
        mate[u, e] = v
        mate[v, e] = u
    return incident, mate


def complete(lines, flats):
    edges = list(combinations(range(4), 2))
    incident, mate = setup(edges, 4)
    # A direct truth table of assignments on the six edges.
    masks = {}
    for v, col in enumerate(incident):
        for row in flats:
            masks[v, row] = sum(1 << y for y in range(64) if
                                sum((y >> e & 1) << i for i, e in enumerate(col)) in row)
    counts = Counter()
    for x in product(flats, lines, lines, lines):
        word = (1 << 64) - 1
        for i, row in enumerate(x):
            word &= masks[i, row]
        accept, guarded = gate(x, (directions(x[0]), *x[1:]), incident, mate, 6)
        assert not word or accept
        if guarded:
            assert bool(word) == accept
        counts["cases"] += 1
        counts["coherent"] += bool(word)
        counts["guarded"] += guarded
        counts["rejected"] += not accept
    print("K4", dict(counts))


def placements():
    # A triangle and three attached three-vertex paths. Fill each
    # degree to three by pairing the exposed positions cyclically.
    edges = [(0, 1), (1, 2), (2, 0)]
    for i in range(3):
        v = 3+3*i
        edges.extend([(i, v), (v, v+1), (v+1, v+2)])
    edges.extend([(3, 6), (4, 9), (7, 10), (5, 8), (8, 11), (11, 5)])
    incident, mate = setup(edges, 12)
    assert all(len(c) == 3 for c in incident)
    cases = 0
    for lengths in product(range(1, 4), repeat=3):
        for states in product((-1, 0, 1), repeat=3):
            rows = []
            for i in range(3):
                z = states[i]
                rows.append(frozenset(x for x in range(8)
                            if (z != -1 or x < 4) and
                            ((x & (7 if z == 1 else 3)).bit_count() % 2 == (i == 0))))
            for length in lengths:
                for j in range(3):
                    if j >= length:
                        rows.append(frozenset({0}))
                    else:
                        mask = 3 if j+1 < length else 1
                        rows.append(frozenset(x for x in range(8) if
                                             (x & mask).bit_count() % 2 == 0))
            assert gate(rows, list(map(directions, rows)), incident, mate, 18) == (False, True)
            # The demand row still contains a unit. Keeping just that
            # unit breaks the guard without restoring coherence.
            rows[0] = frozenset({1})
            assert gate(rows, list(map(directions, rows)), incident, mate, 18) == (True, False)
            cases += 1
    print("placed failures, guard losses", cases, cases)


if __name__ == "__main__":
    complete(*local())
    placements()
