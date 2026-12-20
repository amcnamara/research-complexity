"""Exact checks for the hidden-pilot argument. Standard library only."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def cyclic():
    """Check both normalizations with a finite group replacing Gaussian space."""
    checks = 0
    for m in range(2, 9):
        group = range(m)
        pilot = [F(i + 1, sum(range(1, m + 1))) for i in group]
        rest = list(reversed(pilot))
        total = [sum(pilot[d] * rest[(r - d) % m] for d in group) for r in group]
        for q, a in product(group, range(2)):
            def feedback(r):
                t = F(((r + q) % m) ** 2, (m - 1) ** 2)
                return t if a else 1 - t

            def weight(r, d):
                return feedback(r) * total[r] / pilot[d]

            c = sum(feedback(r) * total[r] for r in group)
            for w in group:
                assert sum(pilot[d] * weight((w + d) % m, d) for d in group) == c
                checks += 1
            for r in group:
                assert sum(pilot[d] * rest[(r - d) % m] * weight(r, d)
                           for d in group) == total[r] * feedback(r)
                checks += 1
    return checks


def tensor():
    """A singular row, overlapping quadratic terms and a cubic term."""
    n = 4
    masks = list(product(range(2), repeat=n))
    delta = F(1, 3)
    p = [delta ** k for k in (1, 2, 3)]
    terms = [[((2,), 1), ((0,), -1)],
             [((0, 1), 2), ((1, 2), -1), ((2, 3), 1)],
             [((0, 2, 3), -2), ((0, 1, 2), 1)]]
    fibers = defaultdict(lambda: [F(0)] * 4)
    mass = F(0)
    v = [F(0)] * 3
    dv = [[F(0)] * 3 for _ in v]
    dr = [[F(0)] * 3 for _ in v]
    records = 0
    for x, y in product(masks, repeat=2):
        # P(X=0,Y=0)=1/4, P(1,0)=1/4, P(1,1)=1/2. Y is fair.
        prob = prod(((F(1, 4), 0), (F(1, 4), F(1, 2)))[u][b] for u, b in zip(x, y))
        if not prob:
            continue
        mass += prob
        rows = []
        for terms_k in terms:
            rows.append([(s, a * (prod(2*y[i]-1 for i in s)
                                  - prod(F(1, 3) if x[i] else -1 for i in s)))
                         for s, a in terms_k])
        r = [sum(t for _, t in row) for row in rows]
        avg = [F(0)] * 3
        for mask in masks:
            records += 1
            u = delta ** sum(mask) * (1-delta) ** (n-sum(mask))
            d = [sum(t for s, t in row if all(mask[i] for i in s)) for row in rows]
            bad = sum(t for s, t in rows[1] if any(mask[i] for i in s))
            fiber = x, mask, tuple(b for b, t in zip(y, mask) if not t)
            for i in range(3):
                avg[i] += u * d[i]
                fibers[fiber][i] += prob * u * d[i]
                for j in range(3):
                    dv[i][j] += prob * u * d[i] * d[j]
                    dr[i][j] += prob * u * d[i] * r[j]
            fibers[fiber][3] += prob * u * bad
        for i in range(3):
            assert avg[i] == p[i] * r[i]
            v[i] += prob * r[i] ** 2
    assert mass == 1
    assert all(k > 0 for k in v)
    assert dv == dr == [[p[i] * v[i] if i == j else 0 for j in range(3)]
                        for i in range(3)]
    assert all(u[:3] == [0] * 3 for u in fibers.values())
    wrong = sum(bool(u[3]) for u in fibers.values())
    assert wrong > 0
    return records, len(fibers), wrong


if __name__ == "__main__":
    print("Cyclic normalizations:", cyclic())
    print("Tensor records, fibers, failures for touching terms:", tensor())
