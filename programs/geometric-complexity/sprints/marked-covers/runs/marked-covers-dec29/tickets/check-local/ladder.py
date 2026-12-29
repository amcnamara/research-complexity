"""Finite 3D replay of the ball exchange for a rectangular ladder.

No mesh library. A chart A[i,j] lists the vertices of a square torus in
meridian order i, then fiber order j, or the two coordinates named at a join.
The seam of the two long balls is identified by using the same vertex IDs.
"""

from collections import Counter, defaultdict
from itertools import combinations, count, product
import sys


def cycle(items):
    return zip(items, items[1:] + items[:1])


def rectangle(x, y, w, h):
    return ([(x+i, y) for i in range(w)] + [(x+w, y+j) for j in range(h)]
            + [(x+w-i, y+h) for i in range(w)] + [(x, y+h-j) for j in range(h)])


def grid(x, y, w, h):
    return set(product(range(x, x+w), range(y, y+h)))


def rim(squares):
    edges = Counter(tuple(sorted(e)) for x, y in squares
                    for e in cycle(rectangle(x, y, 1, 1)))
    return {v for e, n in edges.items() if n == 1 for v in e}


def rotate(row, i):
    return row[i:] + row[:i]


def face(table, i, j):
    return tuple(table[a % 4, b % 4] for a, b in rectangle(i, j, 1, 1))


torus = tuple(product(range(4), repeat=2))


class Mesh:
    def __init__(self):
        self.new = count().__next__
        self.names = defaultdict(self.new)
        self.cuts = {}
        self.tets = []
        self.marks = {}

    def diagonals(self, table):
        # The same positive diagonal convention in every external chart.
        for i, j in torus:
            f = face(table, i, j)
            key, diag = tuple(sorted(f)), set(f[::2])
            assert self.cuts.setdefault(key, diag) == diag
        return table

    def prism(self, low, high, centers=None):
        # Cone a small prism only. Its two ends can also be triangles.
        center = self.new()
        sides = [(a, b, d, c) for (a, b), (c, d) in zip(cycle(low), cycle(high))]
        for k, f in enumerate([low, high] + sides):
            if len(f) == 3:
                self.tets.append((center, *f))
            elif k < 2 and centers is not None:
                self.tets.extend((center, centers[k], a, b) for a, b in cycle(f))
            else:
                diag = self.cuts.get(tuple(sorted(f)))
                if (diag is None and min(f) not in f[::2]) or (diag and f[0] not in diag):
                    f = rotate(f, 1)
                if diag:
                    assert set(f[::2]) == diag
                self.tets.extend(((center, f[0], f[1], f[2]), (center, f[0], f[2], f[3])))

    def surface(self, tag, squares, period, holes=(), omit=(), seam=None, back=False):
        # squares x circle. Hole orientations are CCW for +1 and CW for -1.
        def site(p, j):
            return self.names[tag if seam is None else seam(p, j), p, j]

        ports = []
        for x, y, sign in holes:
            ring = rectangle(x, y, 1, 1)[::sign]
            ports.append(self.diagonals({(i, j): site(ring[i], j) for i, j in torus}))

        for p in sorted(squares - {(x, y) for x, y, _ in holes}):
            base = rectangle(*p, 1, 1)
            for j in range(period):
                if j == 0 and p in omit:
                    continue
                k = (j+1) % period
                # Protect the doubled disk against coincident corner diagonals.
                ends = [self.names[tag, "center", p, h] for h in (j, k)] if back else None
                self.prism(tuple(site(r, j) for r in base),
                           tuple(site(r, k) for r in base), ends)
        return site, ports

    def solid(self, surface, n, period):
        # D^2 x polygon, with one axis vertex per polygon vertex.
        axes = [self.new() for _ in range(period)]
        for i, j in product(range(n), range(period)):
            def triangle(h):
                return (surface[i, h], surface[(i+1) % n, h], axes[h])
            self.prism(triangle(j), triangle((j+1) % period))

    def join(self, start, end, word, matrix):
        # X adds the second coordinate to the first, Y the first to the
        # second. Lower case means inverse. Check the UNREDUCED lattice.
        A, B, C, D = 1, 0, 0, 1
        for step, letter in enumerate(word):
            dest = end if step == len(word)-1 else self.diagonals({p: self.new() for p in torus})
            sign = 1 if letter.isupper() else -1
            if letter.upper() == "X":
                A, B = A+sign*C, B+sign*D
                top = {(i, j): dest[(i+j) % 4, j] for i, j in torus}
            else:
                assert letter.upper() == "Y"
                C, D = C+sign*A, D+sign*B
                top = {(i, j): dest[i, (j+i) % 4] for i, j in torus}
            # For a negative step use the very same positive block backwards.
            bottom = start
            if sign == -1:
                bottom = dest
                if letter == "x":
                    top = {(i, j): start[(i+j) % 4, j] for i, j in torus}
                else:
                    top = {(i, j): start[i, (j+i) % 4] for i, j in torus}
            for i, j in torus:
                lo, hi = face(bottom, i, j), face(top, i, j)
                # Positive shear takes the opposite diagonal to a grid edge.
                # These top parallelograms span two triangles of dest.
                key = tuple(sorted(hi))
                assert key not in self.cuts
                self.cuts[key] = set(hi[1::2])
                self.prism(lo, hi)
                del self.cuts[key]
            start = dest
        assert (A, B, C, D) == matrix and A*D-B*C == 1

    def fill(self, chart, word, matrix):
        meridian = self.diagonals({p: self.new() for p in torus})
        self.solid(meridian, 4, 4)
        self.join(meridian, chart, word, matrix)

    def cap(self, idx, chart):
        # A three-holed sphere x circle, then two Seifert fillings.
        # x^3 h = y^5 h^-2 = 1, xyz = 1. At the third hole z maps to
        # the inverse common fiber and h goes to longitude times fiber^15.
        squares = grid(0, 0, 5, 3)
        border = rim(squares)
        front, back = ("cap", idx), ("cback", idx)
        _, (x, y) = self.surface(front, squares, 4, ((1, 1, -1), (3, 1, -1)))
        _, (z,) = self.surface(back, squares, 4, ((2, 1, 1),),
                               seam=lambda p, j: front if p in border else back, back=True)
        self.fill(x, "YXX", (3, 2, 1, 1))
        self.fill(y, "yyxx", (5, -2, -2, 1))
        self.join(z, chart, "XyX"+"Y"*15, (0, 1, -1, 15))

def ladder(width, mesh=None):
    assert width >= 0
    if mesh is None:
        mesh = Mesh()
    # Two rails and every rung are marked. The rails and the initial rung
    # form the tree. The ith later rung closes a square on its predecessor.
    nodes = [(10*i+5, 5+10*j) for i in range(width+1) for j in range(2)]
    tree, edges = set(), []
    for x, y in nodes:
        tree |= grid(x-4, y-4, 8, 8)
        if x > 5:
            tree |= grid(x-6, y-1, 2, 2)
            edges.append(((x-10, y), (x, y), (x//10) % 2))
        if y == 5:
            edges.append(((x, y), (x, y+10), 2))
            if x == 5:
                tree |= grid(x-1, y+4, 2, 2)
    border = rim(tree)
    tree_vertices = {p for a in tree for p in rectangle(*a, 1, 1)}

    # After parallel surgery the holed disk has all its inner holes filled.
    # Keep the outer binding. Remove the tree ball tree x [0,1].
    w = 10*(width+1)
    exterior, _ = mesh.surface("W", grid(0, 0, w, 20), 8, omit=tree)
    outer = rectangle(0, 0, w, 20)
    mesh.solid({(j, i): exterior(p, j) for i, p in enumerate(outer) for j in range(8)},
               8, len(outer))

    # Glue to a second copy of the tree-ball boundary. The receiving surface
    # consists of front and back copies of the thick tree disk, with holes.
    def front(p, j):
        assert p in tree_vertices
        return "W" if j in (0, 1) else "front"

    mesh.surface("front", tree, 4, omit=tree, seam=front)
    holes = [(x, y-1 if y == 5 else y, 1) for x, y in nodes]
    holes += [(2, 7, 1), (7, 7, 1)]  # parity cap, final filling
    back, charts = mesh.surface("back", tree, 4, holes,
                                seam=lambda p, j: front(p, j) if p in border else "back",
                                back=True)
    for i, chart in enumerate(charts[:-1]):
        mesh.cap(i, chart)
    mesh.fill(charts[-1], "Y"+"X"*14, (15, 14, 1, 1))

    def offset(v, dx, dy):
        x, y = v
        return x+dx, y+(dy if y == 5 else -dy)

    ring = rectangle(-3, -3, 6, 4)
    for v in nodes:
        mesh.marks[v] = [back(offset(v, *p), 0) for p in ring]

    def around(v, c):
        # Remove one side of the rectangular loop and run out to its ports.
        a = 2*c
        arc = [offset(v, *p) for p in reversed(rotate(ring, a+1))]
        def stalk(dx):
            p = offset(v, dx, -4)
            assert p in border
            return [back(p, k) for k in range(1, c+2)]
        return stalk(a-3) + [back(p, c+1) for p in arc] + stalk(a-2)[::-1]

    def lane(u, v, c, side):
        # Same height is used only for a matching. Other port columns are
        # avoided by moving one row off the exposed rim before turning.
        j = 2 + 2*c + side
        dx = 2*c-3+side

        def tail(v):
            p = offset(v, dx, -4)
            assert exterior(p, 1) == back(p, 1)
            vertices = [exterior(p, k) for k in range(1, j+1)]
            step = 1 if dx < 0 else -1
            vertices += [exterior(offset(v, i, -3), j) for i in range(dx, 0, step)]
            vertices += [exterior(offset(v, 0, i), j) for i in range(-3, 0)]
            return vertices

        x, y = u
        middle = [(x+i, y) if c != 2 else (x, y+i) for i in range(11)]
        return tail(u) + [exterior(p, j) for p in middle] + tail(v)[::-1]

    for u, v, c in edges:
        pieces = (around(u, c), lane(u, v, c, 1), around(v, c)[::-1], lane(u, v, c, 0)[::-1])
        assert all(a[-1] == b[0] for a, b in cycle(pieces))
        mesh.marks[u, v] = [p for piece in pieces for p in piece[:-1]]
    assert len(mesh.marks) == 5*width+3
    return mesh

def check(mesh):
    # Facet pairing with orientations, connectedness and all vertex links.
    tets = [tuple(sorted(t)) for t in mesh.tets]
    assert len(set(tets)) == len(tets)
    inc = defaultdict(list)
    paired, dual = {}, [[None]*4 for _ in tets]
    edges = set()
    for i, t in enumerate(tets):
        assert len(set(t)) == 4
        edges.update(combinations(t, 2))
        for k, v in enumerate(t):
            inc[v].append(i)
            f = t[:k] + t[k+1:]
            if f in paired:
                previous = paired[f]
                assert previous is not None
                j, a = previous
                paired[f] = None
                sign = -1 if (k+a) % 2 == 0 else 1
                dual[i][k], dual[j][a] = (j, sign), (i, sign)
            else:
                paired[f] = i, k
    assert all(v is None for v in paired.values()), [f for f, v in paired.items() if v][:5]
    orientation = {0: 1}
    todo = [0]
    for i in todo:
        for j, s in dual[i]:
            if j not in orientation:
                todo.append(j)
                orientation[j] = s*orientation[i]
            assert orientation[j] == s*orientation[i]
    assert len(todo) == len(tets)
    for v, star in inc.items():
        nbrs = {x for i in star for x in tets[i] if x != v}
        assert 2*len(nbrs)-len(star) == 4  # link Euler characteristic two
        # Link triangles are connected across edges, including at seams.
        reached, todo = {star[0]}, [star[0]]
        for i in todo:
            for k, (j, _) in enumerate(dual[i]):
                if tets[i][k] != v and j not in reached:
                    reached.add(j)
                    todo.append(j)
        assert len(reached) == len(star)
    used = set()
    for mark in mesh.marks.values():
        assert len(mark) == len(set(mark)) >= 3 and used.isdisjoint(mark)
        used.update(mark)
        assert all(tuple(sorted(e)) in edges for e in cycle(mark))
    print("vertices, tetrahedra, max star, marks, max length",
          len(inc), len(tets), max(map(len, inc.values())),
          len(mesh.marks), max(map(len, mesh.marks.values())), flush=True)
    return paired, edges


def homology(triangles, edges):
    # Collapse a maximal tree and triangularize the signed face rows over
    # Z. Euclidean row operations preserve the row lattice. Require all final pivots to be units.
    adj = defaultdict(list)
    for u, v in sorted(edges):
        adj[u].append(v)
        adj[v].append(u)
    tree, order = set(), {next(iter(adj)): 0}
    todo = list(order)
    for u in todo:
        for v in adj[u]:
            if v not in order:
                order[v] = len(todo)
                todo.append(v)
                tree.add(tuple(sorted((u, v))))
    assert len(order) == len(adj)
    chords = sorted(edges - tree, key=lambda e: tuple(sorted(map(order.get, e), reverse=True)))
    var = {e: i for i, e in enumerate(chords)}
    rows = {}
    for a, b, c in triangles:
        r = {var[e]: s for e, s in [((a, b), 1), ((b, c), 1), ((a, c), -1)] if e in var}
        while r:
            i = max(r)
            if r[i] < 0:
                r = {j: -v for j, v in r.items()}
            if i not in rows:
                rows[i] = r
                break
            p = rows[i]
            if r[i] < p[i]:
                p, r = r, p
                rows[i] = p
            quotient = r[i] // p[i]
            for j, v in p.items():
                r[j] = r.get(j, 0) - quotient*v
                if r[j] == 0:
                    del r[j]
    units = sum(row[i] == 1 for i, row in rows.items())
    print("integral unit pivots", units, "of", len(var), flush=True)
    assert units == len(var)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for m in map(int, sys.argv[1:] or ["0", "1", "3"]):
        print("ladder squares", m, flush=True)
        homology(*check(ladder(m)))
