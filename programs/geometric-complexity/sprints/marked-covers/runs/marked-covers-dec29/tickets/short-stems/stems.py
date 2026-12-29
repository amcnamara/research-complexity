"""Relative empty-ball replacement for linear-mesh. See proof.md.

CLI takes the same literal plat as mesh.py, emits the entire filled complex,
and includes a shared prefix tree. Vertices of the old drilled ball and of
its filling keep their names.
"""

from collections import defaultdict
from itertools import combinations, count
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "linear-mesh"))
import mesh
from mesh import cycle, key
from ports import cut_port, original_port
import transport


def fan(c, path):
    return [(c, a, b) for a, b in cycle(path)]


def dual(cells):
    """Interior page side -> incident face indices, restricted to BFS tree."""
    owners = defaultdict(list)
    for i, f in enumerate(cells):
        for a, b in cycle(f):
            owners[key((a, b))].append(i)
    graph = {k: v for k, v in owners.items() if len(v) == 2}
    parent = mesh.tree(graph.values(), 0) if len(cells) > 1 else {}
    selected = set()
    taken = set()
    for e, (i, j) in graph.items():
        if (parent[i] == j or parent[j] == i) and key((i, j)) not in taken:
            selected.add(e)
            taken.add(key((i, j)))
    assert len(selected) + 1 == len(cells)
    return selected


class Tile:
    """Sides (a,b) on contour or (a,b,m_plus,m_minus) at a seam."""
    def __init__(self, fresh, sides):
        self.centers = fresh(), fresh()
        self.sides = sides

    def face(self, sign):
        ring = []
        for edge in self.sides:
            ring.append(edge[0])
            if len(edge) == 4:
                ring.append(edge[2+sign])
        assert 3 <= len(ring) <= 16
        return fan(self.centers[sign], ring)


def clusters(tiles):
    """Greedy maximal matching with at least one low-degree end per pair."""
    seams = defaultdict(list)
    degree = [0]*len(tiles)
    for i, tile in enumerate(tiles):
        for j, edge in enumerate(tile.sides):
            if len(edge) == 4:
                seams[edge[2]].append((i, j))
                degree[i] += 1
    assert len(seams) + 1 == len(tiles) and max(degree) <= 4
    used = set()
    for (i, s), (j, t) in seams.values():
        if i in used or j in used or min(degree[i], degree[j]) > 2:
            continue
        a, b = tiles[i].sides, tiles[j].sides
        assert a[s] == (b[t][1], b[t][0], *b[t][2:])
        used.update((i, j))
        yield [tiles[i], tiles[j]], a[s+1:] + a[:s] + b[t+1:] + b[:t]
    for i, tile in enumerate(tiles):
        if i not in used:
            yield [tile], tile.sides


def paths(sides):
    """Yield a surviving seam, then its entire following free contour path."""
    seams = [i for i, e in enumerate(sides) if len(e) == 4]
    assert 1 <= len(seams) <= 4
    for i, j in cycle(seams):
        end = j if j > i else j + len(sides)
        gap = [sides[k % len(sides)][0] for k in range(i+1, end+1)]
        assert len(gap) >= 2
        yield sides[i], gap


def shell(tiles, upper, fresh, up):
    """One sphere product, assigning upper tiles and inward shortcuts."""
    lift = defaultdict(fresh)
    panels = defaultdict(fresh)
    for group, boundary in clusters(tiles):
        sides, walls = [], [[], []]
        for seam, gap in paths(boundary):
            new = tuple(lift[x] for x in seam)
            sides.append(new)
            x, y, z = lift[gap[0]], fresh(), lift[gap[-1]]
            sides.extend([(x, y), (y, z)])
            for sign in (0, 1):
                path = [seam[0], seam[2+sign], seam[1], new[1], new[2+sign], new[0]]
                walls[sign].extend(fan(panels[key(path)], path))
                path = [*gap, z, y, x]
                walls[sign].extend(fan(panels[key(path)], path))
        top = Tile(fresh, sides)
        upper.append(top)
        for sign in (0, 1):
            apex = fresh()
            tris = walls[sign] + top.face(sign)
            for tile in group:
                tris.extend(tile.face(sign))
                if sign == 0:
                    up[tile.centers[0]] = apex
                    # At the first level these include all inset corners.
                    for e in tile.sides:
                        up.setdefault(e[0], apex)
            if sign == 0:
                up[apex] = top.centers[0]
            assert len(tris) <= 112
            yield apex, tris
    assert 10*len(upper) <= 9*len(tiles)


def core(tiles, fresh, up, sizes):
    while len(tiles) > 2:
        sizes.append(len(tiles))
        upper = []
        yield from shell(tiles, upper, fresh, up)
        tiles = upper
    sizes.append(len(tiles))
    apex = fresh()
    up[apex] = None
    tris = []
    for tile in tiles:
        up[tile.centers[0]] = apex
        for e in tile.sides:
            up.setdefault(e[0], apex)
        for sign in (0, 1):
            tris.extend(tile.face(sign))
    yield apex, tris


class Ball:
    """Run blocks() once to completion to populate the path dictionary."""
    def __init__(self, page):
        self.p = page
        self.old = mesh.Printer(page)
        for _ in self.old.exterior():
            pass
        self.start = self.old.count
        self.boxes = list(self.old.exterior(empty=True))
        self.stop = self.old.count
        # cap.layers reserves its grids, then consecutive block centers.
        for layer in self.old.attachment():
            pass
        last = max(self.old.attach_id(block[0][0]) for block in layer)
        self.fresh = count(last+1).__next__
        self.sizes = []
        self.parents = {}

    def blocks(self):
        selected = dual(self.p.cells)
        fresh, up = self.fresh, self.parents
        cuts = {}
        tiles = []
        for f, (old_apex, panels) in zip(self.p.cells, self.boxes, strict=True):
            inset = {v: fresh() for v in f}
            trim, sides = [], []
            walls = [[], []]
            for (a, b), (vs, d) in zip(cycle(f), panels[2:], strict=True):
                assert len(vs) == 12 and d is not None
                # Read both columns from back to front, in face order.
                A, B = vs[:6], vs[6:][::-1]
                if a > b:
                    A, B = B, A
                x, y = inset[a], inset[b]
                for z in (5, 4, 3):
                    up[A[z]] = A[z-1]
                up.setdefault(A[2], x)
                if key((a, b)) in selected:
                    if d not in cuts:
                        cuts[d] = (fresh(), fresh(), fresh(), fresh(), fresh())
                    right, pos, neg, w0, w1 = cuts[d]
                    l, r = (d, right) if a < b else (right, d)
                    sides.extend([(x, l), (l, r, pos, neg), (r, y)])
                    trim.extend([(A[2], l, x), (B[2], y, r)])
                    for s, (mid, center) in enumerate(((pos, w0), (neg, w1))):
                        levels = range(5, 2, -1) if s == 0 else range(2)
                        ring = ([A[2], l, mid, r, B[2]] + [B[z] for z in reversed(levels)]
                                + [A[z] for z in levels])
                        walls[s].extend(fan(center, ring))
                else:
                    sides.append((x, y))
                    trim.extend([(A[2], d, x), (x, d, y), (d, B[2], y)])
                    # Split the old side fan along A[2]--d--B[2].
                    for s, levels in enumerate((range(2, 6), range(2, -1, -1))):
                        chain = [A[z] for z in levels]+[B[z] for z in reversed(levels)]
                        walls[s].extend((d, u, v) for u, v in zip(chain, chain[1:]))
            tile = Tile(fresh, sides)
            tiles.append(tile)
            for sign, apex in enumerate((fresh(), old_apex)):
                ring, center = panels[1-sign]
                tris = walls[sign] + fan(center, ring) + tile.face(sign) + trim
                assert len(tris) <= 72
                yield apex, tris
        yield from core(tiles, fresh, up, self.sizes)
        # Turn the inward arborescence into a tree based at the old root.
        previous, v = None, 5
        while v is not None:
            up[v], previous, v = previous, v, up[v]

    def header(self):
        for _ in self.blocks():
            pass
        data = mesh.metadata(self.p)
        del data["front_parent"]
        data["parents"] = list(self.parents.items())
        return data


def tetrahedra(page):
    printer = mesh.Printer(page)
    for apex, panels in printer.exterior():
        for tri in printer.triangles(panels):
            yield (apex, *tri)
    ball = Ball(page)
    for apex, triangles in ball.blocks():
        for tri in triangles:
            yield (apex, *tri)
    for tet in mesh.cap.tetrahedra(ball.old.attachment()):
        yield tuple(map(ball.old.attach_id, tet))


class Routes:
    def __init__(self, header):
        self.data = header
        self.parent = dict(header["parents"])
        self.names = sorted(header["ports"])

    def stem(self, tag):
        d = self.data
        tip = d["rims"][d["ports"][tag]][0]
        v, z = divmod(tip, 6)
        return mesh.path(self.parent, 6*v+5) + [6*v+h for h in range(4, z-1, -1)]

    def geometric(self, tag):
        d = self.data
        ring = d["rims"][d["ports"][tag]]
        stem = self.stem(tag)
        return stem + list(ring[1:][::d["directions"][tag]]) + stem[::-1]

    def edge_walk(self, word):
        walk = [self.data["base"]]
        for a in word:
            if not 1 <= abs(a) <= len(self.names):
                raise ValueError("bad letter")
            loop = self.geometric(self.names[abs(a)-1])
            if a < 0:
                loop.reverse()
            walk.extend(loop[1:])
        return walk


def emit(data, out):
    p = mesh.Page(data)
    header = Ball(p).header()
    out.write(json.dumps(header, separators=(",", ":"))[:-1] + ',"tetrahedra":[')
    for i, tet in enumerate(tetrahedra(p)):
        if i:
            out.write(",\n")
        out.write("[%d,%d,%d,%d]" % tet)
    out.write("]}\n")


def edge_table(page, group, geometric, *, normalize_tree=True, retain=None):
    """Update the parent dictionary, optionally retaining just chosen raw edges.

    A restriction to sorted edge keys only evaluates that subset. Use the
    complete table for normalization or to check all shared edge incidences.
    """
    if retain is not None and normalize_tree:
        raise ValueError("tree normalization needs all edges")
    ball = Ball(page)
    raw = transport.Transport(page, group, geometric)
    values = raw.sphere_values()
    for _, panels in ball.boxes:
        for vs, c in panels:
            if c < ball.start:
                values[c] = values[min(vs)]

    table = {}

    def insert(tets, q):
        for t in tets:
            for x, y in combinations(sorted(t), 2):
                if retain is not None and (x, y) not in retain:
                    continue
                g = group.mul(group.inv(q[x]), q[y])
                old = table.setdefault((x, y), g)
                if group is not transport.Words and old != g:
                    raise ValueError("inconsistent edge")

    for q, tets in raw.blocks():
        # Old empty box apices form a subset of this private interval.
        # Drilled gap and filling block apices are outside it.
        if not ball.start <= tets[0][0] < ball.stop:
            insert(tets, q)
    for apex, triangles in ball.blocks():
        q = {v: values.get(v, group.one) for t in triangles for v in t}
        q[apex] = group.one
        insert(((apex, *t) for t in triangles), q)
    if normalize_tree:
        transport.normalize(group, table)
    return table


def literal(page, *, normalize_tree=False):
    return edge_table(page, transport.Words,
                      {k: (n,) for k, n in page.numbers.items()},
                      normalize_tree=normalize_tree)


def recover(routes, group, table):
    return {k: transport.evaluate(group, table, routes.geometric(k)) for k in routes.names}


if __name__ == "__main__":
    emit(json.load(sys.stdin), sys.stdout)
