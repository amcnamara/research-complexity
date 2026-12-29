"""Signed tree matching from both ends, with an explicit expansion for checks."""
from collections import Counter, defaultdict
from random import Random
from samples import sample


def sign(z):
    return (z > 0)-(z < 0)


def parent(v):
    i, x, y = v
    return i+1, x//2, y//2


def children(v):
    i, x, y = v
    assert i > 0
    return tuple((i-1, 2*x+j % 2, 2*y+j//2) for j in range(4))


class Tree:
    """One group. Positions in each side are in increasing coordinate order.
    Segments on south, east, north, west have signs in positive coordinate
    order. Reverse north and west to obtain the CCW perimeter lists.
    """
    def __init__(self, m, b, width=None, height=None):
        self.m, self.b, self.n, self.h = m, b, 2**m, 4**m
        self.width = width if width is not None else b*self.n
        self.height = height if height is not None else b*self.n
        self.edges = {}
        self.root = (m, 0, 0)
        self.nodes = [(i, x, y) for i in range(m+1)
                      for x in range(self.n >> i) for y in range(self.n >> i)]
        self.t = [1 << min(3*i//2, (m+i)//2) for i in range(m)]
        self.length = [4*b*(1 << i) for i in range(m+1)]
        assert all(z % self.h == 0 for z in self.length)

    def edge(self, v, j):
        i, x, y = v
        side = self.b << i
        a, b = x*side, y*side
        w = min(self.width-a, side)
        h = min(self.height-b, side)
        if w <= 0 or h <= 0 or j >= 2*(w+h):
            return 0
        if j < w:
            return self.edges.get(("h", a+j, b), 0)
        j -= w
        if j < h:
            return self.edges.get(("v", a+w, b+j), 0)
        j -= h
        if j < w:
            return -self.edges.get(("h", a+w-1-j, b+h), 0)
        j -= w
        return -self.edges.get(("v", a, b+h-1-j), 0)

    def full(self, v):
        return [self.edge(v, j) for j in range(self.length[v[0]])]

    def count(self, v, c):
        i = v[0]
        if not i:
            q = sum(self.full(v))
            return sign(q)*((abs(q)+self.h-1-c)//self.h)
        return sample(self.h, self.t[i], c, self.length[i]//self.h,
                      lambda j: self.edge(v, j))

    def trace(self, v, c, index, get):
        """One local lookup. get supplies a signed count for one interface."""
        node, prev, slot = parent(v), v, index
        visits = Counter()
        while True:
            i = node[0]
            visits[i] += 1
            assert visits[i] <= 2
            sides = [(w, get(w, c)) for w in children(node)]
            if i < self.m:
                sides.append((node, -get(node, c)))
            current = next(z for w, z in sides if w == prev)
            assert 0 <= slot < abs(current)
            rank = slot
            for w, z in sides:
                if w == prev:
                    break
                if z*current > 0:
                    rank += abs(z)
            for w, z in sides:
                if z*current >= 0:
                    continue
                if rank < abs(z):
                    break
                rank -= abs(z)
            else:
                return None, (node, prev, c, slot)
            if w[0] == 0:
                return (w, c, rank), None
            prev, slot = w, rank
            node = parent(node) if w == node else w

    def audit(self, stats):
        values = {v: self.full(v) for v in self.nodes}
        q = {v: sum(lst) for v, lst in values.items()}
        f, endpoints = {}, {}
        err = 0
        for v in self.nodes:
            i = v[0]
            if i:
                assert sum(q[w] for w in children(v)) == q[v]
            else:
                plus, minus = ([j for j, a in enumerate(values[v]) if a == s]
                               for s in (1, -1))
                surplus = plus[len(minus):]+minus[len(plus):]
                assert len(surplus) == abs(q[v])
                for j, pos in enumerate(surplus):
                    endpoints[v, j % self.h, j//self.h] = (v, pos)
            if v == self.root:
                continue
            for c in range(self.h):
                f[v, c] = self.count(v, c)
            error = sum(abs(self.h*f[v, c]-q[v]) for c in range(self.h))
            err += error  # scaled by h
            if i == 0:
                assert error <= self.h**2
            else:
                assert max(0, error-self.h**2)**2 <= (
                    4*self.h*self.length[i]**2*self.t[i])

        # Construct a graph with vertex for every slot of every edge, with
        # junction pairs as undirected edges. Hanging slots get a dummy end.
        adj = defaultdict(list)
        hanging = set()
        for v in self.nodes:
            if not v[0]:
                continue
            for c in range(self.h):
                lists = {1: [], -1: []}
                for w in children(v)+(() if v == self.root else (v,)):
                    z = f[w, c] * (-1 if w == v else 1)
                    for r in range(abs(z)):
                        lists[sign(z)].append((w, c, r))
                a, b = lists[1], lists[-1]
                for s, t in zip(a, b):
                    adj[s].append(t)
                    adj[t].append(s)
                for s in a[len(b):]+b[len(a):]:
                    end = (v, s[0], c, s[2])
                    hanging.add(end)
                    adj[s].append(end)
                    adj[end].append(s)
        assert self.h*len(hanging) <= self.h*abs(q[self.root])+2*err
        assert set(endpoints) == {s for s in adj if len(s) == 3 and s[0][0] == 0}
        assert all(len(ns) == (1 if s in endpoints or s in hanging else 2)
                   for s, ns in adj.items())
        seen, expected = set(), {}
        for start in adj:
            if start in seen:
                continue
            comp, todo = set(), [start]
            while todo:
                s = todo.pop()
                if s not in comp:
                    comp.add(s)
                    todo.extend(adj[s])
            seen.update(comp)
            ends = [s for s in comp if len(adj[s]) == 1]
            assert len(ends) == 2
            one, two = ends
            expected[one], expected[two] = two, one
            if one in hanging and two in hanging:
                stats["no leaf"] += 1

        used = set()
        reads = 0

        def get(v, c):
            nonlocal reads
            reads += self.length[v[0]]//self.t[v[0]]
            return f[v, c]  # precomputed for the audit, charged afresh

        pairs = {}
        for s in endpoints:
            reads = 2*self.length[0]
            mate, lost = self.trace(*s, get)
            assert reads <= 12*sum(l//t for l, t in zip(self.length, self.t))
            if lost is not None:
                assert lost == expected[s] and lost in hanging and lost not in used
                used.add(lost)
            else:
                assert mate == expected[s] and mate in endpoints
                assert q[s[0]]*q[mate[0]] < 0
                pairs[s] = mate
        assert all(pairs[t] == s for s, t in pairs.items())
        assert sum(sign(q[s[0]]) for s in endpoints if s not in pairs) == q[self.root]
        stats.update({"groups": 1, "real": len(endpoints), "unmatched": len(used),
                      "paired": len(pairs), "hanging": len(hanging)})
        return endpoints, pairs


def rows(stats):
    # Isolated pairs along sibling walls, one terminal per three positions.
    for m in (1, 2, 3):
        n = 1 << m
        tree = Tree(m, n**3)
        for x in range(1, n, 2):
            for y in range(n):
                for j in range(1, tree.b-1, 3):
                    tree.edges["v", x*tree.b, y*tree.b+j] = -1
        ends, pairs = tree.audit(stats)
        assert ends and len(pairs) == len(ends)
        print("isolated pairs", n, len(ends), len(ends)-len(pairs))


def mixed(stats):
    rng = Random(82911)
    for m, count in ((1, 32), (2, 32), (3, 6)):
        n = 1 << m
        b = n*n
        for r in range(count):
            width, height = (n*b-rng.randrange((n-1)*b) if r % 2 else n*b
                             for _ in range(2))
            tree = Tree(m, b, width, height)
            for axis in ("v", "h"):
                w, h = (width, height) if axis == "v" else (height, width)
                for x in range(b, w, b):
                    for j in range(0, h, 3):
                        xx, yy = (x, j) if axis == "v" else (j, x)
                        tree.edges[axis, xx, yy] = rng.choice((-1, 0, 1))
            tree.edges["h", 1, 0] = 1
            tree.audit(stats)


def noisy(stats):
    # Balanced leaf perimeters with a circulation across four blocks.
    # Uneven offsets can give spurious internal predictions.
    tree = Tree(2, 64)
    for offset in range(1, 32, 3):
        tree.edges["v", 128, 64+offset] = -1
        tree.edges["h", 128+offset, 128] = 1
        tree.edges["v", 128, 128+offset] = 1
        tree.edges["h", 64+offset, 128] = -1
    assert all(sum(tree.full(v)) == 0 for v in tree.nodes)
    assert tree.count((1, 0, 0), 0) == -1
    before = stats["no leaf"]
    ends, pairs = tree.audit(stats)
    assert not ends and not pairs and stats["no leaf"] > before


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    counts = Counter()
    rows(counts)
    mixed(counts)
    noisy(counts)
    print(dict(counts))
