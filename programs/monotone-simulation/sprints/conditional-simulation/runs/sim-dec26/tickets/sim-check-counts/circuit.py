"""Independent positive decoder. Each wire packs parallel Boolean tests.

Only the input supplier and assertions inspect test words. All loops,
indices and choices of gates in the circuit depend on dimensions alone.
"""
from functools import lru_cache
from math import isqrt
from random import Random


class Gates:
    def __init__(self, trials):
        self.one = (1 << trials) - 1
        self.size = 0

    def both(self, x, y):
        self.size += 1
        return x & y

    def either(self, x, y):
        self.size += 1
        return x | y

    def unary(self, bits):
        # Index 0 is the true constant. Compute every remaining threshold.
        row = [self.one]
        for bit in bits:
            row.append(0)
            for k in range(len(row)-1, 0, -1):
                row[k] = self.either(row[k], self.both(bit, row[k-1]))
        return row

    def threshold(self, unary, k):
        if k <= 0:
            return self.one
        return unary[k] if k < len(unary) else 0

    def absent(self, h, flags):
        # flags[i][j] asserts the ith count is exactly j.
        # Route every triple to its fixed child buckets. Parity is a
        # property of the integer gate addresses, never a test on a wire.
        if h == 0:
            return [flags[0][0]]
        r = 2**h - 1
        d = length(h-1)
        left, right, tail = [], [], []
        for u, v in zip(flags[:r], flags[r:2*r]):
            xs, ys, zero = [0]*(d+1), [0]*(d+1), 0
            for i, fu in enumerate(u):
                for j, fv in enumerate(v):
                    pair = self.both(fu, fv)
                    for c, fc in enumerate(flags[-1]):
                        x, bit = divmod(i + j - c, 2)
                        y = i - x - bit
                        if 0 <= x <= d and 0 <= y <= min(c, d):
                            term = self.both(pair, fc)
                            xs[x] = self.either(xs[x], term)
                            ys[y] = self.either(ys[y], term)
                            if bit == 0:
                                zero = self.either(zero, term)
            left.append(xs)
            right.append(ys)
            tail.append(zero)
        return self.absent(h-1, left) + self.absent(h-1, right) + tail


def length(h):
    return 1 + h*2**h


def queries(h):
    if h == 0:
        return [frozenset([0])]
    sub = queries(h-1)
    d = length(h-1)
    offset = frozenset(range(d, 2*d))
    shifted = [frozenset(d+i for i in q) for q in sub]
    top = [q | shifted[i] | {2*d+i} for i, q in enumerate(sub)]
    bottom = [q | (offset - shifted[i]) for i, q in enumerate(sub)]
    return top + bottom + [offset]


class Layout:
    def __init__(self, m, g):
        self.m, self.g = m, g
        self.side = s = isqrt(isqrt(m))
        self.b = b = (m+s*s-1)//(s*s)
        self.h = 0
        while length(self.h) < b:
            self.h += 1
        self.rows = [frozenset(range(i*b, min((i+1)*b, m))) for i in range(s*s)]
        self.sets = set(self.rows)
        self.data = []
        for i, row in enumerate(self.rows):
            masks = [row.intersection(i*b+k for k in q) for q in queries(self.h)]
            self.data.append(masks)
            self.sets.update(masks)
            self.sets.update(row-q for q in masks)
        self.lines = {}
        for j in range(g+1):
            for i in range(s*s):
                x, y = divmod(i, s)
                rows = tuple(u*s+v for u in range(s) for v in range(s)
                             if v-y == j*(u-x))
                columns = [frozenset(w*b+k for w in rows if w*b+k < m)
                           for k in range(b)]
                self.sets.update(columns)
                self.lines[i, j] = (tuple(w for w in rows if w != i), columns)
        self.sets.discard(frozenset())

    def acquire(self, gates, inputs):
        return {q: gates.unary(inputs[i] for i in sorted(q)) for q in self.sets}

    def outputs(self, gates, rails, targets):
        # No access to the original input or its signs.
        rails = dict(rails)
        rails[frozenset()] = [gates.one]

        def totals(rows):
            return [u for w in rows for u in rails[self.rows[w]][1:]]

        @lru_cache(None)
        def stars(neighbors):
            sub = gates.unary(totals(neighbors))
            complements = {}
            for w in neighbors:
                other = totals(u for u in neighbors if u != w)
                for q in self.data[w]:
                    complements[w, q] = gates.unary(other + rails[self.rows[w]-q][1:])
            return sub, complements

        @lru_cache(None)
        def claims(neighbors, t):
            _, complements = stars(neighbors)
            results = []
            for w in neighbors:
                flags = []
                for q in self.data[w]:
                    outside = complements[w, q]
                    flags.append([gates.both(f, gates.threshold(outside, t-k))
                                  for k, f in enumerate(rails[q])])
                results.append(gates.absent(self.h, flags))
            return results

        out = {}
        for i in targets:
            origin, col = divmod(i, self.b)
            remaining = set(range(len(self.rows)))
            credits = []
            for j in range(self.g+1):
                neighbors, columns = self.lines[origin, j]
                assert remaining.issuperset(neighbors)
                remaining.difference_update(neighbors)
                sub, _ = stars(neighbors)
                line = rails[columns[col]][1:]
                suffix = 0
                for t in range(self.b*len(neighbors), -1, -1):
                    zeros = [row[col] for row in claims(neighbors, t)]
                    test = gates.threshold(gates.unary(line + zeros), len(neighbors)+1)
                    guarded = gates.both(gates.threshold(sub, t), test)
                    suffix = gates.either(suffix, guarded)
                    credits.append(suffix)
            sums = gates.unary(credits + totals(sorted(remaining)))
            out[i] = [gates.threshold(sums, a+self.g+1) for a in range(self.m+1)]
        return out


def pack(values):
    # The following functions supply checks, external to the counted circuit.
    return int("".join("1" if x else "0" for x in values), 2)


def check(N, m, words, targets):
    g = 1 + isqrt((N-1).bit_length()-1)
    net = Layout(m, g)
    gates = Gates(len(words))
    raw = [pack((x >> i) & 1 for x in words) for i in range(m)]
    rails = net.acquire(gates, raw)
    front = gates.size
    assert front == sum(len(q)*(len(q)+1) for q in net.sets)
    out = net.outputs(gates, rails, targets)
    comparisons = 0
    for a in range(m+1):
        valid = pack(a <= x.bit_count() <= a+g for x in words)
        for i in targets:
            assert (out[i][a] ^ raw[i]) & valid == 0, (N, m, i, a)
        comparisons += len(targets)*valid.bit_count()

    # Independent rail bits need not describe unary sequences or words.
    gates = Gates(64)
    rng = Random(900 + m)
    low, high = {}, {}
    for q in sorted(net.sets, key=sorted):
        lo = [rng.getrandbits(64) for _ in q]
        low[q] = [gates.one] + lo
        high[q] = [gates.one] + [z | rng.getrandbits(64) for z in lo]
    below = net.outputs(gates, low, targets)
    cost = gates.size
    above = net.outputs(gates, high, targets)
    assert gates.size == 2*cost
    for i in targets:
        for l, h in zip(below[i], above[i]):
            assert l | h == h
    print("N m", N, m, "queries", len(net.sets), "targets", len(targets),
          "gates", front, cost, "checks", comparisons,
          "ordered rails", 64*len(targets)*(m+1))


def controls():
    # An injective triple of counts even with row complements can conceal
    # a deletion. Words have coordinate zero at the least significant bit.
    qs = queries(1)
    qs += [frozenset(range(3))-q for q in qs]

    def code(word):
        return tuple(sum((word >> i) & 1 for i in q) for q in qs)

    assert len(set(map(code, range(8)))) == 8
    assert all(x <= y for x, y in zip(code(4), code(3)))
    # Deletion against g+1 insertions, concentrated trades, one high
    # exchanged in each of several rows, both endpoints, and padding.
    for N, m in [(16, 16), (64, 17), (2**65, 17), (81, 81), (256, 256)]:
        g = 1 + isqrt((N-1).bit_length()-1)
        if m <= 17:
            words = range(2**m)
        else:
            rng = Random(m)
            words = [0, 1, (1 << m)-1, ((1 << (g+1))-1) << 1]
            for n in (1, g, m//3, m//2):
                for shift in (0, g):
                    if 2*n+shift > m:
                        continue
                    x, y = (1 << n)-1, ((1 << (n+shift))-1) << n
                    words.extend((x, y))
                    indices = rng.sample(range(m), 2*n+shift)
                    words.extend((sum(1 << j for j in indices[:n]),
                                  sum(1 << j for j in indices[n:])))
            words.extend(rng.getrandbits(m) for _ in range(256))
        if m == 256:
            # One deletion hidden in the row counts and on two of four
            # nonsingleton lines. Both words lie in the band starting at 1.
            net = Layout(m, g)
            x = 1 << 2
            y = 3 + (1 << (4*16+2)) + (1 << (5*16+2))
            assert y.bit_count() - x.bit_count() == g
            for w, row in enumerate(net.rows):
                for q in [row] + net.data[w] + [row-q for q in net.data[w]]:
                    assert sum(x >> i & 1 for i in q) <= sum(y >> i & 1 for i in q)
            losses = []
            for j in range(g+1):
                neighbors, columns = net.lines[0, j]
                assert neighbors
                if sum(x >> i & 1 for i in columns[2]) > sum(y >> i & 1 for i in columns[2]):
                    losses.append(j)
            assert losses == [2, 3]
            spread = sum(1 << (16*i) for i in range(16))
            words.extend((x, y, spread, spread << 1))
        targets = range(m) if m < 256 else (0, 2, 9, 255)
        check(N, m, words, targets)


if __name__ == "__main__":
    controls()
