"""Print the filled simplicial mesh. Read a literal linear-diagram JSON object.

The adjacent published cap.py supplies the exact four-row filling. See mesh.md.
"""

from collections import defaultdict, deque
import importlib.util
from itertools import pairwise
import json
from pathlib import Path
import sys


def adjacent(name, source):
    path = Path(__file__).resolve().parent.parent / name / (source + ".py")
    spec = importlib.util.spec_from_file_location(source, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cap = adjacent("uniform-slope", "cap")


def cycle(seq):
    return zip(seq, seq[1:] + seq[:1])


def key(seq):
    return tuple(sorted(seq))


def tree(edges, root):
    neighbors = defaultdict(list)
    for a, b in edges:
        neighbors[a].append(b)
        neighbors[b].append(a)
    queue = deque([root])
    parent = {root: None}
    while queue:
        a = queue.popleft()
        for b in neighbors[a]:
            if b not in parent:
                parent[b] = a
                queue.append(b)
    if len(parent) != len(neighbors):
        raise ValueError("disconnected skeleton")
    return parent


def path(parent, v):
    out = []
    while v is not None:
        out.append(v)
        v = parent[v]
    return out[::-1]


def read_plat(data):
    """Clockwise tile ports, their directed connections and lane intervals."""
    n, word = data["strands"], data["crossings"]
    down = data.get("start_down", 1)
    if n < 4 or n % 2 or not 1 <= down <= n or n > 2 * (len(word) + 1):
        raise ValueError("expected a knot plat of at least four strands")
    if not data.get("right_over_positive", True) or data.get("slope", [1, 15]) != [1, 15]:
        raise ValueError("positive means right over, slope must be 1/15")
    caps = [[i, i+1] for i in range(1, n, 2)]
    if any(data.get(k, caps) != caps for k in ("top_caps", "bottom_caps")):
        raise ValueError("expected consecutive caps")
    tiles, heights, mate = [], {}, {}
    for letter in ("t", "b"):
        for i, j in caps:
            a, b = letter + str(i), letter + str(j)
            tiles.append((a, None, b, None))
            heights[a] = heights[b] = 2
            mate[a], mate[b] = b, a
    latest = [(0, f"t{i}") for i in range(1, n+1)]
    lanes = [[] for _ in latest]
    peer, upper = {}, set()

    def join(i, end, tag):
        start, old = latest[i]
        lanes[i].append((start, end, old, tag))
        upper.add(old)
        peer[old], peer[tag] = tag, old

    for j, a in enumerate(word):
        i = abs(a) - 1
        if not 0 <= i < n-1:
            raise ValueError("bad index")
        u, v, r, l = ports = tuple(f"x{j}{s}" for s in "NESW")
        tiles.append(ports)
        mate[u], mate[v], mate[r], mate[l] = r, l, u, v
        heights[u] = heights[r] = 1 if a > 0 else 3
        heights[v] = heights[l] = 3 if a > 0 else 1
        join(i, j, u)
        join(i+1, j, v)
        latest[i], latest[i+1] = (j+1, l), (j+1, r)
    for i in range(n):
        join(i, len(word), f"b{i+1}")
    travel, tour = {}, []
    a = f"t{down}"
    while a not in travel:
        b = peer[a]
        travel[a] = travel[b] = 1 if a in upper else -1
        tour.append((a, b))
        a = mate[b]
    if a != f"t{down}" or len(travel) != len(mate):
        raise ValueError("expected one knot")
    for end in ("top", "bottom"):
        dirs = [travel[f"{end[0]}{i}"] for i in range(1, n+1)]
        if data.get(end + "_directions", dirs) != dirs:
            raise ValueError("inconsistent orientation")
    writhe = sum((1 if a > 0 else -1) * travel[f"x{j}N"] * travel[f"x{j}E"]
                 for j, a in enumerate(word))
    return tiles, heights, travel, lanes, tour, writhe, mate


def rotate(square):
    return [list(row) for row in zip(*square[::-1])]


class Page:
    def __init__(self, data):
        tiles, heights, self.travel, self.lanes, tour, self.writhe, mate = read_plat(data)
        self.data = data
        self.vertices = 0
        self.cells = []
        self.bands = defaultdict(list)
        self.cuts = defaultdict(set)
        self.walls = {}
        self.rims = []
        self.passages = {}
        self.ports = {}
        self.numbers = {tag: i+1 for i, tag in enumerate(sorted(self.travel))}

        def grid(rows):
            for upper, lower in pairwise(rows):
                for j in range(3):
                    self.cells.append((upper[j], upper[j+1], lower[j+1], lower[j]))

        enter = {}
        for tile in tiles:
            rows = [self.fresh(4) for _ in range(4)]
            grid(rows)
            for tag in tile:
                if tag is not None:
                    enter[tag] = rows
                # Put the old east side in the north position.
                rows = rotate(rotate(rotate(rows)))
        for a, b in tour:
            strip = [enter[a][0][::-1], self.fresh(4), enter[b][0]]
            grid(strip)
            self.ports[a] = len(self.rims)
            self.ports[b] = len(self.rims) + 2
            rows = strip + enter[b][1:]
            hs = [heights[a], 2] + [heights[b]] * 4
            for j, (row, h) in enumerate(zip(rows[:-1], hs)):
                left, right = row[1:3]
                u, v = 6*left+h, 6*right+h
                self.rims.append((u+1, u, v, v+1))
                # Rim just before a central square still reads its incoming
                # label. Just after the square it reads the outgoing label.
                tag = a if j < 2 else b if j < 4 else mate[b]
                self.passages[left, right] = (h, self.travel[tag]*self.numbers[tag])
                self.passages[right, left] = (h, -self.travel[tag]*self.numbers[tag])
                l, r = rows[j+1][1:3]
                floor = {left: h, right: h, r: hs[j+1], l: hs[j+1]}
                self.bands[key(floor)].append(floor)
                for x, y in cycle(list(floor)):
                    x, y = sorted((x, y))
                    for k in (0, 1):
                        self.cuts[x, y].add((floor[x]+k, floor[y]+k))
        for first, second in cycle(self.rims):
            for j in range(4):
                i = (j+1) % 4
                a, b, c, d = first[j], second[j], second[i], first[i]
                self.walls[key((a, b, c, d))] = [(a, b, d), (b, c, d)]
        self.fill_faces()
        self.front = tree((pair for f in self.cells for pair in cycle(f)), 0)

    def fresh(self, n):
        i = self.vertices
        self.vertices += n
        return list(range(i, i+n))

    def fill_faces(self):
        # Cancel the two oppositely oriented uses of every glued side.
        exposed = {}
        for face in self.cells:
            for a, b in cycle(face):
                if (b, a) in exposed:
                    del exposed[b, a]
                else:
                    exposed[a, b] = None
        successor = {a: b for a, b in exposed}
        if len(exposed) != len(successor) or set(successor) != set(successor.values()):
            raise ValueError("nonmanifold page")
        holes = []
        self.lengths = []
        for start, _ in exposed:
            if start not in successor:
                continue
            ring = []
            a = start
            while a in successor:
                ring.append(a)
                a = successor.pop(a)
            if a != start or len(ring) < 3:
                raise ValueError("bad face")
            self.lengths.append(len(ring))
            inside = self.fresh(len(ring))
            for (a, b), (x, y) in zip(cycle(ring), cycle(inside)):
                self.cells.append((b, a, x, y))
            i, j = 0, len(inside)-1
            while i+1 < j:
                if i + j == len(inside)-1:
                    holes.append((inside[j], inside[i+1], inside[i]))
                    i += 1
                else:
                    holes.append((inside[j], inside[j-1], inside[i]))
                    j -= 1
        self.boundary = set(holes.pop(0))
        self.cells.extend(holes)

    def stem(self, tag):
        tip = self.rims[self.ports[tag]][0]
        v, z = divmod(tip, 6)
        return [6*x+5 for x in path(self.front, v)] + [6*v+h for h in range(4, z-1, -1)]

    def based(self, tag):
        p = self.stem(tag)
        rim = list(self.rims[self.ports[tag]])
        return p + rim[1:][::self.travel[tag]] + p[::-1]


class Printer:
    """Each nonempty gap or empty product has a private cone point."""
    def __init__(self, page):
        self.p = page
        self.fans = {}
        self.count = 6 * page.vertices

    def fresh(self):
        v = self.count
        self.count += 1
        return v

    def exterior(self, empty=False):
        """Yield (center, panels). A panel is (cycle, fan center or None)."""
        p = self.p
        second = {}
        if empty:
            for x in range(p.vertices):
                if x not in p.boundary:
                    for h in range(1, 5):
                        second[6*x+h] = self.fresh()

        def vertex(x, h):
            return second.get(6*x+h, 6*x+h)

        def panel(vs):
            ident = key(vs)
            if ident in p.walls:
                return vs, None
            if ident not in self.fans:
                self.fans[ident] = self.fresh()
            return vs, self.fans[ident]

        for f in p.cells:
            levels = [dict.fromkeys(f, 0)]
            if not empty:
                for z in sorted(p.bands.get(key(f), ()), key=lambda z: z[f[0]]):
                    levels += [z, {x: z[x]+1 for x in f}]
            levels.append(dict.fromkeys(f, 5))
            for low, high in zip(levels[::2], levels[1::2]):
                panels = [panel([vertex(x, z[x]) for x in f]) for z in (low, high)]
                for a, b in cycle(f):
                    i, j = sorted((a, b))
                    start, end = (low[i], low[j]), (high[i], high[j])
                    marks = [] if empty else sorted(x for x in p.cuts.get((i, j), ())
                                                   if start < x < end)
                    for (l, r), (u, v) in pairwise([start, *marks, end]):
                        if not (l < u and r < v):
                            raise ValueError("colliding heights")
                        panels.append(panel([vertex(i, h) for h in range(l, u+1)]
                                            + [vertex(j, h) for h in range(v, r-1, -1)]))
                yield self.fresh(), panels

    def triangles(self, panels):
        for vs, center in panels:
            if center is None:
                yield from self.p.walls[key(vs)]
            else:
                for a, b in cycle(vs):
                    yield center, a, b

    def attachment(self):
        return cap.layers(len(self.p.rims), cap.powers(15, self.p.writhe))

    def attach_id(self, v):
        i, j = divmod(v, 4)
        if i < len(self.p.rims):
            return self.p.rims[i][j]
        return v - 4*len(self.p.rims) + self.count

    def tetrahedra(self):
        for empty in (False, True):
            for center, panels in self.exterior(empty):
                for tri in self.triangles(panels):
                    yield (center, *tri)
        for tet in cap.tetrahedra(self.attachment()):
            yield tuple(map(self.attach_id, tet))


def metadata(p):
    """Linear-size path descriptors for the given Page."""
    data = p.data
    return dict(base=5, writhe=p.writhe, rims=p.rims, ports=p.ports, directions=p.travel,
                lanes=p.lanes, front_parent=[p.front[i] for i in range(p.vertices)],
                slot_cuts=data.get("slot_cuts"), source_start=data.get("source_start"),
                source_count=data.get("source_count"), slope=[1, 15])


def emit(data, out):
    p = Page(data)
    out.write(json.dumps(metadata(p), separators=(",", ":"))[:-1] + ',"tetrahedra":[')
    for j, (a, b, c, d) in enumerate(Printer(p).tetrahedra()):
        if j:
            out.write(",\n")
        out.write(f"[{a},{b},{c},{d}]")
    out.write("]}\n")


if __name__ == "__main__":
    emit(json.load(sys.stdin), sys.stdout)
