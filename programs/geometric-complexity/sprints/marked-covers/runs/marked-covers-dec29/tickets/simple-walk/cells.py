"""Triangulated patches, cut handlebodies, and products of punctured spheres."""
from collections import defaultdict, deque
from itertools import count

from network import edge


def loop(xs):
    return zip(xs, xs[1:] + xs[:1])


def fan(v, ring):
    return [(v, a, b) for a, b in loop(ring)]


def border(tris):
    by_edge = defaultdict(list)
    for i, t in enumerate(tris):
        for a, b in loop(t):
            by_edge[edge(a, b)].append((i, a, b))
    assert all(len(row) in (1, 2) for row in by_edge.values())
    return by_edge


def oriented(tris):
    """Coherently orient a connected surface and return oriented rim edges."""
    sides = border(tris)
    adj = defaultdict(list)
    for value in sides.values():
        if len(value) == 2:
            (i, x, _), (j, y, _) = value
            adj[i].append((j, x == y))
            adj[j].append((i, x == y))
    flip = {0: False}
    todo = [0]
    while todo:
        i = todo.pop()
        for j, swap in adj[i]:
            if j not in flip:
                flip[j] = flip[i] ^ swap
                todo.append(j)
            assert flip[j] == flip[i] ^ swap
    assert len(flip) == len(tris)
    rim = set()
    for row in sides.values():
        if len(row) == 1:
            i, a, b = row[0]
            rim.add((b, a) if flip[i] else (a, b))
    return rim


def forward(rim, orientation):
    a, b = rim[:2]
    assert (a, b) in orientation or (b, a) in orientation
    return (a, b) in orientation


def reverse(rim):
    return [rim[0], *rim[:0:-1]]


def path(tris, start, end, avoid):
    forbidden = set(avoid)-{start, end}
    adj = defaultdict(list)
    for t in tris:
        for a, b in loop(t):
            adj[a].append(b)
            adj[b].append(a)
    seen = {start: None}
    q = deque([start])
    while q:
        a = q.popleft()
        if a == end:
            out = []
            while a is not None:
                out.append(a)
                a = seen[a]
            return out[::-1]
        for b in adj[a]:
            if b not in seen and b not in forbidden:
                seen[b] = a
                q.append(b)
    raise ValueError("no internal seam")


class Mesh:
    def __init__(self, emit, projection=None):
        self.emit = emit
        self.ids = count()
        self.projection = projection
        self.anchor = None

    def fresh(self):
        v = next(self.ids)
        if self.projection is not None:
            assert self.anchor is not None
            self.projection[v] = self.anchor
        return v

    def cone(self, tris):
        v = self.fresh()
        for t in tris:
            self.emit((v, *t))
        return v

    def strip(self, xs, ys):
        """Annulus with the indicated correspondence of traversal directions."""
        i = j = 0
        n, m = len(xs), len(ys)
        tris = []
        while i < n or j < m:
            a, b = xs[i % n], ys[j % m]
            if (i+1)*m <= (j+1)*n:
                i += 1
                tris.append((a, b, xs[i % n]))
            else:
                j += 1
                tris.append((a, b, ys[j % m]))
        return tris

    def handle(self, tris, cuts, terminals=()):
        """Cut into a sphere, give its two cap copies a collar, cone it.

        Return vertex list of the through arc if terminals are supplied.
        """
        if not cuts:
            tip = self.cone(tris)
            return [terminals[0], tip, terminals[1]] if terminals else []
        cut = {edge(a, b) for cycle in cuts for a, b in loop(cycle)}
        assert sum(map(len, cuts)) == len(set(v for c in cuts for v in c))
        sides = border(tris)
        assert all(len(row) == 2 for row in sides.values()) and cut <= sides.keys()
        # One copy per sector at a cut vertex, one elsewhere.
        adj = defaultdict(list)
        for e, ((i, _, _), (j, _, _)) in sides.items():
            if e not in cut:
                for a in e:
                    adj[i, a].append((j, a))
                    adj[j, a].append((i, a))
        lift, proj = {}, {}
        for i, t in enumerate(tris):
            for a in t:
                if (i, a) not in lift:
                    x = self.fresh()
                    proj[x] = a
                    lift[i, a] = x
                    stack = [(i, a)]
                    while stack:
                        for v in adj[stack.pop()]:
                            if v not in lift:
                                lift[v] = x
                                stack.append(v)
        shell = [tuple(lift[i, a] for a in t) for i, t in enumerate(tris)]
        for cycle in cuts:
            center = self.fresh()
            a, b = cycle[:2]
            for i, _, _ in sides[edge(a, b)]:
                ring = [lift[i, a]]
                for u, v in loop(cycle):
                    j, = [k for k, _, _ in sides[edge(u, v)] if lift[k, u] == ring[-1]]
                    ring.append(lift[j, v])
                assert ring[0] == ring.pop()
                cap = self.fresh()
                proj[cap] = center
                shell.extend(fan(cap, ring))
        assert len(set(proj)) - len(border(shell)) + len(shell) == 2
        for t in shell:
            A, B, C = sorted(t, key=proj.get)
            a, b, c = proj[A], proj[B], proj[C]
            self.emit((a, b, c, C))
            self.emit((a, b, B, C))
            self.emit((a, A, B, C))
        tip = self.cone(shell)
        if terminals:
            x, y = terminals
            X, = [u for u in proj if proj[u] == x]
            Y, = [u for u in proj if proj[u] == y]
            return [x, X, tip, Y, y]
        return []

    def contour(self, surface, rims):
        """One end of a punctured sphere product, with a chain of cuts."""
        # Allocate a fresh copy and a collar. Use a disk along an edge-dual
        # spanning tree touching each hole on exactly its first edge.
        copies = {x: self.fresh() for x in sorted({x for t in surface for x in t})}
        top = [[copies[x] for x in ring] for ring in rims]
        contact = {edge(*ring[:2]): i for i, ring in enumerate(top)}
        dual = defaultdict(list)
        for e, row in border(surface).items():
            if len(row) == 2:
                i, j = row[0][0], row[1][0]
                dual[i].append((j, e))
                dual[j].append((i, e))
        seen = {0}
        todo = deque([0])
        seams = {}
        while todo:
            for j, (a, b) in dual[todo.popleft()]:
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
                    seams[copies[a], copies[b]] = self.fresh(), self.fresh()
        assert len(seen) == len(surface)
        walls, disk, face = {}, [], []
        for t in surface:
            inner = {v: self.fresh() for v in t}
            center = [tuple(inner[v] for v in t)]
            other = []
            for a, b in loop(t):
                x, y = copies[a], copies[b]
                p, q = inner[a], inner[b]
                band = [x, y, q, p]
                middle = []
                if edge(x, y) in seams:
                    l, r = seams[edge(x, y)]
                    if x > y:
                        l, r = r, l
                    middle = [l, r]
                    other.extend([(x, p, l), (y, q, r)])
                    band = [l, r, q, p]
                target = center if middle or edge(x, y) in contact else other
                target.extend(fan(self.fresh(), band))
                if edge(a, b) not in walls:
                    walls[edge(a, b)] = fan(self.fresh(), [a, b, y, *middle[::-1], x])
            disk.extend(center)
            face.extend(center+other)
            self.cone([t]+center+other+sum((walls[edge(a, b)] for a, b in loop(t)), []))
        collar = [sum((walls[edge(a, b)] for a, b in loop(ring)), []) for ring in rims]
        # Traverse the disk boundary from the first designated edge.
        adj = defaultdict(list)
        for (a, b), incident in border(disk).items():
            if len(incident) == 1:
                adj[a].append(b)
                adj[b].append(a)
        assert all(len(neighbors) == 2 for neighbors in adj.values())
        circuit = top[0][:2]
        while len(circuit) < len(adj):
            a, b = adj[circuit[-1]]
            circuit.append(b if circuit[-2] == a else a)
        assert len(set(circuit)) == len(adj) and circuit[0] in adj[circuit[-1]]
        order, paths = [], []
        for j, (a, b) in enumerate(loop(circuit)):
            if edge(a, b) in contact:
                i = contact[edge(a, b)]
                if top[i][0] != a:
                    x, y, z, w = top[i]
                    top[i] = [y, x, w, z]
                if order:
                    paths.append(circuit[last:j+1])
                order.append(i)
                last = j+1
        assert len(order) == len(rims)
        return face, top, paths, order, collar

    def join(self, data, hub, holes):
        """Hub slots occur left to right in the disk contour order."""
        face, top, paths, order, collar = data
        for surface, rings in ((face, top), (hub, holes)):
            ori = oriented(surface)
            assert len({forward(r, ori) for r in rings}) == 1
        walls = [self.strip(r, h) for r, h in zip(top, holes)]
        cuts = [p+[holes[b][0], holes[a][1]]
                for p, a, b in zip(paths, order, order[1:])]
        self.handle(face+hub+sum(walls, []), cuts)
        return [x+y for x, y in zip(collar, walls)]
