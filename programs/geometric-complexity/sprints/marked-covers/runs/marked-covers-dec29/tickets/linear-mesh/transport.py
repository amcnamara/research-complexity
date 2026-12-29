"""Based word and action dictionaries for mesh.py. See dictionary.md.

Group interface: one, mul(x,y), inv(x). Products are in traversal order.
Call edge_table on a Page and all supplied geometric port labels, or use
literal for the reverse dictionary. Edge indices are in increasing order.
"""

from functools import cache
from itertools import combinations, pairwise

from mesh import Printer, cap, cycle, tree


class Words:
    """Signed codes in Page.numbers. Reduce only adjacent inverse letters."""
    one = ()

    @staticmethod
    def inv(w):
        return tuple(-i for i in reversed(w))

    @staticmethod
    def mul(u, v):
        n = 0
        while n < min(len(u), len(v)) and u[-1-n] == -v[n]:
            n += 1
        return u[:-n] + v[n:] if n else u + v


def power(group, value, n):
    if n < 0:
        value, n = group.inv(value), -n
    result = group.one
    while n:
        if n % 2:
            result = group.mul(result, value)
        n //= 2
        if n:
            value = group.mul(value, value)
    return result


def directed(group, edges, a, b):
    return edges[a, b] if a < b else group.inv(edges[b, a])


def evaluate(group, edges, vertices):
    value = group.one
    for a, b in pairwise(vertices):
        value = group.mul(value, directed(group, edges, a, b))
    return value


def recover(page, group, edges):
    return {tag: evaluate(group, edges, page.based(tag)) for tag in page.ports}


def normalize(group, edges, root=5):
    """Normalize in place on a fixed maximal tree without changing the root."""
    parents = tree(edges, root)
    q = {root: group.one}
    for v, p in parents.items():
        if p is not None:
            q[v] = group.mul(q[p], directed(group, edges, p, v))
    for (x, y), g in edges.items():
        edges[x, y] = group.mul(group.mul(q[x], g), group.inv(q[y]))
    return parents


def winding(printer):
    """Return each printed cap block with integer potentials in its own lift."""
    m, w = len(printer.p.rims), printer.p.writhe
    word = cap.powers(15, w)
    layers = printer.attachment()
    first, width = 0, m
    a, b = 1-15*w, -15
    schedule = [(v, "") for v in cap.widths(m)] + [(4, g) for g in word]
    for new, g in schedule:
        following = first + 4*width
        outer = cap.surface(first, width, g.upper() if g.islower() else None)
        inner = cap.surface(following, new, g if g.isupper() else None)
        # For an inverse marking, abstract outer coordinates are S^{-1}
        # times physical coordinates. The other end is unmarked.
        if g == "l":
            a -= b
        if g == "u":
            b -= a
        layer = next(layers)
        start = 0
        for i in range(new):
            end = start + width//new + int(i < width % new)
            for j in range(4):
                block = layer[4*i+j]
                phi = {block[0][0]: 0}
                for y in (j, j+1):
                    for x in range(start, end+1):
                        phi[outer(x, y)] = (4*a*x + b*y*width)//(4*width)
                    for x in (i, i+1):
                        phi[inner(x, y)] = (4*a*x + b*y*new)//(4*new)
                yield block, phi
            start = end
        if g == "L":
            a += b
        if g == "U":
            b += a
        first, width = following, new
    if (a, b, width) != (1, 0, 4):
        raise ValueError("wrong core marking")
    disk = cap.surface(first, width)
    for i, block in enumerate(next(layers)):
        phi = {block[0][0]: 0}
        for x in (i, i+1):
            for j in range(4):
                phi[disk(x, j)] = x//4
        yield block, phi


class Transport:
    def __init__(self, page, group, geometric):
        self.p, self.g = page, group
        self.code = {}
        for tag, index in page.numbers.items():
            self.code[index] = geometric[tag]
            self.code[-index] = group.inv(geometric[tag])

    def grid(self, a, b):
        i, z = divmod(a, 6)
        j, t = divmod(b, 6)
        crossing = self.p.passages.get((i, j))
        if crossing:
            h, code = crossing
            if max(z, t) <= h:
                return self.code[code]
            if min(z, t) <= h:
                raise ValueError("crosses an unresolved panel")
        return self.g.one

    def gap_values(self, center, panels):
        # Use only perimeter edges. The two triangles of a wall use its
        # oriented diagonal later, after the local potentials are known.
        root = min(panels[0][0])
        parents = tree((e for vs, _ in panels for e in cycle(vs)), root)
        q = {root: self.g.one, center: self.g.one}
        for v, a in parents.items():
            if a is not None:
                q[v] = self.g.mul(q[a], self.grid(a, v))
        for vs, fan in panels:
            if fan is not None:
                q[fan] = q[min(vs)]
        return q

    def sphere_values(self):
        p = self.p

        def skeleton():
            for x, a in p.front.items():
                if a is not None:
                    for z in (0, 5):
                        yield 6*a+z, 6*x+z
            for x in sorted(p.boundary):
                for z in range(5):
                    yield 6*x+z, 6*x+z+1

        parents = tree(skeleton(), 5)
        q = {5: self.g.one}
        for v, a in parents.items():
            if a is not None:
                q[v] = self.g.mul(q[a], self.grid(a, v))
        return q

    def boundary_values(self):
        """Products to the boundary vertices, and the preferred longitude."""
        p, group = self.p, self.g
        along, visits = group.one, []
        for rim, following in cycle(p.rims):
            here = along
            visits.append(here)
            for a, b in pairwise(rim):
                here = group.mul(here, self.grid(a, b))
                visits.append(here)
            along = group.mul(along, self.grid(rim[0], following[0]))
        first = p.rims[0]
        meridian = group.mul(visits[3], self.grid(first[3], first[0]))
        parallel = group.mul(along, power(group, meridian, -p.writhe))
        return visits, parallel, meridian

    def blocks(self, include_cap=True):
        """Local potentials and printed tetrahedra in the printer's order."""
        p, group = self.p, self.g
        printer = Printer(p)
        for center, panels in printer.exterior():
            q = self.gap_values(center, panels)
            yield q, [(center, *tri) for tri in printer.triangles(panels)]

        sphere = self.sphere_values()
        for center, panels in printer.exterior(empty=True):
            q = {center: group.one}
            for vs, fan in panels:
                for v in vs:
                    q[v] = sphere.get(v, group.one)
                # A boundary face fan is anchored at the same minimum.
                # Every non-boundary panel center can have any fixed potential.
                if fan is not None:
                    q[fan] = q[min(vs)]
            yield q, [(center, *tri) for tri in printer.triangles(panels)]
        if not include_cap:
            return

        d, parallel, meridian = self.boundary_values()
        m = len(p.rims)

        @cache
        def core(n):
            return power(group, parallel, n)

        if group is not Words and group.mul(meridian, core(15)) != group.one:
            raise ValueError("supplied action does not fill")
        for block, phi in winding(printer):
            q = {}
            for v, potential in phi.items():
                if v < 4*m:
                    i, j = divmod(v, 4)
                    s = (4*(1-15*p.writhe)*i - 15*j*m)//(4*m)
                    value = group.mul(core(potential-s), d[v])
                else:
                    value = core(potential)
                q[printer.attach_id(v)] = value
            yield q, [tuple(map(printer.attach_id, t)) for t in block]


def edge_table(page, group, geometric, *, include_cap=True, normalize_tree=True):
    """Instantiate on a supplied tuple. No enumeration of actions."""
    table = {}
    transport = Transport(page, group, geometric)
    for values, tets in transport.blocks(include_cap):
        # The table is oriented by the increasing output vertex names.
        for x, y in {e for t in tets for e in combinations(sorted(t), 2)}:
            label = group.mul(group.inv(values[x]), values[y])
            old = table.setdefault((x, y), label)
            if group is not Words and old != label:
                raise ValueError("inconsistent action at a shared edge")
    if normalize_tree:
        normalize(group, table)
    return table


def literal(page, normalize_tree=False):
    """Return words on signed one-based geometric port codes for all edges."""
    symbols = {tag: (n,) for tag, n in page.numbers.items()}
    return edge_table(page, Words, symbols, normalize_tree=normalize_tree)
