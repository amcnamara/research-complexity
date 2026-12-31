"""Exact finite checks of internal (1)-(5), using small integer signed graphs."""
from random import Random
from fractions import Fraction as F
from itertools import product

rng = Random(4623)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def check_substitution():
    # Arbitrary executions here need not agree on a target. Their weighted
    # scalar tests the algebra as well, since no scalar constancy is used there.
    negative, omitted = 0, 0
    for _ in range(300):
        n = rng.randrange(2, 11)
        a = [[rng.randrange(-2, 3) for _ in range(i)] for i in range(n)]
        c = [rng.randrange(-2, 3) for _ in range(n)]
        b = [rng.randrange(-3, 4) for _ in range(n)]
        probes = rng.randrange(1, 6)
        masks = [[0]*n]+[[rng.randrange(-1, 2) for _ in b] for _ in range(probes)]
        weights = [1-probes]+[1]*probes
        t = [sum(map(abs, column)) for column in zip(*masks)]
        s = [column.count(1) for column in zip(*masks)]
        keep = [v != 1 and rng.randrange(3) != 0 for v in t]
        negative += sum(v > 1 for v in t)
        omitted += sum(v != 1 and not k for v, k in zip(t, keep))
        for u in (-2, -1, 0, 1, 3):
            xs = []
            for mask in masks:
                x = []
                for i, row in enumerate(a):
                    g = b[i]*u+dot(row, x)
                    x.append(g if mask[i] > 0 else 0 if mask[i] < 0 else max(g, 0))
                xs.append(x)
            bar = [dot(weights, col) for col in zip(*xs)]
            gap = [b[i]*u+dot(row, bar) for i, row in enumerate(a)]
            shift = [rng.randrange(-4, 5)*u for _ in b]
            v = [max(g+tau, 0) if k else 0 for g, tau, k in zip(gap, shift, keep)]
            err = [bar[i]-s[i]*gap[i]-(1-t[i])*v[i] for i in range(n)]
            # Propagate E through the linear paths, independently of the trial.
            diff, demand = [], []
            for i, row in enumerate(a):
                ng = dot(row, diff)
                diff.append(err[i]+s[i]*ng)
                demand.append(ng+shift[i])
            trial = []
            for i, row in enumerate(a):
                g = b[i]*u+dot(row, trial)
                out = max(g+demand[i], 0) if keep[i] else 0
                assert out == v[i]
                trial.append(s[i]*g+(1-t[i])*out)
            assert dot(c, trial)+dot(c, diff) == dot(weights, [dot(c, x) for x in xs])
    return negative, omitted


def rank(columns):
    rows = {}
    for col in columns:
        w = list(map(F, col))
        for i, v in rows.items():
            if w[i]:
                w = [x-w[i]*y for x, y in zip(w, v)]
        if any(w):
            i = next(i for i, x in enumerate(w) if x)
            rows[i] = [x/w[i] for x in w]
    return len(rows)


def check_generation():
    # One child support on all singles and its one pair. Each hinge may
    # instead use the two-control identity. Ideal retained hinges and
    # residuals are tested as evaluation vectors on this fixed price set.
    grid = list(product((-1, 0, 1), repeat=3))
    raw = list(zip(*grid))
    gaps = [(x, x+y+z-y, max(0, x)-max(y, x+y+z)) for x, y, z in grid]
    target = tuple(max(0, x, y, x+y+z) for x, y, z in grid)
    library = [(a, tuple(max(i, 0) for i in a)) for a in zip(*gaps)]
    totals = []
    for subset in product((False, True), repeat=3):
        taps = [h for flag, (_, h) in zip(subset, library) if flag]
        V = raw+taps
        W = V+[target]
        U = raw.copy()
        extra = 0
        while rank(U+[target]) > len(U):
            choices = [(rank(W+U+[h])-rank(W+U), i)
                       for i, (a, h) in enumerate(library)
                       if rank(U+[a]) == len(U) and rank(U+[h]) > len(U)]
            cost, j = min(choices)
            U.append(library[j][1])
            extra += cost
        unused = rank(W+U)-len(U)
        assert len(U) == rank(V)+(rank(W)-rank(V))-unused+extra
        totals.append(extra)
    assert min(totals) == 0 and max(totals) == 2
    return totals


if __name__ == "__main__":
    print("negative multipliers, voluntary omissions", check_substitution())
    print("out-of-span additions", check_generation())
