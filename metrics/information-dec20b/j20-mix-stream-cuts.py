"""Cuts through one group, with direct exact posterior repair.

Groups 2j and 2j+1 are mates. Each row records the weighted sum of
all x terms on a side. One open coordinate per crossing pair suffices.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def rows(lengths, cross):
    for vals in product(*(range(n+1) for n in lengths)):
        weight = prod(comb(n, t) for n, t in zip(lengths, vals))
        counts = [2*t-n for n, t in zip(lengths, vals)]
        local = sum(i*j for i, j in zip(counts[::2], counts[1::2]))
        yield counts, tuple(counts[i] for i in cross), local, weight


def check(order, r, group, cut, w, mesh):
    left = tuple(r if order.index(i)<group else cut if order[group]==i else 0
                 for i in range(len(order)))
    right = tuple(r-t for t in left)
    cross = [i for i in range(len(order)) if left[i] and right[i^1]]
    assert len({i//2 for i in cross}) == len(cross)
    peak = max(sum(i in order[:t] and (i^1) not in order[:t] for i in order)
               for t in range(len(order)+1))
    assert len(cross) <= peak
    xs = list(rows(left, cross))
    ys = list(rows(right, [i^1 for i in cross]))
    target, fit = Counter(), Counter()
    enc, dec = {}, {}
    for i, (A, x, a, n) in enumerate(xs):
        enc[i] = Counter()
        for z in product(*([t//mesh, t//mesh+1] for t in x)):
            num = prod(mesh-abs(j*mesh-t) for j, t in zip(z, x))
            if num:
                enc[i][z, a//mesh*mesh] += num
        assert sum(enc[i].values()) == mesh**len(x)
        for j, (B, y, b, m) in enumerate(ys):
            q = [u+v for u, v in zip(A, B)]
            score = sum(u*v for u, v in zip(q[::2], q[1::2]))
            assert score == a+b+sum(u*v for u, v in zip(x, y))
            target[i, j] = n*m*(abs(score)<=w)
            for state, t in enc[i].items():
                z, a0 = state
                mass = m*(abs(a0+b+mesh*sum(u*v for u, v in zip(z, y)))<=w)
                assert dec.setdefault(state, {}).setdefault(j, mass) == mass
                fit[i, j] += n*t*mass
    total, approx = sum(target.values()), sum(fit.values())
    assert min(total, approx) > 0
    norms = {state: sum(law.values()) for state, law in dec.items()}
    default = next(state for state, mass in norms.items() if mass)
    errors = raw = missing = 0
    for i in range(len(xs)):
        row = sum(target[i, j] for j in range(len(ys)))
        posterior = {s: t*norms[s] for s, t in enc[i].items() if norms[s]}
        if not posterior:
            missing += int(row > 0)
            posterior = {default: 1}
        paid = sum(posterior.values())
        repair = 0
        for j in range(len(ys)):
            pred = sum(F(t*dec[s][j], paid*norms[s]) for s, t in posterior.items())
            joint = F(row, total)*pred
            repair += joint
            goal = F(target[i, j], total)
            errors += abs(joint-goal)
            raw += abs(F(fit[i, j], approx)-goal)
        assert repair == F(row, total)
    assert errors <= 2*raw
    if mesh == 1:
        assert errors == 0
    return len(fit), missing, int(errors > 0)


if __name__ == "__main__":
    events = Counter()
    for order in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 2, 3, 1)]:
        for r in [2, 3, 4]:
            for t in range(len(order)):
                for left in range(1, r):
                    for mesh in (1, 3):
                        for w in (1, 4):
                            cells, missing, loss = check(order, r, t, left, w, mesh)
                            short = order[t]^1 in order[:t] and left == r-1
                            events.update(cases=1, cells=cells, repaired=missing,
                                          loss=loss, short=int(short))
    print(dict(events))
