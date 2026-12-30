"""Exact replay of the mixed-table example, using the parent's physical split."""
from itertools import product
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "payment-cuts"))
from split import Graph, add, sub, lin, rank
from panels import thresholds, values


def prefix_entry(grid, i, j):
    return sum(sum(row[:j]) for row in grid[:i])


def prices_from_entries(entries):
    return [[entries[i+1][j+1]+entries[i][j]-entries[i+1][j]-entries[i][j+1]
             for j in range(len(entries[0])-1)] for i in range(len(entries)-1)]


class Pair:
    """One payload pair in many modes. Shared raw prices appear only once."""
    def __init__(self, sizes, count, order):
        self.sizes, self.count = sizes, count
        self.t, self.u = [p for p, q in sizes]
        self.cells = list(product(range(self.t+1), range(self.u+1)))
        self.anchors, self.items, self.offsets = {}, {}, {}
        k = self.t*self.u + 2
        for a in range(count):
            self.offsets[a] = k
            k += 1
            for c, (p, q) in enumerate(sizes):
                self.anchors[a, c] = slice(k, k+p)
                self.items[a, c] = slice(k+p, k+p+q)
                k += p+q
        self.g = g = Graph(k+2)
        self.leaves, self.reductions = {}, {}
        body = {}

        def prepare(a):
            terms = []
            for c, (p, q) in enumerate(sizes):
                x = g.x[self.items[a, c]]
                mu = g.x[self.t*self.u+c]
                r = g.x[self.anchors[a, c]]
                amt = thresholds(g, x, mu, p)
                terms.append([add(y, *r[:t]) for t, y in enumerate(amt)])
            w = [g.x[i*self.u:(i+1)*self.u] for i in range(self.t)]
            score = {(i, j): add(terms[0][i], terms[1][j],
                                 *(v for row in w[:i] for v in row[:j]))
                     for i, j in self.cells}
            if order == "flat":
                body[a] = list(score.values())
                return
            blocks = [score[0, 0]]
            used = {(0, 0)}
            for i in range(1, self.t+1):
                for j in range(1, self.u, 2):
                    self.leaves[a, i, j] = len(g.rows)
                    blocks.append(g.larger(score[i, j], score[i, j+1]))
                    used.update([(i, j), (i, j+1)])
            body[a] = blocks + [score[c] for c in self.cells if c not in used]

        def reduce(a):
            m = body[a][0]
            for x in body[a][1:]:
                m = g.larger(m, x)
            self.reductions[a] = len(g.rows)-1
            body[a] = add(m, g.x[self.offsets[a]])

        for a in range(count):
            prepare(a)
            if order == "serial":
                reduce(a)
        self.cut = len(g.rows)
        if order != "serial":
            for a in range(count):
                reduce(a)
        f = body[0]
        for a in range(1, count):
            f = g.larger(f, body[a])
        e = g.larger(g.x[-2], g.x[-1])
        g.finish(add(f, g.hinge(sub(e, f))))

    def actual(self, w):
        # Evaluate the original scores on all length/item choices directly.
        grid = [w[i*self.u:(i+1)*self.u] for i in range(self.t)]
        answers = []
        for a in range(self.count):
            prizes = []
            for c, (p, q) in enumerate(self.sizes):
                x = w[self.items[a, c]]
                mu = w[self.t*self.u+c]
                prizes.append([sum(w[self.anchors[a, c]][:t]) +
                    max(sum(y*(v+t*mu) for v, y in zip(x, bits))
                        for bits in product((0, 1), repeat=q)) for t in range(p+1)])
            answers.append(w[self.offsets[a]]+max(
                prizes[0][i]+prizes[1][j]+prefix_entry(grid, i, j) for i, j in self.cells))
        assert self.g.forward(w)["answer"] == max(*answers, *w[-2:])
        return answers

    def chart(self, shifts, grid=None, mode=None):
        # Strict distinct item prices inside the gaps, and offsets retuned.
        w = [0]*self.g.d
        if grid is not None:
            raw = prices_from_entries(grid)
            w[:self.t*self.u] = sum(raw, [])
            assert all(prefix_entry(raw, i, j) == grid[i][j] for i, j in self.cells)
        for a in range(self.count):
            for c, (p, q) in enumerate(self.sizes):
                mu = w[self.t*self.u+c] = 2000000
                x = [mu//2*(1-2*(1+(a+j+c) % p))+j+1 for j in range(q)]
                w[self.items[a, c]] = x
                cost = values(x, mu, p)
                shift = shifts[a][c]
                w[self.anchors[a, c]] = [cost[i]-cost[i+1]+shift[i+1]-shift[i]
                                         for i in range(p)]
                w[self.offsets[a]] += shift[0]
            if mode is not None:
                w[self.offsets[a]] += (20000 if mode == a else 500*a)
        win = self.actual(w)
        if mode is not None:
            assert win.index(max(win)) == mode
        w[-1] = w[-2] = max(win) + int(mode is not None)
        row = self.g.forward(w)
        assert row["answer"] == w[-1]
        return row

    def zeros(self):
        return [[[0]*(p+1) for p, q in self.sizes] for a in range(self.count)]

    def columns(self):
        base = self.chart(self.zeros())
        for a in range(self.count):
            for i, j in self.cells:
                shifts = self.zeros()
                for b in range(self.count):
                    for c, (p, q) in enumerate(self.sizes):
                        target = (i, j)[c] if b == a else 0
                        step = 20 if c == 0 else 1
                        shifts[b][c] = [0 if t == target else -(t+1)*step for t in range(p+1)]
                w = self.chart(shifts, mode=a)
                assert w["s"].count(0) == 1
                col = self.g.column(w)
                assert col == self.g.column(w, Fraction(1, 3))
                assert self.g.payments(base, col)[-1] == 0
                yield (a, i, j), col

    def crossings(self):
        for a, i, j in self.leaves:
            shifts = self.zeros()
            for b in range(self.count):
                shifts[b][0] = [0]+[-1000]*self.t
                shifts[b][1] = [0]+[(b+1)*7*x-1000 for x in range(1, self.u+1)]
            series = []
            for u in (-1, 0, 1):
                entries = [[0]*(self.u+1) for _ in range(self.t+1)]
                entries[i][j] = (a+1)*7 + u
                row = self.chart(shifts, entries)
                assert row["s"][self.leaves[a, i, j]] == u and row["answer"] == 0
                series.append(row)
            yield (a, i, j), series


def alternate(g, series, col):
    p = [g.payments(w, col) for w in series]
    return [x-2*y+z for x, y, z in zip(*p)]


def test(sizes, count):
    grouped, serial, flat = [Pair(sizes, count, order)
                             for order in ("group", "serial", "flat")]
    assert grouped.g.n == serial.g.n == flat.g.n
    for seed in range(62):
        raw = [((i+seed+7)**2+seed*(i+3)) % 19-9 for i in range(flat.g.d)]
        assert grouped.actual(raw) == serial.actual(raw) == flat.actual(raw)
    g = grouped.g
    cols = dict(grouped.columns())
    serial_cols = dict(serial.columns())
    flat_cols = dict(flat.columns())
    for key, col in cols.items():
        assert col[0] == serial_cols[key][0]
    vectors = []
    for key, series in grouped.crossings():
        line = []
        for probe in grouped.leaves:
            a = probe[0]
            high, low = cols[probe], cols[a, 0, 0]
            row1 = alternate(g, series, high)
            row0 = alternate(g, series, low)
            assert row1[-1] == row0[-1]
            val = row1[grouped.cut]-row0[grouped.cut]
            assert val == high[1][grouped.leaves[key]]-low[1][grouped.leaves[key]]
            assert val == (high[1][grouped.reductions[a]] if key == probe else 0)
            assert val >= int(key == probe)
            line.append(val)
        vectors.append(line)
    assert rank(vectors) == len(grouped.leaves)
    rows = [w for key, series in grouped.crossings() for w in series]
    stats = []
    for model, d in [(grouped, cols), (serial, serial_cols), (flat, flat_cols)]:
        fresh = [model.g.forward(w["w"]) for w in rows]
        ranks, b = model.g.cut_ranks(fresh, list(d.values()))
        stats.append((max(ranks), ranks[-1]))
    print("sizes", sizes, "modes", count, "gates", g.n, "columns used", len(cols),
          "diagonal rank", len(vectors), "peak,final grouped/serial/flat", stats)


if __name__ == "__main__":
    test([(2, 1), (2, 1)], 2)
    test([(2, 2), (3, 1)], 3)
    test([(3, 1), (4, 1)], 2)
