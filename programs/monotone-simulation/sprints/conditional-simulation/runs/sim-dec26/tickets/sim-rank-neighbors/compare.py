"""Exact graph profiles and three simultaneous comparisons on reduced steps."""
from collections import Counter
from itertools import product
from math import comb
from random import Random

from family import Family, add, bits, delete, members, weight
from moves import B, STEPS, selection  # Pinned dense finite selection routine.

assert B == 3 and STEPS == 2


def masks(g, rows, truth):
    """Evaluate the circuit, using population sizes only in fixed thresholds."""
    n, s, d = g.v, g.s, g.d
    degrees = list(map(int.bit_count, rows))
    uni = bits(i for i, x in enumerate(degrees) if x >= n-1)
    high = bits(i for i, x in enumerate(degrees) if x >= s+14*d)
    helpers = bits(i for i in members(high)
                   if (uni & ~(1 << i)).bit_count() >= s
                   and (rows[i] & high).bit_count() >= s+1)
    core = bits(i for i, x in enumerate(degrees)
                if x >= s+6*d+1 and (high & ~(1 << i)).bit_count() >= s+14*d+6
                and rows[i] & helpers)
    answer = sum((rows[i] & core).bit_count() for i in members(core)) >= 2*comb(g.H, 2)
    if truth is None:
        assert not answer and core == 0
        return
    assert (uni, high, helpers, core) == (g.univ, g.Amask, bits(g.helpers), g.Cmask)
    assert answer == truth


class Profiles:
    def __init__(self, g):
        self.g = g
        self.rows = g.rows.copy()
        self.degree = list(map(int.bit_count, self.rows))
        assert max(self.degree[i] for i in members(g.residual)) <= g.s+32*g.d

    def __call__(self, i, j):
        # Store the common universal vertices by multiplicity.
        rows, deg = self.rows, self.degree
        common = rows[i] & rows[j]
        others = tuple(sorted((deg[z] for z in members(common & self.g.residual)), reverse=True))
        return deg[i], deg[j], rows[i] >> j & 1, (common & self.g.univ).bit_count(), others


def order(data):
    a, b, x, k, others = data
    c = k + len(others)
    return x, a-x, b-x, c, a+b-2*x-c


def covers(hi, lo):
    assert all(a >= b for a, b in zip(order(hi), order(lo)))
    assert hi[3] == lo[3] and len(hi[4]) >= len(lo[4])
    assert all(x >= y for x, y in zip(hi[4], lo[4]))


class Scores:
    def __init__(self, g, old, counts):
        self.g = g
        self.guard = frozenset((g.A[0][0], g.A[1][0]))
        self.heavy = {a[-1] for a in g.A}
        self.side = {z: i for i in (0, 1) for z in g.A[i] + g.U[i]}
        a, b, x, k, M = self.direct_hi = old(g.main[0][0], g.main[1][0])
        self.direct_lo = a, b, 0, k, M
        assert (a, b, x, k, k+len(M)) == (g.D, g.D, 1, g.s, g.c)
        for pair in product(*g.main):
            assert old(*pair) == self.direct_hi
            counts["cross"] += 1
        for pair in g.match:
            assert old(*pair) == self.direct_lo
            counts["matching"] += 1
        self.high, self.low = [], []
        for i in (0, 1):
            hi = old(*g.main[i][:2])
            lo = old(g.comp[i][0], g.main[i][0])
            keep = list(hi[4])
            keep.remove(old.degree[g.X[i][2*g.r]])
            assert hi[:4] == lo[:4] == (g.D, g.D, 1, g.s)
            assert lo[4] == tuple(keep) and order(hi)[3] == g.D-1
            self.high.append(hi)
            self.low.append(lo)

    def value(self, test, i, j, data):
        a, b, x, k, other = data
        if i > j:
            i, j, a, b = j, i, b, a
        if test == 2:
            return x * (frozenset((i, j)) == self.guard)
        g = self.g
        w = (173*i + 41*j + i*j) % 53
        c = k + len(other)
        cutoff = (g.D, g.D+1, g.s+14*g.d, g.v-1)[w % 4] if test == 0 else g.D+1
        q = k + sum(x >= cutoff for x in other)
        if test == 0:
            return ((w+1) * x * (q >= g.s+2+4*g.r) * (a >= g.D-i % 4)
                    + (w % 4 + 2) * q + (j % 3) * (a-x))
        heavy = 10**8 if i in self.heavy or j in self.heavy else 1
        return ((1+i % 11)*x*(c >= g.c) + heavy*q
                + (w % 4)*(a+b-2*x-c) + (j % 4)*(b-x))

    def direct(self, test, pair):
        return (self.value(test, *pair, self.direct_hi)
                - self.value(test, *pair, self.direct_lo))

    def incident(self, test, i, j):
        side = self.side[i]
        return (self.value(test, i, j, self.high[side])
                - self.value(test, i, j, self.low[side]))


def compare(g, old, S, e, donors, pivots, counts):
    new = Profiles(g)
    for z in range(g.v):
        loss = old.rows[z] & ~new.rows[z]
        assert loss == (1 << e[1-e.index(z)] if z in e else 0)
        assert new.degree[z] >= old.degree[z]
    # Switches avoiding any two observed vertices exist since at most
    # two different omitted labels can block the two triples.
    triples = [Z[3*g.r:3*g.r+3] for Z in g.Z]
    valid = [(p, q) for p, q in product(*triples) if not (new.rows[p] >> q & 1)]
    for i, j in product(sum(triples, []), repeat=2):
        assert any(i not in pair and j not in pair for pair in valid)
    for p, q in valid:
        rows = new.rows.copy()
        delete(rows, (e[0], p))
        delete(rows, (e[1], q))
        add(rows, *e)
        add(rows, p, q)
        for z in (*e, p, q):
            assert rows[z].bit_count() == new.degree[z]
            assert not old.rows[z] & ~rows[z]
        counts["switches"] += 1

    covers(new(*e), S.direct_lo)
    for pair in pivots:
        covers(new(*pair), S.direct_hi)
        covers(new(*pair), S.direct_lo)
    # All universal labels induce the same profiles at a fixed endpoint.
    for i, a in enumerate(e):
        for z in [g.pad[0], *members(g.residual)]:
            if z in e:
                continue
            if z not in g.main[i]:
                covers(new(a, z), old(a, z))
                counts["other incident"] += 1
                continue
            assert old(a, z) == S.high[i]
            covers(new(a, z), S.low[i])
            counts["twin"] += 1
            for p in donors[i]:
                assert old(p, z) == S.low[i]
                covers(new(p, z), S.high[i])
                covers(new(p, z), S.low[i])
                counts["paying"] += 1

    assert old(*S.guard)[2] == new(*S.guard)[2] == 1
    for test, edge in enumerate(pivots):
        def change(i, j):
            return S.value(test, i, j, new(i, j)) - S.value(test, i, j, old(i, j))
        gap = S.direct(test, e)
        assert change(*edge) >= max(0, gap) >= -change(*e)
        counts["negative direct"] += gap < 0
        for i, a in enumerate(e):
            cols = g.main[i]
            gaps = [S.incident(test, a, z) for z in cols]
            loss = sum(max(x, 0) for x in gaps)
            counts["negative side"] += sum(x < 0 for x in gaps)
            counts["heavy side"] += loss >= 10**8
            assert sum(change(a, z) for z in cols) >= -loss
            for p in donors[i][2*test:2*test+2]:
                assert 2 * sum(change(p, z) for z in cols) >= loss


def run(v, flags, counts, references):
    g = Family(v)
    gen = Random(v + int(flags))
    for r in range(g.d):
        g.begin(r)
        for j in range(STEPS):
            g.levels()
            old = Profiles(g)
            S = Scores(g, old, counts)
            ref = (S.direct_hi, S.direct_lo, *S.high, *S.low)
            assert references.setdefault((v, r, j), ref) == ref
            masks(g, old.rows, True)
            counts["promise"] += 1
            expected = g.W + (j+1)*(20+53*B)
            if flags and (r*STEPS + j) % 5 in (1, 3):
                e = tuple(gen.choice(A) for A in g.main)
                donors = [gen.sample(U, 2*B) for U in g.comp]
                pivots = gen.sample(g.match, B)
                g.advance(e, donors, pivots)
                counts["omitted" if (r*STEPS+j) % 5 == 1 else "overshoot"] += 1
            else:
                e, donors, pivots = selection(g, S, counts)
                g.advance(e, donors, pivots)
                delete(g.rows, e)
                assert weight(g.rows) == expected-1
                masks(g, g.rows, False)
                counts["promise"] += 1
                compare(g, old, S, e, donors, pivots, counts)
                counts["retained"] += 1
                add(g.rows, *e)
            assert weight(g.rows) == expected
        g.synchronize()
        edge = gen.sample(g.core, 2)
        delete(g.rows, edge)
        masks(g, g.rows, False)
        counts["promise"] += 1
        add(g.rows, *edge)
    clique = bits(gen.sample(range(v), g.h))
    rows = [0] * v
    for z in members(clique):
        rows[z] = clique ^ (1 << z)
    assert weight(rows) == comb(g.h, 2)
    masks(g, rows, None)
    counts["isolated failures"] += 1


if __name__ == "__main__":
    counts, references = Counter(), {}
    for v in (3072, 3329):
        for flags in (False, True):
            run(v, flags, counts, references)
            print(v, flags, "cumulative", dict(sorted(counts.items())), flush=True)
