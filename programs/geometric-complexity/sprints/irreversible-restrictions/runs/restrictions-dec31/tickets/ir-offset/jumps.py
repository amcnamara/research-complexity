"""Finite rational checks of (12), (16), (17) and (18) on two fixed fixtures."""
from fractions import Fraction
from itertools import pairwise

from offset import table, test

LIMIT = 10**9
FIELDS = ((-1603, -2027), (3001, -2531), (-2603, 1619), (2707, 1801),
          (1831, 2311), (13, 1999), (-13, 1999), (-123, 729), (-113, -443))


def cap(a, b, j, s):
    """Zero-buffer controls. The old graph is two given lists and a hinge."""
    gaps = []

    def pos(x):
        gaps.append(x)
        return max(x, 0)

    def low(x, y):
        return x - pos(x - y)

    def supplied(f):
        _, x, y, w = table(f, j)
        t = pos(x)
        u = t + pos(y - t)
        return u + pos(w - u)

    d = [x - y for x, y in zip(a, b)]
    u = [pos(x) for x in d]
    v = [p - x for p, x in zip(u, d)]
    t = sum(u) - s
    w = sum(u) + sum(v) - t
    p, q = pos(t), pos(w)
    ca, cb = sum(u) - t + p, q
    f, g = [], []
    for x, y, l, r in zip(a, b, u, v):
        z0, z1 = low(l, p), low(r, p)
        r0, r1 = low(r, q), low(l, q)
        ca -= z0
        cb -= r0
        f.append(y + z0 - z1)
        g.append(x + r0 - r1)
    left, right = supplied(f), supplied(g)
    value = ca + left + pos(cb - ca + right - left)
    assert len(gaps) == 19
    assert value == max(max(table(a, j)), s + max(table(b, j)))
    return gaps, value


def switch(a, b, j, s):
    gaps = []
    value, *_ = test(a, b, j, s, share=6, gaps=gaps)
    return gaps, value


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def rank(rows):
    pivots = {}
    for row in rows:
        r = list(map(Fraction, row))
        for i in sorted(pivots):
            if r[i]:
                r = [x-r[i]*y for x, y in zip(r, pivots[i], strict=True)]
        i = next((k for k, v in enumerate(r) if v), None)
        if i is not None:
            pivots[i] = [x/r[i] for x in r]
    return len(pivots)


def readings(trace):
    gaps, value = trace
    return tuple(max(x, 0) for x in gaps) + (value,)


def events(graph, a, b, j):
    """Insert roots in gate order. Each current interval has an affine gap."""
    lo, hi = Fraction(-LIMIT), Fraction(LIMIT)
    traces = {s: graph(a, b, j, s) for s in (lo, hi)}
    for i in range(len(traces[lo][0])):
        for l, r in pairwise(sorted(traces)):
            u, v = traces[l][0][i], traces[r][0][i]
            if u * v < 0:
                t = l - (r-l)*u/(v-u)
                traces[t] = graph(a, b, j, t)
                assert traces[t][0][i] == 0
    times = sorted(traces)
    data = [readings(traces[t]) for t in times]
    slopes = [tuple(x/(r-l) for x in diff(v, u))
              for (l, r), (u, v) in zip(pairwise(times), pairwise(data), strict=True)]
    theta = max(table(a, j)) - max(table(b, j))
    changes = [(t, diff(q, p)) for t, (p, q) in
               zip(times[1:-1], pairwise(slopes), strict=True)]
    assert theta in times
    assert all(row[-1] == (t == theta) for t, row in changes)
    for i, (vl, vr) in enumerate(zip(data[0], data[-1], strict=True)):
        dl, dr = slopes[0][i], slopes[-1][i]
        assert dr - dl == sum(row[i] for _, row in changes)
        moment = sum((t-theta)*row[i] for t, row in changes if t != theta)
        assert (vr-hi*dr) - (vl-lo*dl) == -theta*(dr-dl) - moment
    return ([row[:-1] for t, row in changes if t != theta and any(row)],
            diff(slopes[-1][:-1], slopes[0][:-1]))


def columns(graph, a, b, j, side):
    """Integer directional probes in the two common fields and pair price."""
    def evaluate(i, step):
        def lift(f):
            return tuple(x + step*(k == i) for k, x in enumerate(f))

        trace = graph(lift(a), lift(b), j + step*(i == 2), side*LIMIT)
        return readings(trace)
    center = evaluate(0, 0)
    cols = []
    for i in range(3):
        col = diff(evaluate(i, 1), center)
        assert col == diff(center, evaluate(i, -1))
        cols.append(col)
    return cols

def check(graph):
    e, jumps, hidden = [], [], []
    child = {-1: [], 1: []}
    fields = [tuple(128*x for x in q) for q in FIELDS]
    for j in (-128*29, 128*29):
        local_e, local_raw, local_hidden = [], [], []
        a = (128*331, -128*857)
        known = {}
        for b in fields + [a]:
            actual, ds = events(graph, a, b, j)
            local_raw.extend(actual)
            left, right = [columns(graph, a, b, j, side) for side in child]
            assert left == columns(graph, a, a, j, -1)
            assert right == columns(graph, b, b, j, 1)
            for l, r in zip(left, right, strict=True):
                delta = diff(l, r)
                local_e.append(tuple(x-delta[-1]*y for x, y in
                                     zip(delta[:-1], ds, strict=True)))
            scores = table(b, j)
            assert scores.count(max(scores)) == 1
            winner = scores.index(max(scores))
            anchor = known.setdefault(winner, right)
            local_hidden.extend(diff(x[:-1], y[:-1]) for x, y in zip(right, anchor))
            for side in child:
                child[side].append(columns(graph, b, b, j, side))
        assert len(known) == 4
        assert rank(local_e) >= 3
        assert rank(local_raw + local_e) == rank(local_raw)
        if graph is cap:
            assert rank(local_hidden) == rank(local_e) - 1 >= 2
            assert rank(local_hidden + local_e) == rank(local_e)
        e.extend(local_e)
        hidden.extend(local_hidden)
        jumps.extend(local_raw)
    for side, probes in child.items():
        u = [diff(c[:-1], d[:-1]) for cols in probes
             for c, d in zip(cols, probes[0], strict=True)]
        extra = rank(u+e) - rank(u)
        if graph is cap:
            assert extra == 1 and rank(hidden) == rank(e)-1
            assert rank(u+hidden) == rank(u)
        else:
            assert extra <= 3
        print(graph.__name__, side, "off-wall changes", len(jumps),
              "jump rank", rank(jumps), "test rank", rank(e),
              "child rank", rank(u), "test modulo child", extra,
              "jumps modulo child", rank(u+jumps)-rank(u))


if __name__ == "__main__":
    check(cap)
    check(switch)
