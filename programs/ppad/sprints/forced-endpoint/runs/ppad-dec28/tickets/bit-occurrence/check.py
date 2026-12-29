"""Finite wiring and reciprocal-edge tests on the small synthetic controls only.

Numbering is big-endian. A row stores its tuple of input names and its truth
bits as an integer. Bit j is the value on the big-endian input with index j.
"""

from collections import Counter
from itertools import combinations

ID, NOT, AND, OR, AND_NOT, NOT_AND = 2, 1, 8, 14, 4, 2


def number(bits):
    out = 0
    for b in bits:
        out = 2 * out + b
    return out


def bits(n, m):
    return [(n >> k) & 1 for k in reversed(range(m))]


def shift(row, offset, out):
    names, table = row
    mask = number(offset[t] for t in names)
    return names, sum((((table >> (j ^ mask)) & 1) ^ out) << j
                      for j in range(1 << len(names)))


class Trace:
    """Small test fixtures use direct truth tables for the designated leaves."""

    def __init__(self, m, S, P, r):
        assert 1 <= m <= 3
        words = list(range(1 << m))
        self.gates = [None] * m
        self.depth = [1] * m
        self.zero = [0] * m

        def gate(op, *names):
            assert len(names) <= 2
            idx = len(self.gates)
            d = 1 + max((self.depth[t] for t in names), default=1)
            off = (op >> number(self.zero[t] for t in names)) & 1
            self.gates.append(shift((names, op), self.zero, off))
            self.depth.append(d)
            self.zero.append(off)
            return idx

        def copies(u, n):
            v = gate(ID, u)
            if n == 1:
                return [v]
            return copies(v, n // 2) + copies(v, n - n // 2)

        # One root buffer, a proxy and separate literals for every minterm.
        supplied = [copies(k, len(words) + 1) for k in range(m)]
        self.proxy = [a.pop() for a in supplied]

        def fold(op, names):
            if not names:
                return gate(0)
            while len(names) > 1:
                names = [gate(op, a, b) for a, b in zip(names[::2], names[1::2])] + (
                    [names[-1]] if len(names) % 2 else [])
            return names[0]

        matches = []
        for w in words:
            literals = [gate(ID if b else NOT, a.pop())
                        for a, b in zip(supplied, bits(w, m))]
            matches.append(copies(fold(AND, literals), 2 * m + 2))

        def leaf(test):
            taps = [a.pop() for a in matches]
            return gate(ID, fold(OR, [taps[w] for w in words if test(w)]))

        self.S = [leaf(lambda w: bits(S[w], m)[k]) for k in range(m)]
        self.P = [leaf(lambda w: bits(P[w], m)[k]) for k in range(m)]
        self.out = leaf(lambda w: P[S[w]] == w)
        self.inc = copies(leaf(lambda w: S[P[w]] == w), r + r // 2 + 1)
        self.D = max(self.depth)
        self.Q = 2 * self.D + 3
        self.values = []
        for w in words:
            vals = bits(w, m)
            for names, table in self.gates[m:]:
                vals.append((table >> number(vals[k] for k in names)) & 1)
            assert number(vals[k] ^ self.zero[k] for k in self.S) == S[w]
            assert number(vals[k] ^ self.zero[k] for k in self.P) == P[w]
            assert all(vals[k] == (S[P[w]] == w) for k in self.inc)
            self.values.append(vals)
        assert not any(self.values[0])


class Layout:
    def __init__(self, m, S, P):
        r = 2
        while True:
            h = Trace(m, S, P, r)
            if r // 2 >= 2 * m + h.Q:
                break
            r *= 2
        self.h, self.r, self.m = h, r, m
        F, G = [], []

        def allocate(n):
            start = len(F)
            F.extend([None] * n)
            G.extend([None] * n)
            return range(start, start + n)

        def register(j):
            return {t: allocate(1)[0] for t, d in enumerate(h.depth) if d <= j}

        D, Q = h.D, h.Q
        C = 0
        T = list(range(1, D + 2))
        E = list(reversed(range(D + 2, Q)))
        slots = range(Q)
        full = self.full = [register(D) for _ in slots]
        part = self.part = {p: register(j) for side in (T, E)
                            for j, p in enumerate(side)}
        a = self.a = [allocate(r) for _ in slots]
        z = self.z = allocate(r // 2)
        w = self.w = allocate(r // 2)
        fresh = [iter(row[:r // 2]) for row in a]
        for p in slots:
            q = (p + 1) % Q
            for k in range(r):
                F[a[q][k]] = (a[p][k],), ID
                v = a[q][(k + 1) % r]
                if p == C:
                    G[a[p][k]] = (v, z[k // 2]), OR
                elif p == E[0]:
                    G[a[p][k]] = (v, full[C][h.inc[k]]), AND
                else:
                    G[a[p][k]] = (v,), ID
        for k in range(r // 2):
            F[z[k]] = (), 0
            G[z[k]] = (z[k], w[k]), OR
            j = k + r // 2
            leaf = h.inc[r + k]
            F[w[k]] = (a[C][j], full[C][leaf]), AND_NOT
            G[w[k]] = (a[T[1]][j], full[T[1]][leaf]), AND_NOT

        def refresh(A, B, src, dst, p=None, seeds=None):
            for t, name in dst.items():
                assert A[name] is None
                if t >= m:
                    parents, table = h.gates[t]
                    A[name] = tuple(src[k] for k in parents), table
                elif seeds is None:
                    A[name] = (src[t],), ID
                else:
                    k = seeds[t]
                    op = AND_NOT if h.zero[k] else AND
                    A[name] = (next(fresh[p]), full[p][k]), op
            for t, name in src.items():
                assert B[name] is None
                B[name] = (dst[t],), ID

        refresh(F, G, full[C], full[T[0]])
        refresh(F, G, full[E[0]], full[C])
        for j in range(D):
            t, u, e, b = T[j], T[j + 1], E[j], E[j + 1]
            refresh(F, G, full[t], full[u])
            refresh(F, G, part[t], part[u], t, h.S)
            refresh(F, G, full[b], full[e])
            refresh(G, F, part[e], part[b], e, h.P)
        refresh(F, G, part[T[D]], full[E[D]], T[D], h.S)
        refresh(G, F, part[E[D]], full[T[D]], E[D], h.P)

        self.private = []

        def forbid(u, v, op):
            x, y = allocate(2)
            self.private.extend([x, y])
            F[x], F[y] = ((u, v), op), ((x,), ID)
            G[x], G[y] = ((x, y), AND_NOT), ((), 0)

        for p, q in combinations(slots, 2):
            forbid(next(fresh[p]), next(fresh[q]), AND)
        for p in slots:
            for t in h.proxy:
                forbid(next(fresh[p]), full[p][t], NOT_AND)
            flag = h.inc[-1] if p in E else h.out
            forbid(next(fresh[p]), full[p][flag], AND if h.zero[flag] else AND_NOT)

        self.M = len(F)
        J = Q * (Q - 1) // 2 + (m + 1) * Q
        L = len(h.gates)
        assert self.M == Q * L + 2 * sum(D + 1 - d for d in h.depth) + Q * r + r + 2 * J
        self.U = set(a[C]) | set(z)
        offset = [int(k in self.U) for k in range(self.M)]
        self.F, self.G = [[shift(row, offset, offset[k]) for k, row in enumerate(rows)]
                          for rows in (F, G)]
        uses = Counter()
        self.truth = 0
        for names, op in self.F + self.G:
            assert len(set(names)) == len(names) <= 2
            assert 0 <= op < (1 << (1 << len(names)))
            uses.update(names)
            self.truth += 1 << len(names)
        assert max(uses.values()) <= 3
        self.reads = uses.total()

    def word(self, p, x, edge=None, marker=False):
        def ones(wires, value):
            return {pos for k, pos in wires.items() if self.h.values[value][k]}

        active = set(self.a[p]) | ones(self.full[p], x)
        if edge is not None:
            active.update(ones(self.part[p], edge))
        if marker:
            assert p in (0, 1)
            active.update(self.z if p == 0 else self.w)
        return frozenset(active ^ self.U)


def evaluate(rows, batch, mask):
    """Evaluate all test words in parallel, one integer per coordinate."""
    out = []
    for names, op in rows:
        if not names:
            val = mask if op else 0
        elif len(names) == 1:
            val = (0, mask ^ batch[names[0]], batch[names[0]], mask)[op]
        else:
            x, y = (batch[k] for k in names)
            val = 0
            if op & 1:
                val |= mask ^ (x | y)
            if op & 2:
                val |= (mask ^ x) & y
            if op & 4:
                val |= x & (mask ^ y)
            if op & 8:
                val |= x & y
        out.append(val)
    return out


def check(name, m, edges, isolate=()):
    words = range(1 << m)
    S, P = list(words), list(words)
    for x, y in edges:
        S[x], P[y] = y, x
    for k in isolate:
        S[k] = P[k] = 0
    assert P[0] == P[S[0]] == 0 != S[0]
    layout = Layout(m, S, P)
    h, Q, U = layout.h, layout.h.Q, layout.U
    central = [layout.word(0, x, marker=S[P[x]] != x) for x in words]
    assert not central[0]
    assert all(number(k in v for k in range(m)) == x for x, v in enumerate(central))

    # Independent list of expected edges including loops on unused words.
    old = set(edges) | {(x, x) for x in words if x not in isolate and
                        all(x not in edge for edge in edges)}
    assert {(x, y) for x in words for y in words if S[x] == y and P[y] == x} == old
    idle = frozenset(U)
    f, g = {idle: idle}, {idle: idle}
    paths = {}
    for x, y in sorted(old):
        path = ([central[x]]
                + [layout.word(p, x, y, marker=(p == 1 and S[P[x]] != x))
                   for p in range(1, h.D + 2)]
                + [layout.word(p, y, x) for p in range(h.D + 2, Q)]
                + [central[y]])
        assert len(path) == Q + 1
        paths[x] = path
        for u, v in zip(path, path[1:]):
            assert u not in f and v not in g
            f[u], g[v] = v, u
    canonical = set(central) | set(f) | set(g)
    faults = set()
    for p, state in enumerate(paths[0][:-1]):
        # One flipped replica, double activity, leaked inactive root,
        # private-bit faults, and a wrong indicator or marker.
        q = (p + 1) % Q
        for positions in ([layout.a[p][-1]], layout.a[q], [layout.full[q][0]],
                          [layout.private[0]], [layout.private[1]], [layout.z[0]],
                          [layout.w[-1]], [layout.full[p][h.inc[-1]]],
                          [layout.full[p][h.proxy[0]]]):
            faults.add(state.symmetric_difference(positions))
        if p and layout.part[p]:
            faults.add(state ^ {next(reversed(layout.part[p].values()))})
    # Keep only noncanonical injected words. Test both incidences of each.
    faults -= canonical
    tests = list(canonical | faults)
    mask = (1 << len(tests)) - 1

    def pack(vectors):
        columns = [0] * layout.M
        for k, word in enumerate(vectors):
            bit = 1 << k
            for j in word:
                columns[j] |= bit
        return columns

    X = pack(tests)
    for A, B, expected in [(layout.F, layout.G, f), (layout.G, layout.F, g)]:
        Y = evaluate(A, X, mask)
        returned = evaluate(B, Y, mask)
        bad = 0
        for u, v in zip(X, returned):
            bad |= u ^ v
        want = sum(1 << j for j, state in enumerate(tests) if state in expected)
        assert mask ^ bad == want, (name, 'incidence', (mask ^ bad ^ want).bit_count())
        direct = pack(expected.get(state, ()) for state in tests)
        assert all((u & want) == v for u, v in zip(Y, direct))
        if A is layout.G:
            assert all((u >> tests.index(central[0])) & 1 == 0 for u in Y)
    print(name, 'Q', Q, 'M', layout.M, 'reads', layout.reads, 'truth', layout.truth,
          'canonical', len(canonical), 'faults', len(faults))
    return len(canonical), len(faults)


def main():
    for target, loop in [(1, 2), (2, 1)]:
        s, p = [target, 1, 2, 3], list(range(4))
        p[target] = 0
        u, v = (loop, 0), (loop, target)
        assert tuple(map(s.__getitem__, u)) == v
        assert tuple(map(p.__getitem__, v)) == u
        assert s[p[u[1]]] != u[1] and p[s[v[1]]] != v[1]
        assert (loop >> 1) != (target >> 1)

    runs = [
        ('one', 1, [(0, 1)]),
        ('blue', 3, [(0, 1)]),
        ('red', 3, [(0, 4), (5, 6)]),
        ('cycles', 3, [(0, 1), (2, 4), (4, 2)]),
        ('mixed', 3, [(0, 4), (1, 2)]),
        ('mixed-cross', 3, [(0, 1), (2, 4)]),
        ('isolate', 2, [(0, 2), (2, 1)], [3]),
    ]
    counts = [check(*case) for case in runs]
    print('canonical and fault totals', *map(sum, zip(*counts)))


if __name__ == '__main__':
    main()
