"""Exact checks on full selected crosses, with ordinary registers and binary points."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, permutations

from cycles import energy, ordered, witness


def pair(i, j):
    return (i, j) if i < j else (j, i)


def add(*terms):
    v = {}
    for factor, w in terms:
        for coord, value in w.items():
            v[coord] = v.get(coord, 0) + factor * value
    return {coord: value for coord, value in v.items() if value}


def word(active):
    return {t: 1 for k in (1, 2) for t in combinations(sorted(active), k)}


def cost(w, z):
    return sum(w.get(key, 0) * value for key, value in z.items())


@dataclass
class Layout:
    n: int

    def __post_init__(self):
        self.d = 2 * (self.n // 6)
        self.m = self.n // 3
        self.r = self.d.bit_length()
        self.t = self.n // (3 * self.r)
        self.payload = range(self.d, self.d + self.m)
        self.u = self.d + self.m

    def prices(self, mask, h):
        a = {i: 1 for i in mask}
        a.update({self.u + self.r * h + j: -(1 << j) for j in range(self.r)})
        w = {(i,): b * (b + 1) // 2 for i, b in a.items()}
        w.update({pair(i, j): a[i] * a[j] for i, j in combinations(a, 2)})
        for y in self.payload:
            yield w | {pair(i, y): -b for i, b in a.items()}
        yield {key: 2 * b - (a[key[0]] if len(key) == 1 else 0)
               for key, b in w.items()}

    def path(self, first):
        for h in range(self.t):
            yield from self.prices(first if h == 0 else (), h)

    def probe(self, data):
        return word([*data, self.u, self.payload[0]])


def verify_payer(layout, starts, ends, data, vectors):
    c = layout.probe([])
    probes = [layout.probe(d) for d in data]
    moved = [add((1, z), (1, f), (-1, c)) for z, f in zip(vectors, probes)]
    for i, (a, b, d) in enumerate(zip(starts, ends, data)):
        assert len(set(a) & set(d)) == 1 and not (set(b) & set(d))
        assert add((1, c), (1, moved[i])) == add((1, vectors[i]), (1, probes[i]))
        for mask in (a, b):
            for j, w in enumerate(layout.path(mask)):
                assert cost(w, c) >= 0
                assert all(cost(w, v) >= 0 for v in vectors + moved)
                if mask == b:
                    assert cost(w, vectors[i]) == 0
                if j == 0:
                    assert cost(w, c) == 1 and cost(w, probes[i]) == int(mask == b)
                    if mask == b:
                        assert cost(w, moved[i]) == 0


def arbitrary_crosses():
    layout = Layout(24)
    starts = list(combinations(range(4), 2))
    ends = list(combinations(range(4, 8), 2))
    k = len(starts)
    # A nonconstant old negative polytope, the hull of these points.
    old = [{(4 + j % 4,): 1, (j % 4,): j + 1} for j in range(k)]
    at_start = [next(layout.path(a)) for a in starts]
    at_end = [next(layout.path(b)) for b in ends]
    # All readings after the first stage vanish on old. During stage one
    # the values on old are independent of payload and closure.
    for mask, first in zip(starts + ends, at_start + at_end):
        for j, w in enumerate(layout.path(mask)):
            for z in old:
                assert cost(w, z) == (cost(first, z) if j <= layout.m else 0)
    q = [min(old, key=lambda v: cost(w, v)) for w in at_end]
    delta = [[cost(w, v) - min(cost(w, z) for z in old) for v in q] for w in at_start]
    assert len({v for row in delta for v in row}) > 1
    target = ordered(k, F(1, k))
    scale = 100
    z = [{a: scale * target[i][j] - delta[i][j] for i, a in enumerate(starts)}
         for j in range(k)]
    assert min(v for col in z for v in col.values()) >= 1
    verify_payer(layout, starts, ends, [[a[0]] for a in starts], z)
    for i, w in enumerate(at_start):
        for j, v in enumerate(z):
            assert delta[i][j] + cost(w, v) == scale * target[i][j]
    print("pair masks:", k**2, "prescribed crosses with varying old losses")


def ordered_segments(layout, slope):
    k = 4
    starts = [(i,) for i in range(k)]
    ends = [(i + k,) for i in range(k)]
    # Constant-size preliminary addition, on a point base.
    z = {(i,): 1 for i in range(k)}
    verify_payer(layout, starts, ends, [range(k)] * k, [z] * k)
    segments = list(permutations(range(layout.n), 2))
    free = {(i, y) for i in range(k) for y in layout.payload[1:]}
    scale = 10**7

    def score(w, g):
        i, j = g
        return w.get((i,), 0) + slope * w.get(pair(i, j), 0)

    rows = [next(layout.path(a)) for a in starts]
    signs = [{g: score(w, g) for g in segments if score(w, g)} for w in rows]
    for i, row in enumerate(signs):
        assert all(row.get(g, 0) == int(g[0] == i) for g in free)
    tables = [ordered(k, F(4, 5)), ordered(k, F(1))]
    for j, mask in enumerate(ends):
        # Lexicographic optimum on every ordered segment, including G.
        forced = {}
        for w in layout.path(mask):
            for coord, value in w.items():
                if not value:
                    continue
                if len(coord) == 1:
                    targets = ((coord[0], b) for b in range(layout.n) if b != coord[0])
                else:
                    targets = (coord, coord[::-1])
                for g in targets:
                    s = score(w, g)
                    if s:
                        forced.setdefault(g, int(s < 0))
        assert free.isdisjoint(forced)
        choice = dict(forced)
        for row in signs:
            for g, s in row.items():
                if g not in forced:
                    assert choice.setdefault(g, int(s < 0)) == int(s < 0)
        def loss(i, column):
            # The same two nonnegative terms per segment on every cross.
            return cost(rows[i], z) + scale * sum(
                max(s, 0) * column[g] + max(-s, 0) * (1 - column[g])
                for g, s in signs[i].items()
            )

        base = [loss(i, choice) for i in range(k)]
        assert base == [1 + scale * (3 if slope == 1 else 14)] * k
        for a in tables:
            column = dict(choice)
            for i in range(k):
                u = (20 * scale * a[i][j] - base[i]) / (scale * (layout.m - 1))
                assert 0 <= u <= 1
                for y in layout.payload[1:]:
                    column[(i, y)] = u
            assert all(column[g] == val for g, val in forced.items())
            for i in range(k):
                assert loss(i, column) == 20 * scale * a[i][j]
    for table in tables:
        assert energy(table) == 1
        assert (witness(table, [F(1)] * k) is not None) == (table[0][1] == 1)
    print("slope", slope, len(segments), "segments, flat and ordered on common columns")


if __name__ == "__main__":
    arbitrary_crosses()
    for lam in (1, 2):
        ordered_segments(Layout(90), lam)
