"""Check the local encoding on small synthetic graphs, not by following paths."""
from dataclasses import dataclass, fields
from itertools import product

from tiles import check_mesh

# Numeric evaluation uses bits. A second interpretation unions the named
# supports of all operands, including both arms of every multiplexer.
class Support(frozenset):
    def merge(self, rhs):
        return Support(self.union(rhs)) if isinstance(rhs, Support) else self

    __and__ = __or__ = __xor__ = merge
    __rand__ = __ror__ = __rxor__ = merge


def mux(cond, high, low):
    return (cond & high) | ((1 ^ cond) & low)


@dataclass
class Word:
    a: list
    b: list
    c: list
    d: list
    e: list
    wrap: int

    def flat(self):
        return self.a + self.b + self.c + self.d + self.e + [self.wrap]


class Traces:
    """Build small NAND diagrams for synthetic partial one-to-one maps."""
    def __init__(self, n, edges):
        self.n = n
        self.out = dict(edges)
        self.inc = {y: x for x, y in edges}
        assert len(self.out) == len(edges) == len(self.inc)
        self.gates = {}
        names = {}

        def nand(x, y):
            key = tuple(sorted((x, y)))
            if key not in names:
                names[key] = n + 1 + len(names)
                self.gates[names[key]] = key
            return names[key]

        def neg(x):
            return nand(x, x)

        def lookup(table, i=1):
            if len(set(table)) == 1:
                one = nand(1, neg(1))
                return one if table[0] else neg(one)
            mid = len(table) // 2
            return nand(nand(neg(i), lookup(table[:mid], i+1)),
                        nand(i, lookup(table[mid:], i+1)))

        def outputs(mapping):
            vals = [mapping.get(x, x) for x in range(2**n)]
            tags = [int(x in mapping) for x in range(2**n)]
            return [None] + [lookup([(y >> k) & 1 for y in vals])
                             for k in reversed(range(n))], lookup(tags)

        self.succ, self.o = outputs(self.out)
        self.pred, self.i = outputs(self.inc)
        self.q = self.n + len(self.gates)
        self.end = 2 * self.q
        self.zero = [0] * (self.q + 1)

    def trace(self, x):
        a = [0] + [int(b) for b in f"{x:0{self.n}b}"]
        for j, (l, r) in self.gates.items():
            assert len(a) == j
            a.append(1 ^ (a[l] & a[r]))
        return a

    def expected(self, x, y, t):
        # At t=0 only x matters. Otherwise x -> y is an actual edge.
        q, z = self.q, self.end
        a, b = self.trace(x), self.trace(y)
        prev = t - 1 if t else z if x in self.inc else 0
        after = (t + 1) % (z + 1) if t or x in self.out else 0
        def prefix(vec, length):
            return [0] + [vec[j] if j <= length else 0 for j in range(1, q+1)]
        ones = [1] * (q + 1)
        return Word(prefix(a, z-t), prefix(b, t), [0] + [1]*t + [0]*(z-t),
                    prefix(ones, z-prev), prefix(ones, after), int(prev == z))

    def symbolic(self):
        def group(key, n):
            return [0] + [Support([(key, j)]) for j in range(1, n+1)]
        return Word(*(group(f.name, self.end if f.name == "c" else self.q)
                      for f in fields(Word)[:-1]), Support(["wrap"]))

    def checks(self, w):
        a, b, c, d, e, r = w.a, w.b, w.c + [0], w.d, w.e, w.wrap
        q, z = self.q, self.end
        for j in range(1, z):
            yield c[j] | (1 ^ c[j+1])
        yield 1 ^ r ^ ((1 ^ c[1]) & a[self.i])
        yield (1 ^ c[1]) | c[q+1] | a[self.o]
        yield (1 ^ c[q]) | b[self.i]
        yield (1 ^ e[1]) | c[1] | a[self.o]
        yield (1 ^ e[1]) | (1 ^ c[z])
        yield (1 ^ c[1]) | c[z] | e[1]
        yield (1 ^ a[self.o]) | c[z] | e[1]
        for j in range(1, q+1):
            if j > 1:
                yield 1 ^ e[j] ^ (c[j-1] & (1 ^ c[z]))
            yield 1 ^ d[j] ^ (1 ^ (c[z+2-j] | r))
            for vec, live in ((a, 1 ^ c[z+1-j]), (b, c[j])):
                yield live | (1 ^ vec[j])
                if j > self.n:
                    l, k = self.gates[j]
                    yield (1 ^ vec[j]) | (1 ^ vec[l]) | (1 ^ vec[k])
                    yield (1 ^ live) | vec[l] | vec[j]
                    yield (1 ^ live) | vec[k] | vec[j]
        for j in range(1, self.n+1):
            for l, k in ((self.succ[j], j), (j, self.pred[j])):
                yield c[z+1-l] | (1 ^ b[k]) | a[l]
                yield (1 ^ c[k]) | (1 ^ a[l]) | b[k]

    def step(self, w, forward):
        a, b, c, d, e, r = w.a, w.b, w.c + [0], w.d, w.e, w.wrap
        q, z = self.q, self.end
        ix, ox = a[self.i], a[self.o]
        aa, bb, dd, ee = [0], [0], [0], [0]
        if forward:
            cc = [0, e[1]] + [c[j-1] & (1 ^ c[z]) for j in range(2, z+1)]
            rr = c[z] | (r & (1 ^ ox))
        else:
            cc = [0] + [c[j+1] | r for j in range(1, z+1)]
            rr = c[1] & (1 ^ c[2]) & ix
        for j in range(1, q+1):
            h = z+1-j
            if j <= self.n:
                make_a = mux(c[h], b[self.pred[j]], a[j])
                make_b = mux(c[j], b[j], a[self.succ[j]])
            else:
                l, k = self.gates[j]
                make_a = 1 ^ (a[l] & a[k])
                make_b = 1 ^ (b[l] & b[k])
            if forward:
                aa.append(mux(c[z], b[j], a[j] & (1 ^ c[h-1])))
                bb.append(e[j] & make_b)
                dd.append((1 ^ c[h]) & ((1 ^ r) | ox))
                keep = e[1] | (c[z] & b[self.o]) if j == 1 else e[j-1]
                ee.append(keep & (1 ^ cc[z]))
            else:
                aa.append(d[j] & make_a)
                bb.append(mux(r, a[j], c[j+1] & b[j]))
                dd.append((1 ^ rr) if j == 1 else (1 ^ c[h+2]) & (c[2] | (1 ^ ix)))
                ee.append((c[1] | ((1 ^ ix) & ox)) if j == 1 else c[j])
        return Word(aa, bb, cc, dd, ee, rr)

    def check(self):
        w = self.symbolic()
        widths = [len(expr) for expr in self.checks(w)]
        assert max(widths) == 3
        def supports(forward):
            return [len(expr) for expr in self.step(w, forward).flat() if isinstance(expr, Support)]
        assert max(supports(False) + supports(True)) == 4

        # Construct the expected graph from edges and stage numbers only.
        base = [self.expected(x, 0, 0) for x in range(2**self.n)]
        pairs = []
        for x, y in self.out.items():
            path = [base[x]] + [self.expected(x, y, t) for t in range(1, self.end+1)] + [base[y]]
            pairs.extend(zip(path, path[1:]))
        for x, v in enumerate(base):
            if x not in self.out:
                assert self.step(v, True) == v
            if x not in self.inc:
                assert self.step(v, False) == v
            assert all(self.checks(v))
        for v, w in pairs:
            assert all(self.checks(w))
            assert self.step(v, True) == w
            assert self.step(w, False) == v
        # Include splices between unrelated complete input assignments. The
        # NAND traces are internally correct but their partial overlap may fail.
        valid = [*base, *(x for x, y in pairs if x.c[1])]
        wanted = {tuple(x.flat()) for x in valid}
        assert len(valid) == len(wanted) == 2**self.n + len(self.out)*self.end
        splices = 0
        for x, y, t in product(range(2**self.n), range(2**self.n), range(self.end+1)):
            w = self.expected(x, y, t)
            assert all(self.checks(w)) == (tuple(w.flat()) in wanted)
            splices += 1
        # Flip every data, clock and mask coordinate along a short edge.
        count = 0
        if self.n == 1:
            for w in valid:
                for name in ("a", "b", "c", "d", "e", "wrap"):
                    arr = getattr(w, name)
                    for i in range(1, len(arr)) if isinstance(arr, list) else [None]:
                        if i is None:
                            w.wrap ^= 1
                        else:
                            arr[i] ^= 1
                        assert all(self.checks(w)) == (tuple(w.flat()) in wanted)
                        count += 1
                        if i is None:
                            w.wrap ^= 1
                        else:
                            arr[i] ^= 1
        return len(pairs), count, splices


def doors():
    # All CCW triangle words and the opposite traversal of each joint edge.
    step = {(1, 2): 1, (2, 1): -1}
    for a, b, c in product(range(3), repeat=3):
        w = (a, b, c)
        sides = [step.get(edge, 0) for edge in zip(w, (b, c, a))]
        assert max(sides.count(1), sides.count(-1)) <= 1
        assert (sum(map(abs, sides)) == 1) == (len(set(w)) == 3)
        if len(set(w)) == 3:
            assert sum(sides) == (1 if (b-a) % 3 == 1 else -1)
        assert sides[0] == -step.get((b, a), 0)


def joint_mesh():
    # Mixed example with a source and a sink away from the distinguished path.
    # Compute each side proposal separately, then verify reciprocity and sign.
    labels = check_mesh([2, 1, 2, 1], [0, 3, 0, 3])
    n, side, a = 4, 256, 96
    source = None
    entry = (a+7, 0, 0)
    outgoing, incoming = {source: entry}, {}
    triangles = 0
    for x in range(side):
        for y in range(side-x):
            for k in range(1 + int(x+y+1 < side)):
                triangles += 1
                u = x, y, k
                if k:
                    points = (x+1, y+1), (x, y+1), (x+1, y)
                    adj = (x, y+1, 0), (x, y, 0), (x+1, y, 0)
                else:
                    points = (x, y), (x+1, y), (x, y+1)
                    adj = (x, y-1, 1) if y else source, (x, y, 1), (x-1, y, 1)
                for i, v in enumerate(adj):
                    pair = labels.get(points[i], 0), labels.get(points[(i+1) % 3], 0)
                    if pair == (1, 2):
                        assert u not in incoming
                        incoming[u] = v
                    if pair == (2, 1):
                        assert u not in outgoing
                        outgoing[u] = v
    assert triangles == side**2
    assert len(incoming) == len(outgoing)
    assert all(incoming[v] == u for u, v in outgoing.items())
    found = []
    for u in (incoming.keys() ^ outgoing.keys()) - {source}:
        v = (u[0] - a) // 16
        assert (u[0] >= side//2) == (v >= n//2)
        found.append((v, 1 if u in incoming else -1))
    assert sorted(found) == [(1, 1), (2, 1), (3, -1)]
    print(triangles, "triangles in mixed example, reciprocal doors and signed endpoints agree")


def tests():
    doors()
    joint_mesh()
    cases = [
        (1, [(0, 1)]),
        (2, [(0, 1), (2, 3)]),
        (2, [(0, 2), (3, 1)]),
        (2, [(0, 3), (3, 2), (2, 1)]),
        (3, [(0, 2), (2, 4), (5, 7), (1, 3), (3, 1)]),
        (3, [(0, 3), (4, 1), (5, 2), (7, 6), (6, 7)]),
    ]
    checks = [Traces(n, edges).check() for n, edges in cases]
    print("27 triangle words, 6 diagrams, maximum validation width 3 and update width 4")
    moves, flips, splices = map(sum, zip(*checks))
    print(moves, "directed steps checked in both directions,", flips,
          "single-coordinate perturbations,", splices, "combinations of traces and phases")


if __name__ == "__main__":
    tests()
