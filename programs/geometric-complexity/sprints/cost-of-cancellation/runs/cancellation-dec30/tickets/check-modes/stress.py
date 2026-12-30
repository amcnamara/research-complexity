"""Exact diagnostic for the two offset schedules. Run with python3 -B stress.py."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import reduce
from itertools import product


# Coordinates 0..d-1, constant -1 and one new coordinate per physical hinge.
# Flatten affine operations BEFORE evaluating any input.
def add_scaled(dst, src, scale):
    if scale:
        for j, x in src.items():
            y = dst.get(j, 0) + scale*x
            if y:
                dst[j] = y
            else:
                dst.pop(j, None)
    return dst


class Row(dict):
    def __add__(self, other):
        return add_scaled(Row(self), other, 1)

    def __sub__(self, other):
        return add_scaled(Row(self), other, -1)

    def __mul__(self, c):
        return add_scaled(Row(), self, c)

    def dot(self, values):
        return sum(c*values[j] for j, c in self.items())


def basis(j):
    return Row({j: 1})


def total(rows):
    return sum(rows, Row())


class Tape:
    def hinge(self, x, kind="aux"):
        j = self.d + len(self.gaps)
        self.gaps[j] = x
        self.kinds[j] = kind
        return basis(j)

    def top(self, rows, kind="aux"):
        return reduce(lambda a, b: b + self.hinge(a-b, kind), rows)

    def low(self, a, b):
        return a - self.hinge(a-b)

    def build(self, a, x, table, kind):
        # x lists fields in order e, side, positive position.
        def field(e, side, i):
            return x[(2*e+side)*self.p+i-1] if i else Row()

        return a + total(self.top(
            (field(e, 0, i) + field(e, 1, j) + table.get((e, i, j), Row())
             for i, j in product(range(self.p+1), repeat=2)), kind)
            for e in range(self.E))

    def supplied(self, offsets):
        # One fixed exact graph with a bias, shared cancellation, a persistent
        # tie and a dead gate. Nothing here uses the reference or probe list.
        c = basis(self.private)
        one = basis(-1)
        b = self.hinge(c - offsets[0] + one*Q(1, 7), "copy")
        twin = self.hinge(b + one, "copy") - one
        self.hinge(b*2-offsets[1], "copy")
        tie = self.hinge(b-twin, "copy")
        scores = list(offsets[-2:])
        for g, group in enumerate(self.groups):
            scores.extend(self.build(offsets[i], self.x[i], self.tables[g], "copy")
                          for i in group)
        return self.top(scores, "copy") + b - twin + tie

    def save(self, y):
        slot = len(self.saved)
        H, H0, K = self.H, self.H0, 3*self.E+2
        tents = [self.hinge(H*Q(1, 2) - self.top([u, u*(-1)]))
                 for u in (y - H*(i+1) for i in range(self.M))]
        flags = [self.low(H, t*4) for t in tents]
        charges = [self.hinge(t - H*Q(3, 8)) for t in tents]
        cap = self.hinge(self.top(tents) - H*Q(1, 4))*(24*K) - H*K

        def read(x, b, U, kind):
            c = (b*2-U)*4
            return self.hinge(x+c, kind) - self.hinge(c, kind)

        rows = []
        for i, flag in enumerate(flags):
            bit = self.low(flag, H0)
            rows.append([read(x, bit, H0, (slot, i)) for x in [self.a[i]] + self.x[i]])
        score = rows[-2][0] + rows[-1][0]
        for g, group in enumerate(self.groups):
            offset, *fields = [total(col) for col in zip(*(rows[i] for i in group))]
            value = self.build(offset, fields, self.tables[g], "table")
            score += read(value, total(flags[i] for i in group)*K, H*K, "group")
        self.saved.append(score - self.hinge(score-cap, "cap"))
        self.readings.append((y, score, cap))
        return charges

    def __init__(self, ell, E, z, k, eta, two):
        self.k, self.eta, self.two, self.E, self.p = k, eta, two, E, z//ell
        m = 2*E*z
        self.groups = [range(m*s*(s-1)//2, m*s*(s+1)//2) for s in range(1, ell)]
        M = self.M = self.groups[-1].stop + 2
        self.width = 2*E*self.p
        self.private = M + (M-2)*self.width
        self.d = self.private + (ell-1)*E*self.p**2
        self.gaps, self.kinds, self.saved, self.readings = {}, {}, [], []
        self.a = list(map(basis, range(M)))
        self.x = [[basis(M+self.width*i+j) for j in range(self.width)]
                  for i in range(M-2)] + [[], []]
        cells = list(product(range(E), range(1, self.p+1), range(1, self.p+1)))
        ids = iter(range(self.private, self.d))
        self.tables = [{key: basis(next(ids)) for key in cells} for _ in self.groups]
        self.H0 = self.top([basis(i)*s for i in range(self.private) for s in (1, -1)])
        self.H = self.top([self.H0] + [basis(i)*s for i in range(self.private, self.d)
                                      for s in (1, -1)])
        paid = [Row() for _ in self.a]
        for h in ([2] if two else range(k, 0, -1)):
            eps = eta/(2*M if two else 16*M*h)
            points = [-1, 0, 1] if two else range(h+1)
            samples = [self.supplied([a - paid[i] + self.H*(j*(i+1)*eps)
                                      for i, a in enumerate(self.a)]) for j in points]
            for left, right in zip(samples, samples[1:]):
                charges = self.save((right-left)*(1/eps))
                paid = [old+inc for old, inc in zip(paid, charges)]
        self.paid = paid
        self.last = self.supplied([a-r for a, r in zip(self.a, paid)])
        self.out = self.top(self.saved+[self.last], "final")
        self.q = 2 if two else k*(k+1)//2
        counts = Counter(self.kinds.values())
        self.trees = (ell-1)*E*((self.p+1)**2-1)
        G = 4 + M-1 + (M-2)*E*((self.p+1)**2-1)
        assert counts["copy"] == (4 if two else self.q+k+1)*G
        assert counts["table"] == self.q*self.trees and len(self.saved) == self.q
        self.columns = self.q*(self.trees + 2*(1+self.width) + 2*(ell-1) + 2)


def oracle(t, w):
    # Evaluate the original tables directly with private scalar operations.
    f = w[:t.M]
    for group, table in zip(t.groups, t.tables):
        for a in group:
            start = t.M+t.width*a
            for e in range(t.E):
                i = start+2*e*t.p
                x = [0]+w[i:i+t.p]
                y = [0]+w[i+t.p:i+2*t.p]
                f[a] += max(u+v+table.get((e, r, s), Row()).dot(w)
                            for r, u in enumerate(x) for s, v in enumerate(y))
    return f


def replay(t, w, direction, totals):
    # Lexicographic infinitesimals in ALL independent coordinates give one
    # coherent full-dimensional chamber even at w=0. Zero affine gaps use 0.
    val = dict(enumerate(w))
    val[-1] = 1
    grad = {i: basis(i) for i in range(t.d)}
    grad[-1] = Row()
    bits, slopes, exposed = {}, {}, defaultdict(set)
    for j, g in t.gaps.items():
        x = g.dot(val)
        u = Row()
        for i, c in g.items():
            add_scaled(u, grad[i], c)
        active = x > 0 or (x == 0 and bool(u) and direction*u[min(u)] > 0)
        bits[j] = int(active)
        val[j] = max(x, 0)
        grad[j] = u if active else Row()
        mixed = {i: c for i, c in u.items() if i >= t.private}
        if mixed:
            slopes[j] = mixed
            if isinstance(t.kinds[j], tuple):
                slot, label = t.kinds[j]
                exposed[slot].add(label)
    assert all(len(labels) == 1 for labels in exposed.values())
    totals["exposed"] += bool(exposed)
    adj = Row(t.out)
    for j in reversed(t.gaps):
        add_scaled(adj, t.gaps[j], adj.get(j, 0)*bits[j])
    outgrad = {i: adj[i] for i in range(t.private, t.d) if i in adj}
    f = oracle(t, w)
    F = max(f)
    H = max(map(abs, w))
    assert H == t.H.dot(val)
    assert t.out.dot(val) == F
    paid = [r.dot(val) for r in t.paid]
    saved = [s.dot(val) for s in t.saved]
    assert min(paid) >= 0 and max(saved) <= F
    assert all(not r or x in saved for r, x in zip(paid, f))
    last = t.last.dot(val)
    assert last == max(x-r for x, r in zip(f, paid))
    covered = max(map(abs, w[:t.private])) > 0 and sum(x > F-t.eta*H for x in f) <= t.k
    totals["all"] += 1
    totals["fallback"] += last == F and any(adj.get(j) for j in bits if t.kinds[j] == "copy")
    totals["outside_exposed"] += not covered and bool(exposed)
    if covered:
        totals["probes"] += 1
        assert last < F and all(x < F or r > 0 for x, r in zip(f, paid))
        assert not any(adj.get(j) for j in bits if t.kinds[j] in ("copy", "aux"))
        for y, score, cap in t.readings:
            totals["contact"] += cap.dot(val) == score.dot(val) == F
            name = y.dot(val)/Q(H)
            if int(name) == name and 1 <= name <= t.M:
                totals["false"] += f[int(name)-1] <= F-t.eta*H
    return covered, bits, slopes, adj, outgrad


def ranks(t, runs):
    probes = [r for r in runs if r[0]]
    ranks = []
    for _, ref, slopes, _, _ in runs:
        pivots, support = {}, set()
        base = None
        for _, bits, _, adj, gradient in probes:
            v = Row({j: (bits[j]-ref[j])*adj[j] for j in slopes
                     if bits[j] != ref[j] and j in adj})
            if base is None:
                base = v, gradient
            row = v-base[0]
            support.update(row)
            expected = Row()
            for j, c in row.items():
                add_scaled(expected, slopes[j], c)
            assert expected == Row(gradient)-base[1]
            # All pair differences span the differences from one probe.
            while row:
                j = min(row)
                if j not in pivots:
                    pivots[j] = row*(1/Q(row[j]))
                    break
                add_scaled(row, pivots[j], -row[j])
        assert len(support) <= t.columns
        ranks.append(len(pivots))
    return min(ranks), max(ranks)


def cases(t):
    # With a negative unused cell fixing H=1, two slopes yield a false
    # integral label, both tent edges, a fractional flag, or cap = score.
    def background():
        x = [Q(-7, 8)]*t.M + [0]*(t.d-t.M)
        x[-1] = -1
        return x

    yield [0]*t.d
    yield [0]*(t.d-1)+[1]
    eps = t.eta/(2*t.M if t.two else 16*t.M*t.k)
    best = Q(1, 4)
    for r in [0, Q(1, 8), Q(1, 4), Q(3, 8), Q(1, 2)]:
        x = background()
        x[0], x[2] = best, best-(1+r)*eps
        yield x
        # Keep both sampled winners, violate the probe promise at the reference.
        y = x[:]
        y[3:3+t.k] = [best-t.eta/2]*t.k
        yield y
    r = Q(1, 4) - (1+best/(3*t.E+2))/24
    x = background()
    x[0], x[2] = best, best-(2-r)*eps
    yield x
    for delta in (0, -eps, eps):
        x = background()
        x[:t.M] = [best-t.eta+delta]*t.M
        x[:t.k] = [best]*t.k
        yield x
    for j in (-1, -2, 0, t.groups[-1].start):
        x = background()
        x[j % t.M] = best
        yield x
    x = background()
    x[:t.k+1] = [best]*(t.k+1)
    yield x[:]
    x[int(t.two)] += eps/16
    yield x
    # Same table, different preferred cells in every block. Negative large
    # entries stress a small private scale in the tiny-eta run.
    for j in range(t.p):
        x = background()
        if t.eta < Q(1, 2**16):
            x[-1] = -(2**32)
        for label in range(t.k):
            x[label] = 0
            for e in range(t.E):
                for side in (0, 1):
                    pos = (label+j+e) % t.p if not side else (label+e) % t.p
                    x[t.M+t.width*label+(2*e+side)*t.p+pos] = Q(1, 4)
        yield x
    # Each possible private mode wins separately, with the same H.
    for i in range(t.M-2):
        x = background()
        x[i] = best
        x[t.M+i*t.width+i % t.width] = Q(1, 2)
        yield x


def check(config):
    t = Tape(*config)
    totals = Counter()
    runs = [replay(t, w, sign, totals) for w in cases(t) for sign in (1, -1)]
    assert totals["probes"] and totals["fallback"] and totals["outside_exposed"]
    if t.k > 1:
        assert totals["false"] and totals["contact"]
    print(config, "hinges", len(t.gaps), "ranks", ranks(t, runs), dict(totals), flush=True)


if __name__ == "__main__":
    for args in [(2, 2, 4, 2, Q(1, 4), True), (3, 1, 6, 2, Q(1, 2**48), True),
                 (2, 2, 4, 1, Q(127, 128), False), (2, 2, 4, 2, Q(1, 4), False),
                 (3, 1, 6, 3, Q(1, 2**48), False)]:
        check(args)
