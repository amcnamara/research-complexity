"""Packed Boolean replay of the comparison and the corrected tuple recursion."""
from itertools import product
from functools import reduce
from operator import and_, or_


def bit(z, j):
    return (z >> j) & 1


def positions(z):
    return [i for i in range(z.bit_length()) if bit(z, i)]


class Graph:
    def __init__(self, vertices, edges):
        self.vertices = vertices
        self.edges = edges
        self.inc = {u: [j for j, pair in enumerate(edges) if u in pair] for u in vertices}
        self.tuples = {u: list(product((0, 1), repeat=len(self.inc[u]))) for u in vertices}
        self.pos = {}
        for u in vertices:
            for z in self.tuples[u]:
                self.pos[u, z] = len(self.pos)

    def orders(self):
        return range(1 << len(self.edges))

    def tuple(self, u, row):
        return tuple(bit(row, j) for j in self.inc[u])

    def row(self, x):
        return sum(1 << self.pos[u, self.tuple(u, x)] for u in self.vertices)

    def column(self, slope, demand):
        return sum(1 << j for (u, z), j in self.pos.items()
                   if sum(a * bit(slope, k) for a, k in zip(z, self.inc[u])) % 2 == demand[u])


def pack(words, p):
    return [sum(bit(x, j) << i for i, x in enumerate(words)) for j in range(p)]


def contract(g, rows, labels, words):
    # All wires carry a vector of test lanes, one per input word.
    all_lanes = (1 << len(words)) - 1
    wires = pack(words, len(labels))
    req = {}
    for (u, z) in g.pos:
        req[u, z] = reduce(and_, (wires[i] for i, w in enumerate(labels) if w == u and
                                  any(bit(rows[x], i) for x in g.orders()
                                      if g.tuple(u, x) == z)), all_lanes)
    # Grow a rooted spanning tree.
    root = g.vertices[0]
    order = [root]
    parent = {root: None}
    for u in order:
        for j in g.inc[u]:
            v = next(v for v in g.edges[j] if v != u)
            if v not in parent:
                order.append(v)
                parent[v] = j
    assert set(order) == set(g.vertices)
    chords = [j for j in range(len(g.edges)) if j not in parent.values()]
    total = 0
    for choice in product((0, 1), repeat=len(chords)):
        fixed = dict(zip(chords, choice))
        message = {}
        for u in order[::-1]:
            slots = [j for j in g.inc[u] if j not in fixed]
            table = {tuple(a for j, a in zip(g.inc[u], z) if j not in fixed): req[u, z]
                     for z in g.tuples[u]
                     if all(fixed.get(j, a) == a for j, a in zip(g.inc[u], z))}
            for j in slots.copy():
                if j == parent[u]:
                    continue
                k = slots.index(j)
                slots.remove(j)
                table = {z: reduce(or_, (table[z[:k] + (a,) + z[k:]] & message[j][(a,)]
                                         for a in (0, 1)))
                         for z in product((0, 1), repeat=len(slots))}
            message[parent[u]] = table
        total |= message[None][()]
    return total


def counterexample():
    g = Graph([0, 1, 2], [(0, 1), (1, 2)])
    extra = len(g.pos)
    rows = [g.row(x) | (bit(x, 1) << extra) for x in g.orders()]
    labels = [u for u, _ in g.pos] + [0]
    cols = []
    for d in g.orders():
        for r in (1, 2, 4, 7):
            col = g.column(d, {u: bit(r, u) for u in g.vertices})
            cols.append(col | (int(bool(col & 3)) << extra))
    for x, z in enumerate(rows):
        for y in cols:
            assert z & ~y
            if bit(z & ~y, extra):
                assert not y & (1 << g.pos[0, g.tuple(0, x)])
    out = contract(g, rows, labels, rows + cols)
    assert out == 0b1100
    print("nonlocal row example, false negatives", positions(0b1111 ^ out))


def embed(host, active):
    g = Graph(active, [e for e in host.edges if set(e) <= set(active)])
    rate = min((len(g.tuples[u]) + len(g.tuples[v])) // 2 for u, v in g.edges)
    extra = [j for (u, z), j in host.pos.items() if u not in active and any(z)]
    fixed = sum(1 << j for (u, z), j in host.pos.items() if u not in active and not any(z))
    labels = [active[0]] * len(host.pos)
    group = {}
    for (u, z), j in g.pos.items():
        vals = {g.edges[e]: a for e, a in zip(g.inc[u], z)}
        dst = host.pos[u, tuple(vals.get(host.edges[e], 0) for e in host.inc[u])]
        labels[dst] = u
        group[dst] = 1 << j
    for u in active:
        for _ in range(max(rate - len(g.tuples[u]), 0)):
            dst = extra.pop()
            labels[dst] = u
            group[dst] = sum(1 << j for (v, _), j in g.pos.items() if u == v)
    v = len(host.vertices)
    offset = 15 * (v - 1) // 2
    for _ in range(offset - (len(group) - len(g.pos))):
        fixed |= 1 << extra.pop()

    def image(z):
        return fixed | sum(1 << dst for dst, subset in group.items() if subset & z)

    rows = [image(g.row(x)) for x in g.orders()]
    cols = []
    for d in g.orders():
        slope = sum(bit(d, j) << host.edges.index(e) for j, e in enumerate(g.edges))
        for r in range(1 << len(active)):
            if r.bit_count() % 2 == 0:
                continue
            dem = {u: bit(r, active.index(u)) if u in active else 0 for u in host.vertices}
            col = g.column(d, dem)
            y = image(col)
            assert not y & ~host.column(slope, dem)
            for x, z in enumerate(rows):
                assert z & ~y
                for j in positions(z & ~y):
                    u = labels[j]
                    assert not bit(col, g.pos[u, g.tuple(u, x)])
            cols.append(y)
    assert all(z.bit_count() == v + offset for z in rows)
    gap = len(g.pos) - len(active) - rate
    assert max(map(int.bit_count, cols)) == v + offset + gap
    assert contract(g, rows, labels, rows + cols) == (1 << len(rows)) - 1
    return rows, cols, gap


def sort_network(planes):
    compares = 0

    def pair(x, y):
        nonlocal compares
        compares += 1
        return x | y, x & y

    def merge(a, b):
        if len(a) == 1:
            return list(pair(a[0], b[0]))
        t = [y for x in zip(merge(a[::2], b[::2]), merge(a[1::2], b[1::2])) for y in x]
        for j in range(1, len(t) - 1, 2):
            t[j], t[j+1] = pair(t[j], t[j+1])
        return t

    def sort(x):
        j = len(x) // 2
        return merge(sort(x[:j]), sort(x[j:])) if j else x

    top = sort(planes)
    return top, compares


def replay():
    host = Graph(list(range(8)), list(product(range(4), range(4, 8))))
    p = len(host.pos)
    v = len(host.vertices)
    pieces = [embed(host, active) for active in ([0, 4, 5, 6], [0, 1, 4, 5])]
    good = host.row(0)
    all_ones = (1 << p) - 1
    bad = host.column(0, {u: int(u == 0) for u in host.vertices})
    pos = [good]
    for j in positions(all_ones ^ good):
        pos.append(pos[-1] | (1 << j))
    neg = [bad]
    for j in positions(bad):
        neg.append(neg[-1] ^ (1 << j))
    words = pos + neg
    truth = (1 << len(pos)) - 1
    groups = []
    for rows, cols, gap in pieces:
        y = (1 << len(rows)) - 1
        yes, no = y << len(words), ((1 << len(cols)) - 1) << (len(words) + len(rows))
        truth |= yes
        groups.append((yes, no, gap))
        words.extend(rows + cols)
    mask = (1 << len(words)) - 1
    wires = pack(words, p)
    dnf = 0
    for x in host.orders():
        dnf |= reduce(and_, (wires[host.pos[u, host.tuple(u, x)]] for u in host.vertices))
    assert dnf == truth
    tests, compares = sort_network(wires)
    for j, signal in enumerate(tests):
        assert signal == sum(int(z.bit_count() > j) << i for i, z in enumerate(words))
    span = 15 * v - 16
    k = (span + 1).bit_length() - 1

    def run(depth, cut):
        flags = [(v, p-15, mask)]
        stream = []
        gates = 0
        for d in range(k):
            split = [(a, (a+b+int(d > 0)) // 2, b, flag) for a, b, flag in flags]
            g = reduce(or_, (flag & tests[mid-1] for _, mid, _, flag in split))
            gates += 2 * len(flags) - 1
            u = (mask if bit(cut, depth-1-d) else 0) if d < depth else mask ^ g
            stream.append((u, g))
            flags = [(lo, hi, signal) for a, mid, b, f in split
                     for lo, hi, signal in ((a, mid, f & u), (mid, b, f & g))]
            gates += len(flags)
        tail = dnf
        for u, g in stream[::-1]:
            tail = (u & g) | ((u | g) & tail)
        return stream, tail, gates

    actual, out, gates = run(0, 0)
    assert out == truth and gates < 4 * (1 << k)
    codes = [sum(bit(u, i) << (k-1-j) for j, (u, _) in enumerate(actual))
             for i in range(len(words))]
    passed = []
    cases = 0
    for depth in range(k+1):
        successes = [0] * len(groups)
        prefix = [x >> (k-depth) for x in codes]
        for cut in range(1 << depth):
            _, out, same_gates = run(depth, cut)
            assert same_gates == gates
            want = sum((1 if z < cut else bit(truth, i) if z == cut else 0) << i
                       for i, z in enumerate(prefix))
            assert out == want
            cases += len(words)
            for j, (yes, no, _) in enumerate(groups):
                successes[j] += out & (yes | no) == yes
        for total, (_, _, gap) in zip(successes, groups):
            assert total == int(gap <= span >> depth)
        passed.append(successes)
    print("gaps", [x[2] for x in groups], "success counts by depth", passed)
    print("lanes, forced-prefix lane checks, sort binary, flags binary, NOTs, wrapper binary",
          len(words), cases, 2 * compares, gates, k, 4*k)


if __name__ == "__main__":
    counterexample()
    replay()
