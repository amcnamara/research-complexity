"""Test the local routing in flow.md against full path enumeration.

Local evaluation gets only one row, one column and a bounded number of
incident edges. Enumeration and large arrays below are for the audit.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"bit-port-parity"))
from layout import inspect, entry, neighbor, blank, S, tiles

D, E, U, W, IN = range(5)
DELTA = ((0, -1), (1, 0), (0, 1), (-1, 0))
ORDER = (D, U, W, E, IN)
BG = (2,)*(S+1)
PAIR = "pair"


@cache
def check_tile(kind):
    if kind != PAIR:
        return inspect(kind)
    a = {(x, y): 2 for x, y in product(range(S+1), repeat=2)}
    a[18, 18], a[19, 19] = 0, 1
    signs, ports = tiles["inspect"](a)
    assert not ports and sorted(signs) == [-1, 1]
    return signs, (BG,)*4


def steps(points):
    """All directed edges between successive waypoints, including outside."""
    for (x, y), (a, b) in zip(points, points[1:]):
        assert (x == a) != (y == b)
        dx = (a > x)-(a < x)
        dy = (b > y)-(b < y)
        while (x, y) != (a, b):
            yield (x, y), (x+dx, y+dy)
            x, y = x+dx, y+dy


class Box:
    def __init__(self, r, m, ports, edges, supplied=False, east_neighbor=False):
        self.r, self.m = r, m
        self.n = r+4*m+1
        self.h = self.n+3
        self.l = 1 << (3*self.n+2*m+11).bit_length()
        self.ports = dict(ports)
        self.pair, self.neighbor = supplied, east_neighbor
        self.inlet = (IN, 0) in ports
        self.succ, self.pred = {}, {}
        self.reads = set()
        for u, v in edges:
            if isinstance(u, tuple):
                u = self.term(*u)
            if isinstance(v, tuple):
                v = self.term(*v)
            assert 0 <= u < self.n and 0 <= v < self.n
            assert u not in self.succ and v not in self.pred
            self.succ[u], self.pred[v] = v, u
        for v in range(r, self.n):
            d, j = self.port(v)
            assert (v in self.succ)-(v in self.pred) == ports.get((d, j), 0)
            if v in self.succ and v in self.pred:
                assert self.succ[v] == v
        self.succ = {u: v for u, v in self.succ.items() if u != v}
        self.pred = {v: u for u, v in self.succ.items()}

    def term(self, d, j):
        return self.r+self.m*ORDER.index(d)+j

    def port(self, v):
        k, j = divmod(v-self.r, self.m)
        return ORDER[k], j

    def col(self, v, out=False):
        return self.m+4+2*v+int(out and v < self.r)

    def turn(self, d, j):
        return self.h+1+{D: j, U: self.m+j, W: 2*self.m+1+j,
                         E: 2*self.m+1+j, IN: 2*self.m}[d]

    def expected(self):
        """Expand full routes. Ignore isolated points."""
        a = defaultdict(lambda: [0]*4)

        def add(points):
            for p, q in steps(points):
                side = DELTA.index((q[0]-p[0], q[1]-p[1]))
                for z, d, sign in ((p, side, -1), (q, side ^ 2, 1)):
                    if min(z) >= 0 and max(z) < self.l:
                        assert a[z][d] == 0
                        a[z][d] = sign

        for u, v in self.succ.items():
            x, y = self.col(u, True), self.col(v)
            add([(x, self.h), (x, u+1), (y, u+1), (y, self.h)])
        for v in range(self.r):
            if v in self.pred and v in self.succ:
                add([(self.col(v), self.h), (self.col(v, True), self.h)])
        for (d, j), sign in self.ports.items():
            c = self.col(self.term(d, j))
            y = self.turn(d, j)
            path = [(c, self.h), (c, y)]
            if d in (W, E):
                path += [(-1 if d == W else self.l, y)]
            else:
                x = self.l-1 if d == IN else 2+j
                path += [(x, y), (x, self.l if d == U else -1)]
            add(path[::-1] if sign > 0 else path)
        return {k: tuple(v) for k, v in a.items()}

    def local(self, x, y):
        """Inverse lookup. No loop over slots or vertices."""
        side = [0]*4

        def edge(v, out):
            if 0 <= v < self.n:
                self.reads.add(("graph", v))
                return (self.succ if out else self.pred).get(v)
            return None

        def port(d, j):
            self.reads.add(("port", d, j))
            return self.ports.get((d, j), 0)

        def line(d, pos, start, end, sign):
            if start > end:
                start, end, sign = end, start, -sign
            if sign and start < pos <= end:
                assert not side[d]
                side[d] = sign
            if sign and start <= pos < end:
                assert not side[d ^ 2]
                side[d ^ 2] = -sign

        u = y-1
        if 0 <= u < self.n:
            v = edge(u, True)
            if v is not None:
                line(W, x, self.col(u, True), self.col(v), 1)
        v, b = divmod(x-self.m-4, 2)
        if 0 <= v < self.n:
            if v < self.r or not b:
                if v < self.r:
                    out = bool(b)
                    if y == self.h and edge(v, False) is not None and edge(v, True) is not None:
                        line(W, x, self.col(v), self.col(v, True), 1)
                else:
                    d, j = self.port(v)
                    sign = port(d, j)
                    out = sign > 0
                    line(D, y, self.turn(d, j), self.h, sign)
                other = edge(v, out)
                if other is not None:
                    if out:
                        line(D, y, self.h, v+1, 1)
                    else:
                        line(D, y, other+1, self.h, 1)
        if 2 <= x < self.m+2:
            j = x-2
            for d in (D, U):
                line(D, y, -1 if d == D else self.l, self.turn(d, j), port(d, j))
        if x == self.l-1:
            line(D, y, -1, self.turn(IN, 0), port(IN, 0))
        for d in ORDER:
            j = y-self.turn(d, 0)
            if 0 <= j < (1 if d == IN else self.m):
                a = {W: -1, E: self.l, IN: self.l-1}.get(d, 2+j)
                line(W, x, a, self.col(self.term(d, j)), port(d, j))
        return tuple(side)


def audit(b):
    expect = b.expected()
    stats = Counter(boxes=1)
    faces = Counter()
    flux = {}
    prev = {}
    for y, x in product(range(b.l), repeat=2):
        b.reads.clear()
        kind = b.local(x, y)
        assert kind == expect.get((x, y), blank), (x, y, kind, expect.get((x, y)))
        assert len(b.reads) <= 6
        if b.inlet and (x, y) == (b.l-1, 0):
            assert kind == (1, 0, -1, 0)
            kind = entry
        if b.neighbor and (x, y) == (0, 0):
            assert kind == blank
            kind = neighbor
        if b.pair and (x, y) == (1, b.l-2):
            assert kind == blank
            kind = PAIR
        signs, sides = check_tile(kind)
        stats["crossings"] += int(isinstance(kind, tuple) and all(kind))
        stats["tiles"] += 1
        faces.update(signs)
        if x:
            assert sides[W] == prev[x-1][E]
        if y:
            assert sides[D] == prev[x][U]
        prev[x] = sides
        for d, z in ((D, y), (E, b.l-1-x), (U, b.l-1-y), (W, x)):
            if z:
                continue
            word = sides[d]
            if kind == entry:
                assert word == ((2,)*(S-1)+(0, 1) if d == D else (1,)*3+(2,)*(S-2))
                if d == D:
                    flux[IN, 0] = 1
            elif kind == neighbor:
                assert word == ((1,)+(2,)*S if d == D else (1,)*3+(2,)*(S-2))
            elif word != BG:
                j = x-2 if d in (D, U) else y-b.turn(d, 0)
                assert 0 <= j < b.m
                a = b.ports[d, j]
                z = (a < 0) ^ (d >= 2)
                assert word == (2,)*17+(int(z), int(not z))+(2,)*18
                flux[d, j] = a
    assert flux == b.ports
    wanted = Counter((v in b.pred)-(v in b.succ) for v in range(b.r))
    del wanted[0]
    if b.pair:
        wanted.update((-1, 1))
    assert faces == wanted and faces[1]-faces[-1] == sum(flux.values())
    assert bool(sum(flux.values())) == bool(faces)
    stats["faces"] += sum(faces.values())
    stats["neutral_pairs"] += int(len(flux) == 2 and not faces)
    stats["mixed"] += int(len(flux) == 3 and abs(sum(flux.values())) == 1)
    return stats


def cases():
    # One slot per wall, plus the opposite extreme of the north wall.
    choices = [(D, 1), (U, 0), (U, 1), (E, 1), (W, 0), (IN, 0)]
    for k in range(4):
        for keys in combinations(choices, k):
            for signs in product((-1, 1), repeat=k):
                p = dict(zip(keys, signs))
                if p.get((IN, 0), 1) < 0:
                    continue
                edges = [(5, 5)]
                if sum(signs):
                    # Detached cancellation, plus one ordinary end per port.
                    edges.append((4, 3))
                    edges += [(a, i) if p[a] == 1 else (i, a) for i, a in enumerate(keys)]
                elif k == 2:
                    a, b = sorted(keys, key=p.get)
                    edges += [(b, a)]
                else:
                    edges += [(4, 2), (2, 1), (1, 4)]
                yield Box(6, 2, p, edges, bool(sum(signs)), (IN, 0) not in p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    total = Counter()
    for b in cases():
        total.update(audit(b))
    print(dict(total))
