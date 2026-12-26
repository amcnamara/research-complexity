"""Finite circuit checks for the nullity review. Python 3, no dependencies.

One integer per wire, bit x = value on input x. Positive operations on wires
are & and |. The only inversion in the simulated circuit is in choose().
Use the finite permutation expansion for the small matching subcircuit.
The general size bound in the review uses an augmenting-path circuit.
"""
from itertools import combinations, permutations


class Plane:
    def __init__(self, n, k):
        self.n, self.k = n, k
        self.edges = [(i, j + n) for i in range(n) for j in range(n)]
        self.m = n * n
        self.vertices = range(2*n)
        self.inc = [[e for e, p in enumerate(self.edges) if i in p] for i in self.vertices]
        self.perms = [tuple(i*n + j for i, j in enumerate(p)) for p in permutations(range(n))]
        self.count = 1 << (self.m + k)
        self.one = (1 << self.count) - 1
        inputs = [self.one // (1 + (1 << (1 << j))) << (1 << j)
                  for j in range(self.m + k)]
        self.x, self.z = inputs[:self.m], inputs[self.m:]
        self.skips = self.scan(self.x)
        self.rank = self.counts(self.skips + self.z)
        self.deleted = []
        for e in range(self.m):
            y = self.x.copy()
            y[e] = 0
            s = self.scan(y)
            self.deleted.append((y, s, self.counts(s + self.z)))
        self.cyclic = self.cycles(self.x)
        self.windows = {}
        self.nots = 0

    def either(self, wires):
        result = 0
        for w in wires:
            result |= w
        return result

    def both(self, wires):
        result = self.one
        for w in wires:
            result &= w
        return result

    def scan(self, x, dual=False):
        # Connectivity before inserting each edge, or its De Morgan dual.
        o = self.one
        if dual:
            g = [[0 if i == j else o for j in self.vertices] for i in self.vertices]
        else:
            g = [[o if i == j else 0 for j in self.vertices] for i in self.vertices]
        skips = []
        for (u, v), bit in zip(self.edges, x):
            if dual:
                skips.append(bit | g[u][v])
                g = [[g[i][j] & (bit | ((g[i][u] | g[v][j]) & (g[i][v] | g[u][j])))
                      for j in self.vertices] for i in self.vertices]
            else:
                skips.append(bit & g[u][v])
                g = [[g[i][j] | (bit & ((g[i][u] & g[v][j]) | (g[i][v] & g[u][j])))
                      for j in self.vertices] for i in self.vertices]
        return skips

    def cycles(self, x):
        out = []
        for e, (u, v) in enumerate(self.edges):
            reached = [self.one if i == u else 0 for i in self.vertices]
            for _ in range(2*self.n - 1):
                prev = reached.copy()
                for j, (s, t) in enumerate(self.edges):
                    if j != e:
                        reached[t] |= x[j] & prev[s]
                        reached[s] |= x[j] & prev[t]
            out.append(x[e] & reached[v])
        return out

    def table(self, bits):
        row = [self.one] + [0] * (len(bits) + 2)
        rows = [row]
        for b in bits:
            row = [self.one] + [v | (b & u) for u, v in zip(row, row[1:])]
            rows.append(row)
        return rows

    def counts(self, bits):
        return self.table(bits)[-1]

    def missing(self, bits, a):
        # Prefix and suffix convolutions for all omitted positions.
        # Exact complementary wires only at total weight a.
        f, r = self.table(bits), self.table(bits[::-1])[::-1]
        return [self.either(f[i][j] & r[i+1][a-j] for j in range(a+1))
                for i in range(len(bits))]

    def parity(self, forest, hole=None):
        # If an edge is prescribed, its two endpoints need degree zero
        # in the remaining matching. Other vertices need degree one.
        messages = {(u, e): (self.one, forest[e])
                    for e, ends in enumerate(self.edges) for u in ends}
        for _ in self.vertices:
            update = {}
            for (u, e) in messages:
                even, odd = self.one, 0
                for h in self.inc[u]:
                    if h == e:
                        continue
                    i, j = self.edges[h]
                    a, b = messages[(i+j-u, h)]
                    even, odd = (even & a) | (odd & b), (even & b) | (odd & a)
                if hole is None or u not in self.edges[hole]:
                    even, odd = odd, even
                update[u, e] = (even, forest[e] & odd)
            messages = update
        return [tuple(messages[u, e][b] & messages[v, e][b] for b in (0, 1))
                for e, (u, v) in enumerate(self.edges)]

    def support(self, cyc, forest, hole=None):
        y = self.parity(forest, hole)
        return [c | p[1] for c, p in zip(cyc, y)]

    def match(self, support, hole=None):
        return self.either(self.both(support[i] for i in p if i != hole)
                           for p in self.perms if hole is None or hole in p)

    def restore(self, e, a):
        y, s, rank = self.deleted[e]
        z = self.missing(s + self.z, a)
        forest = [v & b for v, b in zip(y, z)]
        c = self.cycles(y)
        avoiding = self.match(self.support(c, forest))
        using = self.match(self.support(c, forest, e), e)
        plain = rank[a+1] | (rank[a] & avoiding)
        return plain, plain | (rank[a] & self.x[e] & using)

    def window(self, a):
        if a not in self.windows:
            probes = [self.restore(i, a) for i in range(self.m)]

            def extend(pseudo):
                unskipped = self.scan(pseudo, dual=True)
                forest = [v & b for v, b in zip(self.x, unskipped)]
                accept = self.match(self.support(self.cyclic, forest))
                return self.rank[a+2] | (self.rank[a] & accept)

            plain, restored = (extend(p) for p in zip(*probes))
            assert plain == restored
            self.windows[a] = restored
        return self.windows[a]

    def query(self, nz=None, w=None):
        # Wires for Q or for its dual. The constant-weight code
        # selects coordinates only on permutation words and zero.
        dual = nz is not None
        z = nz if dual else self.z
        add, mul = (self.both, self.either) if dual else (self.either, self.both)
        codes = list(combinations(range(self.k), self.k//2))
        terms = [mul(z)]
        if w is not None:
            terms.append(mul([w[0], w[1]]))  # impossible on the range
            for i in range(self.m):
                code = codes[min(i, 3-i) if self.n == 2 else i]
                terms.append(mul([w[i]] + [z[h] for h in code]))
        return add(terms)

    def single(self, a, dual=False):
        neg = self.missing(self.skips + self.z, a)
        forest = [v & b for v, b in zip(self.x, neg)]
        y = self.parity(forest)
        lo = [c | p[1] for c, p in zip(self.cyclic, y)]
        hi = [row[2][a] & p[0] for row, p in zip(self.deleted, y)]
        permit = [self.both(lo[i] for i in p) for p in self.perms]
        reject = [self.either(hi[i] for i in p) for p in self.perms]
        # Lexicographically first accepted permutation.
        previous, choices = self.one, []
        for good, bad in zip(permit, reject):
            choices.append(good & previous)
            previous &= bad
        word = [self.either(c for p, c in zip(self.perms, choices) if (i in p) != dual)
                for i in range(self.m)]
        val = self.query(neg[self.m:] if dual else None, word)
        return self.rank[a+1] | (self.rank[a] & self.either(permit) & val)

    def choose(self, cuts):
        k = len(cuts)
        depth = (k-1).bit_length()
        assert k > 0
        cuts = cuts + [0] * ((1 << depth)-k)
        active = [self.one]
        for level in range(depth):
            step = 1 << (depth-level-1)
            right = self.either(a & cuts[(2*j+1)*step] for j, a in enumerate(active))
            left = self.one ^ right
            self.nots += 1
            active = [a & b for a in active for b in (left, right)]
        return active[:k]

    def scalar(self):
        blocks = ((self.n-1)**2 + self.k + 1)//2
        cuts = [self.one] + [self.single(2*j, True) for j in range(1, blocks)]
        answer = [self.window(2*j+1) & self.single(2*j+1) for j in range(blocks)]
        flags = self.choose(cuts)
        assert self.nots == (blocks-1).bit_length()
        assert self.either(flags) == self.one
        return self.query() | self.either(a & b for a, b in zip(answer, flags))


def reference(n):
    """Components by union of vertex sets, matchings by permutations."""
    m = n*n
    masks = [sum(1 << (n*i+j) for i, j in enumerate(p)) for p in permutations(range(n))]
    for g in range(1 << m):
        parts = [{i} for i in range(2*n)]
        for e in range(m):
            if g >> e & 1:
                u, v = divmod(e, n)
                merged = parts[u] | parts[n+v]
                for w in merged:
                    parts[w] = merged
        c = len({min(part) for part in parts})
        d = g.bit_count() - 2*n + c
        word = next((p for p in masks if p & g == p), 0)
        yield d, word, all(len(p) % 2 == 0 for p in parts)


def mask(bits):
    buf = bytearray()
    for i, b in enumerate(bits):
        if i % 8 == 0:
            buf.append(0)
        if b:
            buf[-1] |= 1 << (i % 8)
    return int.from_bytes(buf, "little")


def compare(n, k, refs):
    p = Plane(n, k)
    D = (n-1)**2
    if not k:
        # Test the guard on the genuine forest. Inversion here belongs
        # only to the external control, outside the circuit under test.
        assert p.scan(p.cyclic) == p.skips
        forest = [x & (p.one ^ s) for x, s in zip(p.x, p.skips)]
        y = p.parity(forest)
        assert all(not (no & yes) for no, yes in y)
        assert p.both(no | yes for no, yes in y) == mask(even for _, _, even in refs)
    # Check every interval, including intervals conditioned on the address.
    for a in range(D+k):
        expected = mask(d+z.bit_count() >= a + 2 or
                        (d+z.bit_count() >= a and word)
                        for z in range(1 << k) for d, word, _ in refs)
        got = p.window(a)
        assert got == expected, (n, k, a, (got ^ expected).bit_length()-1)
    assert p.nots == 0
    if k:
        codes = [sum(1 << j for j in s) for s in combinations(range(k), k//2)]
        def truth(w, z):
            if z == (1 << k)-1:
                return True
            return any(w >> i & 1 and z & code == code
                       for i, code in enumerate(codes[:2 if n == 2 else n*n]))
        for i in range(n*n):
            z = codes[min(i, 3-i) if n == 2 else i]
            assert all(truth(w, z) == bool(w >> i & 1) for _, w, _ in refs)
        expected = mask(truth(w, z) for z in range(1 << k) for _, w, _ in refs)
        got = p.scalar()
        assert got == expected, (n, k, (got ^ expected).bit_length()-1)
    print(f"n={n} k={k} inputs={p.count} windows={D+k} NOTs={p.nots}", flush=True)


def main():
    for n, widths in [(2, [0, 2, 3, 4, 6, 7, 8]), (3, [0, 5, 6]), (4, [0])]:
        refs = list(reference(n))
        same = 0
        for g, (d, word, _) in enumerate(refs):
            for e in range(n*n):
                if g >> e & 1:
                    continue
                dd, ww, _ = refs[g | (1 << e)]
                assert dd - d in (0, 1)
                if d == dd and word:
                    assert word == ww
                    same += 1
        print(f"n={n} feasible bridge extensions={same}", flush=True)
        for k in widths:
            compare(n, k, refs)


if __name__ == "__main__":
    main()
