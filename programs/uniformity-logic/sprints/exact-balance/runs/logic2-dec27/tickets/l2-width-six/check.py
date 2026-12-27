"""Replay the distance-three test and the finite square filter in proof.md.

Python 3.12+, standard library. The observation routine uses adjacency sets,
vertex colours and breadth-first search only. It never sees the generating
permutations or logical coordinates.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from typing import NamedTuple


class Letter(NamedTuple):
    X: bool
    Y: bool
    sign: int
    digit: int
    p: int
    left: int
    right: int


class Record(NamedTuple):
    here: Letter
    east: Letter
    west: Letter
    north: Letter
    south: Letter


class Colour(NamedTuple):
    white: bool
    phase: int
    record: Record


def signs(a, b, first, cut):
    if first and a == 1:
        return False
    if cut:
        return a != -1
    return (a, b) in {(-1, -1), (-1, 0), (0, 1), (1, 1)}


def legal(record):
    t, h, _, v, _ = record
    q = 1 if t.p == 2 else 3
    assert 1 <= t.digit <= 6 and t.p in {1, 2}
    assert -1 <= t.left <= 2 and -1 <= t.right <= 2
    return (t.X == v.X and t.Y == h.Y
            and signs(t.sign, h.sign, t.X, h.X)
            and signs(-t.sign, -v.sign, t.Y, v.Y)
            and (h.X or (t.p == h.p and t.right == h.left))
            and (v.Y or t.p * t.digit - q * v.digit == t.right - t.left))


def star_ok(c, centre, neighbours):
    white, phase, record = centre
    if len(neighbours) != 3 or any(m.white == white for m in neighbours):
        return False
    sign = -1 if white else 1
    ports = {(sign * (m.phase - phase)) % c: m.record for m in neighbours}
    if ports.keys() != {0, 1, 4} or ports[0] != record:
        return False
    if white:
        return True
    if phase == c - 1:
        if record.east != ports[1].here or ports[1].west != record.here:
            return False
    elif record != ports[1]:
        return False
    if phase == 0 and (record.north != ports[4].here or ports[4].south != record.here):
        return False
    return legal(record)


def third(g, x):
    seen = {x}
    layer = {x}
    for _ in range(3):
        layer = {z for y in layer for z in g[y]} - seen
        seen.update(layer)
    return layer


def histogram(g, colours):
    return Counter((u, tuple(sorted(colours[y] for y in g[x])), len(third(g, x)) == 9)
                   for x, u in enumerate(colours))


def scores(c, hist):
    failures = corners = changes = 0
    for (u, neighbours, nine), count in hist.items():
        if not star_ok(c, u, neighbours):
            failures += count
        elif not u.white and not nine:
            changes += count
        t = u.record.here
        if not u.white and u.phase == 0 and t.X and t.Y:
            corners += count
    # Split f into star failures and extra bit failures on good stars.
    return failures, changes, corners


def weight(scores):
    bad_stars, bad_bits, corners = scores
    return 2 * (bad_stars + bad_bits) + corners


def graph(H, V):
    n = len(H)
    g = [set() for _ in range(2*n)]
    for x in range(n):
        for z in (x, H[x], V[x]):
            g[x].add(n+z)
            g[n+z].add(x)
    assert all(len(row) == 3 for row in g)
    return g


def phases(c, h, v):
    # Pair index c*z+i belongs to cell z at phase i.
    n = c * len(h)
    H = [(x+1 if x % c < c-1 else c*h[x//c]) for x in range(n)]
    V = [c*v[x//c]+x % c for x in range(n)]
    for _ in range(4):
        V = [H[x] for x in V]
    return H, V


def square(side, skew=False, unmarked=False):
    n = side * side
    h, v, letters = [], [], []
    a = Fraction(1)
    for row in range(side):
        p, q = (2, 1) if a <= 3 else (1, 3)
        b = p * a / q
        floors = [int(j*a) for j in range(side+1)]
        carries = [p * floors[j] - q * int(j*b) for j in range(side+1)]
        for col in range(side):
            nextrow = (row + int(skew and col == side-1)) % side
            h.append(nextrow * side + (col+1) % side)
            v.append(((row+1) % side) * side + col)
            if unmarked:
                # With no carry equation this would pass all local checks.
                letters.append(Letter(False, False, 1, 1, 2, 0, 0))
            else:
                s = int(col > row) - int(col < row)
                letters.append(Letter(col == 0, row == 0, s, floors[col+1] - floors[col],
                                      p, carries[col], carries[col+1]))
        a = b
    ih, iv = [None]*n, [None]*n
    for i in range(n):
        ih[h[i]], iv[v[i]] = i, i
    return h, v, [Record(letters[i], letters[h[i]], letters[ih[i]],
                         letters[v[i]], letters[iv[i]]) for i in range(n)]


def fixture(c, side, **options):
    h, v, records = square(side, **options)
    H, V = phases(c, h, v)
    colours = [Colour(white, phase, record)
               for white in (False, True) for record in records for phase in range(c)]
    return graph(H, V), colours, H, V


def small_frames():
    # Two pairs at each phase. Rename within each phase to normalize H
    # between phases 0..c-1. The wrap and every V crossing can still flip.
    c = 13
    tested = accepted = 0
    for wrap, mask in product(range(2), range(1 << c)):
        H = [2*((i+1) % c) + (z ^ (wrap if i == c-1 else 0))
             for i in range(c) for z in range(2)]
        V = [2*((i+4) % c) + (z ^ (mask >> i & 1))
             for i in range(c) for z in range(2)]
        g = graph(H, V)
        sizes = [len(third(g, x)) for x in range(2*c)]
        assert min(sizes) >= 9
        commutes = all(H[V[x]] == V[H[x]] for x in range(2*c))
        assert (max(sizes) == 9) == commutes
        tested += 1
        accepted += int(commutes)
    assert accepted == 4
    print("Two pairs per phase, frames / commuting:", tested, accepted)


def tree_view(g, colours, x):
    # Canonical coloured induced two-ball in a cubic graph of girth >= 6.
    vertices = {x} | g[x] | {z for y in g[x] for z in g[y]}
    assert len(vertices) == 10
    assert sum(len(g[y] & vertices) for y in vertices) == 18
    branches = [(colours[y], tuple(sorted(colours[z] for z in g[y] - {x})))
                for y in g[x]]
    return colours[x], tuple(sorted(branches))


def switch(c, side):
    g, colours, H, V = fixture(c, side)
    before = [tree_view(g, colours, x) for x in range(len(g))]
    seen = {}
    for x in range(0, len(H), c):
        if before[x] in seen:
            y = seen[before[x]]
            break
        seen[before[x]] = x
    else:
        raise AssertionError("need repeated phase-zero view")
    H[x], H[y] = H[y], H[x]
    changed = graph(H, V)
    for i, view in enumerate(before):
        assert tree_view(changed, colours, i) == view
    bad_stars, bad_bits, k = scores(c, histogram(changed, colours))
    assert bad_stars == 0 and bad_bits > 0 and k == 1
    print("Switch, identical two-balls / black bit failures:", len(g), bad_bits)


def main():
    vertices = 0
    cases = 0
    for c, s in product((13, 14, 99), (1, 2, 3, 4, 5, 11)):
        g, colours, _, _ = fixture(c, s)
        hist = histogram(g, colours)
        assert sum(hist.values()) == len(g) == 2*c*s*s
        assert scores(c, hist) == (0, 0, 1)
        vertices += len(g)
        cases += 1
    print("Squares / vertices:", cases, vertices)

    c = 13
    good = histogram(*fixture(c, 3)[:2])
    second = histogram(*fixture(c, 2)[:2])
    skew = histogram(*fixture(c, 3, skew=True)[:2])
    no_cuts = histogram(*fixture(c, 2, unmarked=True)[:2])
    extra = scores(c, good + no_cuts)
    shifted = scores(c, skew)
    double = scores(c, good + second)
    assert weight(scores(c, good)) == 1 and weight(scores(c, Counter())) == 0
    assert extra[0] > 0 and extra[2] == 1 and shifted[0] > 0 and shifted[2] == 1
    assert double == (0, 0, 2)
    print("Extra orbit / shifted seam / two squares, (star, bit, corners):",
          extra, shifted, double)

    switch(c, 13)
    # c=12 is outside the claim. On one cell, -4 and 8 agree modulo 12.
    g, _, H, V = fixture(12, 1)
    assert H[V[0]] == V[H[0]] and len(third(g, 0)) == 8
    print("Below threshold, c=12, side=1, third layer:", len(third(g, 0)))
    small_frames()


if __name__ == "__main__":
    main()
