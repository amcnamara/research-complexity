"""Finite tests of the port-graph surgery and the placement count.
Generate the actual finite balls lazily, with an illustrative alphabet and radius.
"""
from itertools import product

# Slots within a cell are triples (arm, offset, leaf-bit).
# Arm -1 names hubs by offset, arm 8 the tail, and arms 0..7 have side leaves.
A = 14
C = 3 + 8*(A+1)
S = 1_000_003
R = 230
K = 7
T = 3
BAND = (2*R+1)*K
U = 2*BAND+1
DEL = T*U+1
assert S-DEL-1 >= 2*K*(DEL+2*R)
HUBS = (0, 0, 1, 1, 1, 2, 2, 2)
TIP = ((2, 0, 0), (5, 0, 0), (0, 0, 0), (4, 1, 0),
       (3, -1, 0), (1, 0, 0), (7, 0, 1), (6, 0, -1))


def present(piece, y, start):
    if piece == 0:
        return not (start <= y < start+DEL)
    return min(y, S-y) <= BAND


def adjacent(v, start):
    piece, x, y, a, i, leaf = v
    base = piece, x, y
    assert present(piece, y, start)
    if a == -1:
        for arm, hub in enumerate(HUBS):
            if hub == i:
                yield base + (arm, 1, 0)
        if i == 0:
            yield base + (8, 1, 0)
        return
    if leaf:
        yield base + (a, i, 0)
        return
    if i == 1:
        yield base + (-1, 0 if a == 8 else HUBS[a], 0)
    else:
        yield base + (a, i-1, 0)
    if a == 8:
        if i < C - (x == y == 0):
            yield base + (a, i+1, 0)
        return
    code = (2, 9+(x+3*y) % 4, 3, 4, 5, 6, 7, 8)[a]
    if i == code:
        yield base + (a, i, 1)
    if i < A:
        yield base + (a, i+1, 0)
    else:
        b, dx, dy = TIP[a]
        if present(piece, (y+dy) % S, start):
            yield (piece, (x+dx) % S, (y+dy) % S, b, A, 0)


def ball(v, start):
    reached = frontier = {v}
    for _ in range(R):
        frontier = {w for z in frontier for w in adjacent(z, start)}-reached
        reached.update(frontier)
    # Local names are all the slots with copy number suppressed.
    edges = set()
    for z in reached:
        adj = set(adjacent(z, start))
        assert 1 <= len(adj) <= 3
        for w in adj:
            if w in reached:
                assert z in set(adjacent(w, start))
                edges.add((min(z[1:], w[1:]), max(z[1:], w[1:])))
    return {z[1:] for z in reached}, edges


def ports():
    # Three active groups include a corner, a wrap, opposite tips,
    # overlapping balls, and roots tied to row 0 across copies. One group remains in the main part.
    roots = [(0, 0, -1, 0, 0), (0, 0, 8, C-1, 0),
             (0, S-1, 6, A, 0), (3500, S-1, -1, 0, 0),
             (7000, 0, -1, 0, 0), (7001, 0, 4, A, 0),
             (17000, S//2, -1, 0, 0)]
    group = [0, 0, 0, 1, 2, 2, 3]
    assert len(roots) == K
    original = [ball((0,)+v, S+1) for v in roots]
    assert original[0][0] & original[2][0]
    assert original[4][0] & original[5][0]
    for i, j in product(range(K), repeat=2):
        if group[i] != group[j]:
            assert original[i][0].isdisjoint(original[j][0])
    start = S//3
    images = set()
    for copies in product(range(1, T+1), repeat=3):
        destinations = copies+(0,)
        mapping = {}
        for g, v, expected in zip(group, roots, original):
            z = (destinations[g],)+v
            assert ball(z, start) == expected
            for name in expected[0]:
                assert mapping.setdefault(name, z[0]) == z[0]
        images.add(tuple(mapping[v] for v in roots))
    assert len(images) == T**3
    # At each exposed tip the missing join leaves a leaf at depth A.
    for piece, y in [(0, start-1), (1, BAND)]:
        z = (piece, 0, y, 6, A, 0)
        assert len(list(adjacent(z, start))) == 1
    cells = S*S
    kept = 2*C*(cells-S*DEL)-1
    extra = T*(2*C*S*U-1)
    assert 2*C*cells-1-kept-extra == 2*C*S+T
    print("port balls", K*len(images), "copy choices", len(images),
          "named vertices", len(mapping))


def deletions():
    count = 0
    s, r, width = 101, 2, 6
    starts = range(1, s-width)
    for y, z in product(range(s), repeat=2):
        exposed = {(a+t) % s for a in (y, z) for t in range(-r, r+1)}
        live = sum(exposed.isdisjoint(range(i, i+width)) for i in starts)
        assert len(starts)-live <= 2*(width+2*r)
        assert 2*live >= len(starts)
        count += 1
    print("cyclic deletion bounds", count)


if __name__ == "__main__":
    ports()
    deletions()
