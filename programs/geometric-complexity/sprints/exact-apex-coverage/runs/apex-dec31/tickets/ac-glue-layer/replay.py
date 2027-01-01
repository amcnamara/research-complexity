"""Exact replay of the fixed eight-position example in replay.md.

There are eight prescribed sign words. We use the two stated heights for
each word. All gates below are physical sums and maxima, including the
components of signed pairs. A missing slope means a nonpoint face.
"""

from collections import Counter
from itertools import combinations, product

K = 8
A = 16 * K
J = 32 * K**2
ONE = 2**64
PAIR = 3 * ONE // (16 * K**2)
FREE = (1, 2, 3)
SPARE = (4, 5, 6)
STAR = 7
CHECK = tuple(combinations(SPARE, 2))
PAIRS = tuple(combinations(range(K), 2))
WORDS = tuple(product((0, 1), repeat=3))
LABELS = tuple(product((0, 1), repeat=K))
# Positions in an ambient price vector. Singleton i is in position i+1.
EDGE = {ij: K + 1 + j for j, ij in enumerate(PAIRS)}
DIM = 1 + K + len(PAIRS)
AXES = (0, *(EDGE[0, i] for i in FREE))
ZERO = (0,) * DIM
UNIT = tuple(tuple(int(i == j) for i in range(DIM)) for j in range(DIM))


def markers(x):
    return x[0], x[1], x[2] ^ (x[0] & x[1])


def label(x, eta):
    return (1, *x, 0, 0, 0, eta)


def normal(bits):
    return (1, *(-b for b in bits), *(-bits[i]*bits[j] for i, j in PAIRS))


def minus(u, v):
    return tuple(a-b for a, b in zip(u, v, strict=True))


def contact(x, eta, eps, flips=0, level=None):
    """Prices in common integer units. Only spare pairs may be negative."""
    y = [0] * DIM
    bits = label(x, eta)
    for i in range(STAR):
        y[i+1] = (2*bits[i]-1) * (2*ONE + (i+1)*ONE//16)
    for q in EDGE.values():
        y[q] = PAIR
    for j, edge in enumerate(CHECK):
        sign = markers(x)[j] ^ ((flips >> j) & 1)
        y[EDGE[edge]] = (2*sign-1)*PAIR
    y[STAR+1] = (2*eta-1)*eps - sum(bits[i]*y[EDGE[i, STAR]] for i in range(STAR))
    if level is not None:
        # Give a single negative spare the least absolute singleton.
        # Its magnitude solves (A-1)u - A*P - L_other = level.
        idx = SPARE[0]+1
        y[idx] = 0
        num = A*len(PAIRS)*PAIR + sum(map(abs, y)) + level
        assert 0 < num < (A-1)*ONE
        y = [(A-1)*v for v in y]
        y[idx] = -num
    y[0] = -sum(v*c for v, c in zip(y, normal(bits), strict=True))
    # The other labels are excluded by singleton dominance and the adjacent gap.
    p = sum(abs(y[h]) for h in EDGE.values())
    assert all((2*bits[i]-1)*y[i+1] > p for i in range(STAR))
    assert y[0] > 0 and y[STAR+1] < 0
    t = y[STAR+1] + sum(bits[i]*y[EDGE[i, STAR]] for i in range(STAR))
    assert t == (2*eta-1)*eps*(1 if level is None else A-1)
    return y


def neg(f):
    return f[1], f[0]


class Fixture:
    def add(self, i, j):
        self.gates.append(("+", i, j))
        return DIM + len(self.gates)

    def maximum(self, i, j):
        self.gates.append(("M", i, j))
        return DIM + len(self.gates)

    def plus(self, f, g):
        return self.add(f[0], g[0]), self.add(f[1], g[1])

    def larger(self, f, g):
        i = self.add(f[0], g[1])
        j = self.add(f[1], g[0])
        return self.maximum(i, j), self.add(f[1], g[1])

    def smaller(self, f, g):
        return neg(self.larger(neg(f), neg(g)))

    def total(self, fs):
        z = (0, 0)
        for f in fs:
            z = self.plus(z, f)
        return z

    def pos(self, f):
        return self.larger(f, (0, 0))

    def times(self, n, f):
        assert n > 0 and n & (n-1) == 0
        for _ in range(n.bit_length()-1):
            f = self.plus(f, f)
        return f

    def __init__(self, checked):
        self.checked = checked
        self.gates = []
        raw = [(i+1, 0) for i in range(DIM)]
        singles = raw[1:1+K]
        mags = [self.larger(f, neg(f)) for f in raw[1:]]
        # Read signs of singleton coordinates through minima and maxima.
        a, b, c = (singles[i] for i in FREE)
        ab = self.smaller(a, b)
        z = (a, b, self.larger(self.smaller(c, neg(ab)), self.smaller(neg(c), ab)))
        v = list(z)
        d = singles[0]
        for i in FREE:
            d = self.smaller(d, mags[i])
        for i in SPARE:
            d = self.smaller(d, neg(singles[i]))
        for j in range(checked):
            v[j] = self.times(J, raw[EDGE[CHECK[j]]])
            eq = self.larger(self.smaller(z[j], v[j]), self.smaller(neg(z[j]), neg(v[j])))
            d = self.smaller(d, eq)
        pair_total = self.total(mags[K:])
        self.norm = self.total(mags)
        self.guard = self.pos(self.plus(self.times(A, self.plus(d, neg(pair_total))),
                                        neg(self.norm)))
        self.bits = [self.pos(singles[i])[0] for i in range(STAR)]
        self.arms = [(self.pos(self.plus(f, neg(self.guard))),
                      self.pos(self.plus(neg(f), neg(self.guard)))) for f in raw]
        lifted = [self.plus(l, neg(r)) for l, r in self.arms]

        # Fixed input cover: one comparison per label, with one shared sum.
        self.start_copy = len(self.gates)
        shared = self.plus(lifted[1], lifted[2])
        self.terminals = {}
        for bits in LABELS:
            terms = [shared] if bits[0] and bits[1] else []
            first = 2 if terms else 0
            terms.extend(lifted[i+1] for i in range(first, K) if bits[i])
            terms.extend(lifted[EDGE[i, j]] for i, j in PAIRS if bits[i] and bits[j])
            rhs = self.total(terms)
            self.terminals[bits] = self.larger(lifted[0], rhs)[0]
        self.end_copy = len(self.gates)

        self.bank = []
        for f in v:
            u = self.times(A, f)
            self.bank.append((self.pos(u), [self.pos(self.plus(u, q)) for q in raw]))
        adj = singles[STAR]
        for i in range(STAR):
            u = self.times(A, singles[i])
            delta = self.plus(self.pos(self.plus(u, raw[EDGE[i, STAR]])), neg(self.pos(u)))
            adj = self.plus(adj, delta)
        self.last = self.pos(adj)
        self.bits.append(self.last[0])

    def evaluate(self, price):
        # Index zero is the raw zero wire. All tests use exact integer arithmetic.
        val = [0, *price]
        slope = [ZERO, *UNIT]
        for op, l, r in self.gates:
            a, b = val[l], val[r]
            u, v = slope[l], slope[r]
            if op == "+":
                val.append(a+b)
                slope.append(None if u is None or v is None else
                             tuple(x+y for x, y in zip(u, v, strict=True)))
            elif a == b:
                val.append(a)
                slope.append(u if u == v else None)
            else:
                val.append(a if a > b else b)
                slope.append(u if a > b else v)
        return val, slope

    def test(self, x, eta, eps, flips=0, level=None):
        price = contact(x, eta, eps, flips, level)
        val, slope = self.evaluate(price)
        gap = lambda f: val[f[0]]-val[f[1]]
        d = gap(self.guard)
        assert d >= 0
        if flips:
            assert d == 0
            assert slope[self.terminals[label(x, eta)]] is None
            return "wrong sign", None
        if level is not None:
            assert d == (A-1)*level
            if not level:
                assert slope[self.guard[0]] is None
                return "guard boundary", None
            if level == PAIR:
                assert slope[self.arms[EDGE[0, 1]][0][0]] is None
                return "clip boundary", None
            assert level == ONE
            if x == (0, 0, 0) and eta == 0:
                assert slope[self.terminals[label(x, eta)]] is None
                assert sum(slope[i] is None for i in self.terminals.values()) > 1
                return "multiple contacts", None
            assert 0 < d < gap(self.norm)
        else:
            assert d > gap(self.norm)
            assert all(gap(f) == 0 for pair in self.arms for f in pair)
            for g in self.terminals.values():
                _, l, r = self.gates[g-DIM-1]
                assert val[l] == val[r] and slope[l] == slope[r]

        # These are all actual misses, including the partially clipped ones.
        assert None not in slope
        for gate, bit in zip(self.bits, label(x, eta), strict=True):
            op, l, r = self.gates[gate-DIM-1]
            assert op == "M" and (val[l]-val[r])*(2*bit-1) > 0

        def gradient(f):
            return minus(slope[f[0]], slope[f[1]])

        for bit, (base, row) in zip(markers(x), self.bank, strict=True):
            for q, f in enumerate(row):
                assert gap(f) - gap(base) == bit * price[q]
                assert minus(gradient(f), gradient(base)) == (UNIT[q] if bit else ZERO)
        h = normal(label(x, 0))
        assert minus(h, gradient(self.last)) == normal(label(x, eta))
        assert sum(a*b for a, b in zip(h, price, strict=True)) == gap(self.last)
        if level is not None:
            return "partly clipped miss", None
        return "zero lift miss", tuple(tuple(v[i] for i in AXES) for v in slope)


def check_projection(rows):
    # At z=0 and the three marker unit vectors, (11) determines the whole table.
    origin = rows[0, 0, 0]
    axes = (rows[1, 0, 0], rows[0, 1, 0], rows[0, 0, 1])
    changed = set()
    for gate, const in enumerate(origin):
        diffs = tuple(minus(row[gate], const) for row in axes)
        if any(any(d) for d in diffs):
            changed.add(gate)
        for z, row in rows.items():
            expected = tuple(const[j] + sum(diffs[i][j] * z[i] for i in range(3))
                             for j in range(4))
            assert row[gate] == expected
    return changed


def det3(u, v, w):
    a, b, c = u
    d, e, f = v
    g, h, i = w
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def check_markers():
    triples = 0
    for group in combinations(WORDS, 3):
        triple = tuple(markers(x) for x in group)
        assert any(det3(*((1, z[i], z[j]) for z in triple)) != 0
                   for i, j in combinations(range(3), 2))
        triples += 1
    # Each marker face z_3=constant has rank at most 3 after augmentation.
    # Its four projected normals are independent (subtract the first row).
    for face in (0, 1):
        group = [x for x in WORDS if markers(x)[2] == face]
        assert len(group) == 4
        assert abs(det3(*(minus(x, group[0]) for x in group[1:]))) == 1
    print(f"independent marker triples={triples}, obstructed fours=2")


def replay(checked):
    graph = Fixture(checked)
    rows = {}
    counts = Counter()
    for x, eta in product(WORDS, (0, 1)):
        for eps in (1 << 48, 1):
            name, projected = graph.test(x, eta, eps)
            counts[name] += 1
            assert projected == rows.setdefault(markers(x), projected)
        for flips in range(1, 1 << checked):
            name, _ = graph.test(x, eta, 1, flips=flips)
            counts[name] += 1
        for level in (0, PAIR, ONE):
            name, _ = graph.test(x, eta, 1, level=level)
            counts[name] += 1
    changing = check_projection(rows)
    # Only the physical maxima in (8) for projected coordinates can vary.
    assert changing == {row[q][0] for _, row in graph.bank for q in AXES}
    assert len(changing) == 12
    assert counts == Counter({"zero lift miss": 32, "guard boundary": 16,
                              "clip boundary": 16, "multiple contacts": 1,
                              "partly clipped miss": 15,
                              "wrong sign": 16*((1 << checked)-1)})
    print(f"checked={checked} gates={len(graph.gates)} "
          f"copied gates={graph.end_copy-graph.start_copy} "
          f"varying projections={len(changing)} trials={counts.total()}")
    print(dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check_markers()
    for number in (0, 1, 3):
        replay(number)
