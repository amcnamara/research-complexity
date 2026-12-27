"""Check the size-preserving port code, reading only unmarked local views."""
from itertools import product
from random import Random
from glue import ball, edge


def parameters(q):
    assert q >= 10
    k = q + 10
    b = 3*k // 4
    t = 16*k - 8*b + 11
    assert (b-10)**2 >= q and t >= 6*(2*b+1)
    return k, b, t


def make(q, side, letter, seed):
    # Even letters stand for corners in this fixture, independently of q.
    k, b, t = parameters(q)
    g = []
    cells = {}

    def new():
        g.append(set())
        return len(g)-1

    def path(x, steps, tooth=None):
        for d in range(1, steps+1):
            y = new()
            edge(g, x, y)
            x = y
            if d == tooth:
                edge(g, x, new())
        return x

    for row, col in product(range(side), repeat=2):
        j = letter if (row, col) == (0, 0) else (2*(row+col) % (q-q%2))+1
        i, h = divmod(j, b-10)
        root, hor, ver = new(), new(), new()
        if j % 2 == 0:
            fork = path(root, t-2)
            edge(g, fork, new())
            edge(g, fork, new())
        else:
            path(root, t)
        edge(g, path(root, b, 2), path(hor, b, 3))
        edge(g, path(root, b, 9+i), path(ver, b, 9+h))
        cells[row, col] = (path(hor, b, 4), path(hor, b, 5),
                           path(ver, b, 7), path(ver, b, 8))
    for (row, col), (out, _, up, _) in cells.items():
        edge(g, out, cells[row, (col+1) % side][1])
        edge(g, up, cells[(row+1) % side, col][3])
    assert len(g) == 2*(8*k+11)*side**2
    names = list(range(len(g)))
    Random(seed).shuffle(names)
    adj = [set() for _ in names]
    for x in range(len(g)):
        adj[names[x]] = {names[y] for y in g[x]}
    return adj


def hub(g, x):
    return len(g[x]) == 3 and all(len(g[y]) > 1 for y in g[x])


def links(g, x, b):
    # Reconstruct paths by ignoring individual side leaves. The first
    # b positions distinguish the tail from a hub-to-hub path.
    out = {}
    for y in g[x]:
        marks = []
        prev, curr = x, y
        for i in range(1, 2*b+1):
            rest = g[curr] - {prev}
            leaves = {z for z in rest if len(g[z]) == 1}
            if leaves:
                assert len(leaves) == 1
                marks.append(i)
            prev, curr = curr, (rest - leaves).pop()
        if marks:
            assert len(marks) == 2 and hub(g, curr)
            a, d = marks[0], 2*b+1-marks[1]
            assert 2 <= a <= b-2 and 2 <= d <= b-2 and a not in out
            out[a] = (curr, d)
        else:
            assert 0 not in out
            out[0] = (y, None)
    return out


def tree_shape(g, x):
    assert sum(map(len, g.values())) == 2*(len(g)-1)

    def read(u, prev):
        return tuple(sorted(read(v, u) for v in g[u] if v != prev))

    return read(x, None)


def read_graph(q, adj):
    _, b, t = parameters(q)
    forks, letters = [], {}
    horiz, vert = {}, {}
    for x, nbr in enumerate(adj):
        if len(nbr) != 3:
            continue
        if sum(len(adj[u]) == 1 for u in nbr) == 2:
            forks.append(tree_shape(ball(adj, x, t+2), x))
        if not hub(adj, x):
            continue
        g = ball(adj, x, t+2)
        m = links(g, x, b)
        if 0 not in m:
            continue
        a, = set(m) - {0, 2}
        v, d = m[a]
        h, other = m[2]
        assert other == 3 and a >= 9 and d >= 9
        j = (a-9)*(b-10) + d-9
        assert j < q
        letters[x] = j
        prev, curr = x, m[0][0]
        for _ in range(1, t-2 if j % 2 == 0 else t):
            nxt, = g[curr] - {prev}
            prev, curr = curr, nxt
        ends = g[curr] - {prev}
        assert len(ends) == (2 if j % 2 == 0 else 0) and all(g[u] == {curr} for u in ends)
        hh, vv = links(g, h, b), links(g, v, b)
        assert hh[3] == (x, 2) and vv[d] == (x, a)
        assert hh[4][1] == 5 and vv[7][1] == 8
        horiz[x] = links(g, hh[4][0], b)[3][0]
        nxt = links(g, vv[7][0], b)
        code, = set(nxt) - {7, 8}
        vert[x] = nxt[code][0]
    assert set(horiz.values()) == set(letters) == set(vert.values())
    assert all(horiz[vert[x]] == vert[horiz[x]] for x in letters)
    assert len(forks) == sum(j % 2 == 0 for j in letters.values())
    return forks, list(letters.values())


if __name__ == "__main__":
    count = vertices = 0
    for q in (10, 11, 16, 37):
        shapes = set()
        for j in range(q):
            side = 1 + j % 3
            g = make(q, side, j, j+11)
            fs, ls = read_graph(q, g)
            assert len(fs) == (1 if j % 2 == 0 else 0) and j in ls and len(ls) == side**2
            shapes.update(fs)
            count += 1
            vertices += len(g)
        assert len(shapes) == 1
        a = make(q, 2, 0, 1234)
        double = a + [{v+len(a) for v in nbr} for nbr in a]
        fs, _ = read_graph(q, double)
        assert len(fs) == 2 and set(fs) == shapes
    print(count, "graphs,", vertices, "vertices, and four doubled controls")
