"""Test (11) and (12) against every incident pair on a reduced schedule."""
from collections import Counter
from itertools import product

from fixture import Graph, add, coords, dominates, weight

B = 3
STEPS = 2
L = 10 + 29 * B


class Scores:
    def __init__(self, g):
        self.D, self.c = g.D, g.c
        self.unions = g.unions
        self.targets = {a[-1] for a in g.A}
        self.guard = frozenset((g.A[0][0], g.A[1][0]))

    def value(self, test, i, j, data):
        a, b, x, c = data
        if i > j:
            i, j, a, b = j, i, b, a
        if test == 2:
            return int(frozenset((i, j)) == self.guard) * x
        # Label-dependent thresholds in both endpoint orders.
        w = 1 + (i * 173 + j * 13 + i * j) % 67
        D = self.D
        if test == 0:
            direct = w * (x and c >= self.c and a >= D - i % 3 and b >= D - j % 5)
            incident = (1 + j % 4) * (x and c >= D - 1)
            sat = 11 * (min(a, b) >= D + 2)
            return direct + incident + sat
        # A single very heavy column on each side. The second term
        # sometimes makes a nominal gap negative under (12).
        heavy = 10**8 if i in self.targets or j in self.targets else 1
        value = heavy * (x and c >= D - 1) + (1 + i % 7) * (x and c >= self.c)
        if self.unions:
            value += (w % 3) * (a + b - 2 * x - c) + (j % 4) * (a - x)
        return value

    def direct(self, test, pair):
        D, c = self.D, self.c
        return (self.value(test, *pair, (D, D, 1, c))
                - self.value(test, *pair, (D, D, 0, c)))

    def incident(self, test, i, j):
        D = self.D
        return (self.value(test, i, j, (D, D, 1, D - 1))
                - self.value(test, i, j, (D, D, 1, D - 2)))


def options(g, S, side, counts):
    kept = {}
    A, U = g.main[side], g.comp[side]
    for i in A:
        cols = [z for z in A if z != i]
        chosen = []
        for test in range(B):
            def row(p):
                return sum(max(0, S.incident(test, p, z)) for z in cols)
            loss = row(i)
            eligible = [p for p in U if 2 * row(p) >= loss]
            if len(eligible) < 2 * B:
                counts["excluded rows"] += 1
                break
            chosen += [p for p in eligible if p not in chosen][:2]
        else:
            assert len(chosen) == len(set(chosen)) == 2 * B
            kept[i] = chosen
    return kept


def selection(g, S, counts):
    A, C = [options(g, S, side, counts) for side in range(2)]
    for e in product(A, C):
        chosen = []
        for test in range(B):
            z = max((z for z in g.match if z not in chosen), key=lambda z: S.direct(test, z))
            if max(0, S.direct(test, z)) < max(0, S.direct(test, e)):
                counts["excluded deletions"] += 1
                break
            chosen.append(z)
        else:
            return e, (A[e[0]], C[e[1]]), chosen
    raise AssertionError((g.v, g.unions, g.r, "no direct and incident choice"))


def check(g, S, old, e, donors, pivots, counts):
    D, c = g.D, g.c
    rows = g.rows
    assert coords(old, *e) == (D, D, 1, c)
    assert coords(rows, *e) == (D + 4, D + 4, 0, c + 4)
    for z in pivots:
        assert coords(old, *z) == (D, D, 0, c)
        assert coords(rows, *z) == (D + 5, D + 5, 1, c + 4)
    for i in range(g.v):
        gone = old[i] & ~rows[i]
        assert gone == (1 << e[1 - e.index(i)] if i in e else 0)
        assert rows[i].bit_count() >= old[i].bit_count()
    # Every pair outside the two incident stars gains by containment.
    tracked = {tuple(sorted(p)) for p in [e, *pivots]}
    for side, a in enumerate(e):
        for j in range(g.v):
            if j in e:
                continue
            before, after = coords(old, a, j), coords(rows, a, j)
            counts["incident checks"] += 1
            tracked.add(tuple(sorted((a, j))))
            if j in g.main[side]:
                assert before == (D, D, 1, D - 1)
                assert after == (D + 4, D, 1, D - 2)
                counts["twin losses"] += 1
                for p in donors[side]:
                    assert coords(old, p, j) == (D, D, 1, D - 2)
                    assert coords(rows, p, j) == (D + 5, D, 1, D - 1)
                    tracked.add(tuple(sorted((p, j))))
            else:
                assert dominates(after, before, g.unions)
                if not dominates(after, before, True):
                    counts["union exceptions"] += 1
        z = g.X[1 - side][-1]
        assert dominates(coords(rows, a, z), coords(old, a, z), True) == g.unions
    assert coords(rows, *S.guard)[2] == 1
    for test, pivot in enumerate(pivots):
        def change(i, j):
            return (S.value(test, i, j, coords(rows, i, j))
                    - S.value(test, i, j, coords(old, i, j)))
        loss = S.direct(test, e)
        counts["negative direct"] += loss < 0
        assert change(*pivot) >= max(0, loss) >= -change(*e)
        for side, a in enumerate(e):
            cols = g.main[side]
            p, q = donors[side][2*test:2*test+2]
            gaps = [S.incident(test, a, j) for j in cols]
            counts["negative incident"] += sum(x < 0 for x in gaps)
            total = sum(max(0, x) for x in gaps)
            assert sum(change(a, j) for j in cols) >= -total
            for i in (p, q):
                assert 2 * sum(change(i, j) for j in cols) >= total
            if total >= 10**8:
                counts["heavy payments"] += 1
        assert sum(change(i, j) for i, j in tracked) >= 0


def play(v, unions, skipping):
    g = Graph(v, unions)
    counts = Counter()
    for r in range(g.d):
        g.begin(r)
        S = Scores(g)
        for j in range(STEPS):
            g.levels()
            old = g.rows.copy()
            assert weight(old) == g.W + j * L
            flag = (r * STEPS + j) % 5 if skipping else 4
            if flag >= 2:
                e, donors, pivots = selection(g, S, counts)
            else:
                e = tuple(A[-1] for A in g.main)
                donors = [U[-2*B:] for U in g.comp]
                pivots = g.match[-B:]
            for i in range(2):
                g.core_step(i, e[i], 0)
                for p in donors[i]:
                    g.core_step(i, p, 1)
            for pair in pivots:
                g.outside_step(pair)
            if flag >= 2:
                counts["hits"] += 1
                a, b = e
                g.rows[a] ^= 1 << b
                g.rows[b] ^= 1 << a
                assert weight(g.rows) == g.W + (j + 1) * L - 1
                check(g, S, old, e, donors, pivots, counts)
                add(g.rows, *e)
            else:
                counts["overshoots" if flag else "omissions"] += 1
            assert all(not (left & ~right) for left, right in zip(old, g.rows))
            assert weight(g.rows) == g.W + (j + 1) * L
        g.finish()
    return counts


if __name__ == "__main__":
    assert __debug__
    for variant in (False, True):
        counts = sum((play(v, variant, skip) for v in (960, 1025) for skip in (False, True)),
                     Counter())
        print("union repair", variant, dict(counts))
