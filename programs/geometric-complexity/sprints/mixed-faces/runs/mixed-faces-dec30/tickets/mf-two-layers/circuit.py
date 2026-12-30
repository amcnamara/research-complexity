"""Exact depth and gate audit at n=4, b=2, including the convex wrapper."""
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "mf-convex"))
import majorant


class Wire:
    # 1 is a flag, 2 is a table entry, 3 means both. Heights scale the inputs.
    def __init__(self, x, kind=0, depth=0):
        self.x, self.kind, self.d = x, kind, depth

    def __add__(self, v):
        if isinstance(v, int):
            assert v == 0
            return self
        return Wire(self.x+v.x, self.kind | v.kind, max(self.d, v.d))

    __radd__ = __add__

    def __rmul__(self, c):
        return Wire(c*self.x, self.kind, self.d)

    def __sub__(self, v):
        return self+(-1)*v

    def pos(self):
        mixed = self.kind == 3
        level = self.d+int(mixed)
        assert level <= 2
        paid[level] += 1
        ties[level] += self.x == 0
        return Wire(max(0, self.x), self.kind, level)


def mx(seq):
    it = iter(seq)
    a = next(it)
    for b in it:
        a = a+(b-a).pos()
    return a


def mn(seq):
    return (-1)*mx((-1)*v for v in seq)


def sat(w):
    return w.pos()-(w-height).pos()


def clip(z, h):
    return (z+h).pos()-(z-h).pos()-h


def read(terms, v):
    z = sum(terms)
    out = 0
    for w in (2, 1):
        f = sat(z-(w-1)*height)
        z = z-w*f
        a = 3*(2*f-height)
        out += w*((v+a).pos()-a.pos())
    return out


def seven(q, z):
    (a, b), (d, e) = q
    (f, g), (h, i) = z
    u, v, w = read([a, e], f+i), read([d, e], f), read([a], g-i)
    x, y = read([e], h-f), read([a, b], i)
    p = read([d], f+g)-read([a], f+g)
    r = read([b], h+i)-read([e], h+i)
    return ((u+x-y+r, w+y), (v+x, u-v+w+p))


def routed(rows, table, h, corrupt=0):
    global height, paid
    assert not corrupt and len(rows) == len(table) == 4
    height, paid = Wire(h), Counter()
    zero = Wire(0)
    z = [[Wire(v, 2) for v in row] for row in table]
    # The clamp onto [0,h] is included in these gate counts.
    flags = [[sat(Wire(t, 1)) for t in row] for row in rows]
    outputs = []
    for start in (0, 2):
        u = []
        for row in flags[start:start+2]:
            a = [2*f-height for f in row]
            tau = mn(2*v.pos()-v for v in a)
            u.append([mn((sat(4*tau-i*height), sat(4*v))) for i, v in enumerate(a)])
        q = [[sat(3*v-height) for v in row] for row in u]
        x = [mx(mn((row[i], height-row[i])) for row in u) for i in range(4)]
        top = [mx(x[j:j+2]) for j in (0, 2)]
        ceilings = [height-sat(8*v-height) for v in top]
        stops = [height-sat(8*v-height) for v in x]
        out = [[zero]*4 for _ in range(2)]
        for a in (0, 2):
            clipped = [[clip(v, ceilings[a//2]) for v in row] for row in z[a:a+2]]
            for t in (0, 2):
                y = seven([r[a:a+2] for r in q], [r[t:t+2] for r in clipped])
                for i, k in product(range(2), repeat=2):
                    out[i][t+k] += y[i][k]

        # At width one the regular and terminal products both use direct reads.
        # The center 0 has a private neighbor unless every other vertex is present.
        for low, high, scores in (([v for v in ceilings for _ in range(2)], stops, [v for v in top for _ in range(2)]),
                                  (stops, [height]*4, x)):
            prev = low[:]
            base = [[clip(v, low[j]) for v in row] for j, row in enumerate(z)]
            for _ in range(3):
                updated = scores[:]
                for subset in ((0, 1), (0, 2), (0, 3), (1,), (2,), (3,)):
                    strip, left = [zero]*4, [zero]*2
                    for a in subset:
                        peer = mx([zero]+[scores[i] for i in subset if i != a])
                        updated[a] = mn((updated[a], peer))
                        lead = 48*(scores[a]-peer)
                        d = sat(lead)
                        prev[a] = mn((high[a], prev[a]+sat(lead-height)))
                        for i in range(2):
                            left[i] += mn((q[i][a], d))
                        for t in range(4):
                            v = clip(z[a][t], prev[a])
                            strip[t] += v-base[a][t]
                            base[a][t] = v
                    for i in range(2):
                        t0 = 2*left[i]-height
                        subtract = t0.pos()
                        for t in range(4):
                            out[i][t] += (strip[t]+t0).pos()-subtract
                scores = updated
            assert all(a.x == b.x for a, b in zip(prev, high))
        outputs.extend([[v.x for v in row] for row in out])
    for j, row in enumerate(rows):
        if all(a <= 0 or a >= h for a in row):
            assert outputs[j] == [sum(v for v, a in zip(col, row) if a > 0)
                                  for col in zip(*table)]
    counts[tuple(paid[i] for i in range(3))] += 1
    return outputs


def run():
    rng = Random(191)
    groups = majorant.banks(4, 4)
    s, x, y = groups
    majorant.row_product = routed
    checks = Counter()
    for trial in range(64):
        profile = [(rng.choice((x, y)), rng.choice(majorant.bits(4))) for _ in s]
        w = majorant.prices(groups, profile, 4096)
        mode = trial % 4
        if mode == 1:
            w = {e: t+rng.randrange(-5, 6) for e, t in w.items()}
        if mode >= 2:
            w = {e: rng.randrange(-20, 21) for e in w}
        if mode == 3:
            for e in product(x, y):
                w[e] = 0
            w[x[0], y[0]] = 16
            # Include partially activated digits next to intact rows.
            for j, a in product(s, x):
                w[j, a] = (rng.choice((10, 13, 15)) if j % 2 else 17)-w[a,]
        ans = majorant.graph(groups, w)
        assert ans == majorant.reference(groups, w)
        if mode < 2:
            assert ans == 2*majorant.support(groups, w)[0]
        checks[mode] += 1
    assert len(counts) == 1 and all(ties[d] for d in range(3))
    print("wrapper prices", dict(checks), "per copy (pure including clamp, first, second)",
          dict(counts), "tied evaluations", dict(ties))


if __name__ == "__main__":
    ties, counts = Counter(), Counter()
    run()
