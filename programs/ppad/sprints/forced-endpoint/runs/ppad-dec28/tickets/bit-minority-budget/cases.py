"""Finite graph checks for cost.md. The much larger tile audit is in router.py."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product

from router import Box, DELTA, D, E, U, W, IN

X, Y = (3, 0), (4, 0)
TOP, ACROSS = (3, 3), (4, 3)


def partials(n):
    controls = set()
    for f in permutations(range(n)):
        for k in range(n):
            for deleted in combinations(range(1, n), k):
                controls.add(tuple(0 if j in deleted else j for j in f))
    return sorted(controls)


def exits(n):
    return [tuple(n if j == 0 else j for j in f) for f in permutations(range(n))]


class Table:
    """Build a whole tiny instance for checking. Names are local to a group."""
    def __init__(self):
        self.ports = defaultdict(dict)
        self.arcs = defaultdict(list)
        self.ports[X][IN, 0] = 1

    def connect(self, a, b, slot):
        d = DELTA.index((b[0]-a[0], b[1]-a[1]))
        assert (d, slot) not in self.ports[a] and (d ^ 2, slot) not in self.ports[b]
        self.ports[a][d, slot] = -1
        self.ports[b][d ^ 2, slot] = 1
        return (d, slot), (d ^ 2, slot)

    def cross(self, path, slot, tail, head):
        v = tail
        for a, b in zip(path, path[1:]):
            p, q = self.connect(a, b, slot)
            self.arcs[a].append((v, p))
            v = q
        self.arcs[path[-1]].append((v, head))

    def wire(self, group, start, f, base):
        n = len(f)
        self.arcs[group].append((start, base))
        for j in range(1, n):
            self.arcs[group].append((base+n+j, base+j))
        for i, j in enumerate(f):
            if 0 < j < n:
                self.arcs[group].append((base+i, base+n+j))

    def check(self, r, m, bit, mixed, expected, top):
        charge, nfaces = {}, Counter()
        actual_mixed = set()
        for g in set(self.ports) | set(self.arcs):
            x, y = g
            assert 0 <= x < 8 and 0 <= y < 4
            local = self.ports[g]
            assert len(local) <= 3 and max(j for _, j in local) < m
            b = Box(r, m, local, self.arcs[g], g == TOP, g == Y)
            counts = Counter((i in b.pred)-(i in b.succ) for i in range(r))
            net = sum(local.values())
            if net:
                assert ((x >= 4) ^ (net < 0)) == bit
                charge[g] = net
            assert net == counts[1]-counts[-1]
            nfaces[g] = counts[1]+counts[-1]
            assert bool(net) == bool(nfaces[g])
            if len(local) == 3 and abs(net) == 1:
                actual_mixed.add(g)
        assert actual_mixed == mixed and len(mixed) <= 1
        assert charge == {g: z for g, z in expected.items() if z}
        assert sum(charge.values()) == 1
        assert (sum(z for (x, y), z in charge.items() if x >= 4) > 0) == bit
        assert len(self.ports[TOP]) == len(top) and len(top) in (1, 3)
        return nfaces


def example(n, outer, inner, change, top, named):
    t = Table()
    t.wire(X, (IN, 0), outer, 0)
    blue = n not in outer
    mixed = set()
    nm = n*n if named else 0
    base = n+nm
    expected = {}
    if blue:
        assert inner is None
        bit = int(change is not None)
        if change is None:
            expected[X] = 1
        else:
            for j in (2*change, 2*change+1):
                t.cross([X, Y], base+j, 2*n+nm+j, 2*n+nm+j)
            expected[X], expected[Y] = -1, 2
            mixed.add(X)
    else:
        i = outer.index(n)
        a, b = t.connect(X, Y, i)
        t.arcs[X].append((i, a))
        if named:
            assert change is None and inner is not None
            t.wire(Y, b, inner, 2*n*i)
            if n in inner:
                j = inner.index(n)
                t.cross([Y, X], n+n*i+j, 2*n*i+j, 2*n+n*i+j)
                expected[X] = 1
                mixed.add(X)
                bit = 0
            else:
                expected[Y] = 1
                bit = 1
        else:
            t.arcs[Y].append((b, i))
            bit = int(change is None)
            if change is None:
                expected[Y] = 1
            else:
                t.cross([Y, (4, 1), (3, 1)], change, n+change, change)
                t.cross([Y, (5, 0), (5, 1), (5, 2), (4, 2), (3, 2)],
                        change, 2*n+change, change)
                expected[Y], expected[3, 1], expected[3, 2] = -1, 1, 1
                mixed.add(Y)
    for j in top:
        t.cross([TOP, ACROSS] if bit else [ACROSS, TOP], j, j, j)
    expected[ACROSS] = (2*bit-1)*len(top)
    expected[TOP] = -expected[ACROSS]
    m = 1 << (base+2*n-1).bit_length()
    r = 1 << (4*n+2*nm-1).bit_length()
    faces = t.check(r, m, bit, mixed, expected, top)
    if blue:
        assert faces[X] == 2*outer.count(0)-1+2*bit
    if inner and bit:
        assert faces[Y] == 2*inner.count(0)-1
    return Counter(instances=1, red=bit, mixed_X=int(X in mixed), mixed_Y=int(Y in mixed),
                   neutral_X=int(not faces[X]), triple_supply=int(len(top) == 3),
                   ordinary_endpoints=sum(faces.values()))


def run(n, named):
    stats = Counter()
    tops = list(combinations(range(n), 1))+list(combinations(range(n), 3))
    for f, c, top in product(partials(n), (None, *range(n)), tops):
        stats.update(example(n, f, None, c, top, named))
    other = partials(n)+exits(n) if named else (None, *range(n))
    for f, z, top in product(exits(n), other, tops):
        stats.update(example(n, f, z if named else None, None if named else z, top, named))
    return dict(stats)


def cycle():
    """Verify the extra two rows in the constant-side joint converse."""
    for z in (0, 1):
        a, b = (3, 1), (4, 1)
        above = (3, 2)
        g = Table()
        g.arcs[X].append(((IN, 0), 0))
        if z:
            # Move the lower example's sole positive charge to the right.
            g.arcs[X].clear()
            g.cross([X, Y], 0, (IN, 0), 0)
        g.cross([a, b] if z else [b, a], 0, 0, 0)
        p, q = g.connect(a, above, 0)
        r, s = g.connect(above, a, 1)
        g.arcs[a].extend(((1, p), (s, 2)))
        g.arcs[above].append((q, r))
        for key, net in ((a, 1-2*z), (b, 2*z-1), (above, 0)):
            local = Box(4, 2, g.ports[key], g.arcs[key])
            assert sum(local.ports.values()) == net
            assert len(local.ports) == {a: 3, b: 1, above: 2}[key]
            assert sum((v in local.pred) != (v in local.succ) for v in range(4)) == (
                0 if key == above else len(local.ports))
        assert sum(sum(v.values()) for v in g.ports.values()) == 1
        assert (sum(sum(v.values()) for (x, _), v in g.ports.items() if x >= 4) > 0) == z


def unsigned():
    """Compare the complete unoriented data for two opposite charges."""
    from inlet import board, sign, tiles, face

    s = 72
    w = 2*s
    data = board(2, 0, 1, 0, 0)

    def inspect():
        full, ports = {}, {}
        for x, y in product(range(2*w), range(w)):
            a, b, c, d = (data.get(p, 2) for p in
                          ((x, y), (x+1, y), (x+1, y+1), (x, y+1)))
            for u, word in enumerate(((a, b, c), (a, c, d))):
                if face(word):
                    full[x, y, u] = face(word)
        for i, j in product(range(4), range(2)):
            ring = tiles["rim"](i*s, j*s, s, s)
            for k, (p, q) in enumerate(zip(ring, ring[1:]+ring[:1])):
                v = sign(data.get(p, 2), data.get(q, 2))
                if v:
                    ports[i, j, k] = v
        assert len(full) == 7 and len(ports) == 5
        return set(full), set(ports), sum(v for (x, _, _), v in full.items() if x >= w)

    ar, pr, dr = inspect()
    for y in (4, 8):
        data[w, y], data[w, y+1] = 0, 1
    ab, pb, db = inspect()
    assert ar == ab and pr == pb and (dr, db) == (2, -2)
    return len(ar), len(pr), dr, db


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for variant in (False, True):
        print("named" if variant else "hidden", run(3, variant))
    print("unsigned", unsigned())
    cycle()
