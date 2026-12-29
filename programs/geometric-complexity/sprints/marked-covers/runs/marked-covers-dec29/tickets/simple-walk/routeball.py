"""A grid realization of one marked tree, its turn matching and surgery tori."""

from collections import defaultdict
from cells import fan, path
from network import Router, edge


def face(p, axis, high):
    a = list(p)
    a[axis] += high
    i, j = (axis+1) % 3, (axis+2) % 3
    yield tuple(a)
    a[i] += 1
    yield tuple(a)
    a[j] += 1
    yield tuple(a)
    a[i] -= 1
    yield tuple(a)


def bottom(x, y):
    return list(face((x, y, 0), 2, 0))


class Ball:
    def __init__(self, m, arms, turns, order=None, *, force_network=False):
        self.m = m
        self.router = router = Router(arms, turns, force_network=force_network)
        if order is not None:
            router.holes[router.hub][None] = [('a', arms[w][0]) for w in order]
        self.shared = defaultdict(m.fresh)
        self.rim, self.ports, self.turn = {}, {}, {}
        self.surgery = defaultdict(list)
        self.arm = defaultdict(list)
        self.patches = {}
        for u, apertures in enumerate(router.holes):
            self.block(u, apertures)
        self.shared.clear()
        for i, route in router.cycles.items():
            t = ('s', i)
            disk, surface = [], []
            for j, u in enumerate(route):
                left = self.rim[u, route[j-1], t]
                right = self.rim[u, route[(j+1) % len(route)], t]
                part = self.surgery.pop((u, i))
                seam = path(part, min(left), min(right), left+right)
                disk.extend(seam[:-1])
                surface.extend(part)
            m.handle(surface, [disk])
        self.hub = self.patches[router.hub]
        self.stations = {}
        for v, arm in arms.items():
            start = self.rim[router.hub, None, ('a', arm[0])]
            self.stations[v] = (start, [])
            for j, k in enumerate(arm):
                u = router.station[k]
                end = self.rim[u, None, ('a', arm[j+1])] if j+1 < len(arm) else None
                patch = self.arm[k] + self.patches[u]
                self.stations[v][1].append((k, patch, end, self.ports[u]))

    def block(self, u, apertures):
        m = self.m
        # Double a rectangular box along the complement of disjoint bottom
        # rectangles. Mirror y at the opposite end of each graph edge.
        coord = defaultdict(m.fresh)
        back = {}
        mirror = {}
        slots = defaultdict(list)
        loc = {}
        x = 1
        for nbr, wires in apertures.items():
            width = max(3, 1+2*len(wires))
            if nbr is not None:
                for i in range(width+1):
                    for j in range(4):
                        y = j if u < nbr else 3-j
                        p = x+i, j+1, 0
                        tag = (edge(u, nbr), i, y)
                        coord[p] = self.shared[tag, 0]
                        if i not in (0, width) and j not in (0, 3):
                            back[p] = self.shared[tag, 1]
            else:
                for i in range(1, width):
                    for j in (2, 3):
                        back[x+i, j, 0] = m.fresh()
            for i in range(width):
                for j in range(1, 4):
                    mirror[x+i, j] = nbr
            for j, t in enumerate(wires):
                a = x+1+2*j
                slots[t].append(a)
                loc[a] = nbr
            x += width+1
        L, H, Z = x, 6, 2*len(slots)+1
        shared = set(coord.values()) | set(back.values())
        center = {}

        def square(ring):
            index = tuple(sorted(ring))
            if index not in center:
                # A bottom puncture square may be shared across graph blocks.
                center[index] = (self.shared[index] if all(v in shared for v in ring)
                                 else m.fresh())
            return fan(center[index], ring)

        def side(p, axis, high):
            return square([coord[v] for v in face(p, axis, high)])

        # k-th pair bends into the free row at height 2k+1. Other
        # columns are two units apart, and distinct horizontal rows are
        # separated in height. Keep one ring at each end of a tube.
        occupied = {}
        for k, (t, (a, b)) in enumerate(slots.items()):
            assert a < b
            z = 2*k+1
            boxes = [(a, 2, h) for h in range(z+1)]
            boxes += [(a, 3, z)] + [(i, 4, z) for i in range(a, b+1)] + [(b, 3, z)]
            boxes += [(b, 2, h) for h in reversed(range(z+1))]
            for p in boxes:
                assert p not in occupied
                occupied[p] = t
            wall = []
            for p in boxes:
                for axis in range(3):
                    for high in range(2):
                        other = list(p)
                        other[axis] += 2*high-1
                        if tuple(other) not in occupied and other[2] >= 0:
                            wall.extend(side(p, axis, high))
            rims = []
            for i in (a, b):
                ring = [coord[v] for v in bottom(i, 2)]
                self.rim[u, loc[i], t] = ring
                rims.append(ring)
            kind, tag = t
            if kind == 's':
                self.surgery[u, tag] = wall
            if kind == 'a':
                self.arm[tag].extend(wall)
            if kind == 't':
                d, e = map(square, rims)
                tip = m.cone(wall+d+e)
                assert loc[b] is None
                self.ports[u] = e[0][0]
                self.turn[u] = [self.ports[u], tip, d[0][0]]

        # The unused second box is one ball coned to its own interior.
        # Only its boundary triangulation matters.
        other, patch = [], []
        for i in range(L):
            for j in range(H):
                ring = [back[v] if v in back else coord[v] for v in bottom(i, j)]
                outside = square(ring)
                other.extend(outside)
                if mirror.get((i, j), False) is None:
                    patch.extend(outside)
                    if (i, j, 0) not in occupied or occupied[i, j, 0][0] == 't':
                        patch.extend(side((i, j, 0), 2, 0))
                other.extend(side((i, j, Z-1), 2, 1))
        for k in range(Z):
            for i in range(L):
                other.extend(side((i, 0, k), 1, 0))
                other.extend(side((i, H-1, k), 1, 1))
            for j in range(H):
                other.extend(side((0, j, k), 0, 0))
                other.extend(side((L-1, j, k), 0, 1))
        m.cone(other)
        if None in apertures:
            self.patches[u] = patch
        # Cone maximal free vertical runs, retaining the unit panel grid.
        for i in range(L):
            for j in range(H):
                free = []
                for z in range(Z+1):
                    p = i, j, z
                    if z == Z or p in occupied:
                        if free:
                            free.extend(side((i, j, z-1), 2, 1))
                            m.cone(free)
                            free = []
                    else:
                        if not free:
                            free.extend(side(p, 2, 0))
                        for axis in (0, 1):
                            for high in (0, 1):
                                free.extend(side(p, axis, high))

    def passage(self, i, j):
        """Turn from arriving step i to leaving step j across a common disk."""
        a, b = (self.turn[self.router.station[k]] for k in (i, j))
        assert a[-1] == b[-1]
        return a+b[-2::-1]
