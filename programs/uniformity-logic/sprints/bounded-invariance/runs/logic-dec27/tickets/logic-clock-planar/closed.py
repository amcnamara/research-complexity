"""Small closed quotients for the two Euler-rule omissions. Python 3."""
from dataclasses import dataclass
from itertools import product

from certificate import euler, faces
from layouts import free, full, inverse, rotations


@dataclass(frozen=True)
class Bits:
    x: bool
    y: bool


def stationary(here, left, right, down, up):
    # The entire payload is constant. Positive sign horizontally, negative
    # vertically, blanks, no heads, a single stationary blank instruction
    # back to its own state, no accepting stop. Any boundary is forbidden.
    if any(t.x or t.y for t in (here, left, right, down, up)):
        raise ValueError("boundary")


def tests(h, v):
    n = len(h)
    moves = list(zip(h, inverse(h), v, inverse(v)))
    for i, row in enumerate(moves):
        assert i not in row
        for a, b in product((0, 1), (2, 3)):
            assert moves[row[a]][b] == moves[row[b]][a]
    distinct = all(len(set(row)) == 4 for row in moves)
    triangle_free = all(not (set(row) & set(moves[u])) for row in moves for u in row)
    return distinct, triangle_free


def planar_split(h, v):
    # Reduce the hub paths to one edge each. Outgoing hubs first.
    n = len(h)
    branches = [[n+i, n+h[i], n+v[i]] for i in range(n)]
    branches += [[i, j, k] for i, (j, k) in enumerate(zip(inverse(h), inverse(v)))]
    g = list(map(set, branches))
    good = []
    for flip in product((False, True), repeat=2*n):
        turns = [row[::-1] if b else row for row, b in zip(branches, flip)]
        if faces(g, turns) == n+2:
            good.append(flip)
    assert len(good) == 2
    return good[0]


def physical(h, v):
    n = len(h)
    letter = Bits(False, False)
    g, cells = free.make([0]*n, list(range(n)), list(range(n)), k=11, seed=350+n)
    ports = [c[2] for c in cells]
    for tip in ports:
        for a, b in ((4, 5), (7, 8)):
            free.change(g, tip[a], tip[b], False)
    for i in range(n):
        free.change(g, ports[i][4], ports[h[i]][7], True)
        free.change(g, ports[i][5], ports[v[i]][8], True)
    assert free.connected(g)
    votes = free.voters(g, [letter], stationary)
    assert votes == {u for _, tail, _ in cells for u in tail}
    assert 2*len(votes) == len(g)
    return g, ports


def extend(g, ports, flip):
    tipset = {t for p in ports for t in p.values()}

    def branch(u):
        prev = None
        for _ in range(11):
            nxt, = [x for x in g[u] - tipset - {prev} if len(g[x]) > 1]
            prev, u = u, nxt
        return u, prev

    turns = list(map(sorted, g))
    for i, p in enumerate(ports):
        for offset, codes in [(0, (3, 4, 5)), (len(ports), (6, 7, 8))]:
            hubs, row = zip(*(branch(p[d]) for d in codes))
            hub, = set(hubs)
            turns[hub] = row[::-1] if flip[offset+i] else row
    return euler(g, turns)


def cubic_double():
    _, (p, _) = full.encode(2, 2)
    pair = (p, p)
    letters = [Bits(i % 2, i//2) for i in range(4)]
    g, cells = full.make(list(range(4)), *pair, 4, seed=277)
    turns, doubles = rotations(g, cells, pair, 2)
    assert not doubles
    for c in cells:
        # The two coincident logical cycles form opposite faces of a cube.
        a, b, t, _ = c.arms[5][0]
        hub, = g[a] - {b, t}
        turns[hub].reverse()
    f = euler(g, turns)
    votes = full.voters(g, letters, stationary)
    assert votes == {u: c.root for c in cells for u in c.votes}
    assert 2*len(votes) == len(g)
    print("cubic double", len(g), f, len(votes))


def main():
    cases = [
        ("double", [i ^ 1 for i in range(4)], [i ^ 2 for i in range(4)], (False, True)),
        ("octahedron", [(i+1) % 6 for i in range(6)], [(i+2) % 6 for i in range(6)],
         (True, False)),
        ("torus", *free.positions(4), (True, True)),
    ]
    for name, h, v, expected in cases:
        assert tests(h, v) == expected
        g, ports = physical(h, v)
        if all(expected):
            # Triangle-free, simple and four-regular logical minor.
            edges = {tuple(sorted((i, j))) for p in (h, v) for i, j in enumerate(p)}
            assert len(edges) == 2*len(h) and len(edges) > 2*len(h)-4
            f = "excluded by Euler"
        else:
            f = extend(g, ports, planar_split(h, v))
            assert f == len(h)+2
        print(name, expected, len(g), f, len(g)//2, flush=True)
    cubic_double()


if __name__ == "__main__":
    main()
