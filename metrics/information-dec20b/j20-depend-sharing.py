"""Exact finite columns and certified TV optima in a disjoint-support test.
No library imports required beyond the Python 3.13 standard library.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def types(n, size):
    if size == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for t in types(n-i, size-1):
                yield (i, *t)


def words(t):
    return factorial(sum(t)) // prod(map(factorial, t))


def margins(t, d):
    return tuple(sum(z for i, z in enumerate(t) if i >> a & 1) for a in range(d))


def columns(d, n, budget):
    """Columns are dictionaries of exact type probabilities."""
    for m in range(budget+1):
        r = n-m
        if r % 2:
            continue
        bulk = {t: F(words(t), comb(r, r//2)**d)
                for t in types(r, 2**d) if margins(t, d) == (r//2,)*d}
        assert sum(bulk.values()) == 1
        for s in types(m, 2**d):
            yield {tuple(x+y for x, y in zip(s, t)): p for t, p in bulk.items()}
    for t in types(n, 2**d):
        if t[-1] >= n-budget:
            yield {t: F(1)}


def target(d, n, w):
    """w is a per-word weight as a function of the all-one count."""
    p = {t: words(t)*w(t[-1]) for t in types(n, 2**d)}
    den = sum(p.values())
    return {t: F(v, den) for t, v in p.items()}


def verify(p, cols, mix, test):
    q = Counter()
    assert min(mix) >= 0 and sum(mix) == 1
    for col, z in zip(cols, mix, strict=True):
        q.update({t: z*v for t, v in col.items()})
    primal = sum(abs(p[t]-q[t]) for t in p)/2
    assert all(0 <= f <= 1 for f in test.values())
    payoff = lambda r: sum(v*test[t] for t, v in r.items())
    dual = payoff(p)-max(map(payoff, cols))
    assert primal == dual
    return primal


def waterfill(p, cols):
    """For disjoint columns, sort the marginal gains of overlap."""
    assert len(set().union(*cols)) == sum(map(len, cols))
    segments = []
    for i, col in enumerate(cols):
        end = F(0)
        for point in sorted({p[t]/v for t, v in col.items()}):
            slope = sum(v for t, v in col.items() if p[t] > end*v)
            if point > end:
                segments.append((slope, i, point-end))
            end = point
    mix = [F(0)]*len(cols)
    spare, level = F(1), F(0)
    for slope, i, length in sorted(segments, reverse=True):
        take = min(spare, length)
        mix[i] += take
        spare -= take
        if spare == 0:
            level = slope
            break
    mix[0] += spare
    test = dict.fromkeys(p, F(1))
    for i, col in enumerate(cols):
        above = sum(v for t, v in col.items() if p[t] > mix[i]*v)
        tied = sum(v for t, v in col.items() if p[t] == mix[i]*v)
        for t, v in col.items():
            if p[t] == mix[i]*v:
                test[t] = F(level-above, tied)
            else:
                test[t] = F(p[t] > mix[i]*v)
    return verify(p, cols, mix, test)


def mask_test():
    """Check the cubic recovery identity and the nonproduct face."""
    signs = list(product((-1, 1), repeat=3))
    for a in range(101):
        p = [i*i+a*(7-i) for i in range(8)]
        m = [sum(v*prod(z[j] for j in range(3) if b >> j & 1)
                 for v, z in zip(p, signs)) for b in range(8)]
        mixed = sum(prod(x)*u*v for x, u in zip(signs, p)
                    for y, v in zip(signs, p)
                    if tuple(i*j for i, j in zip(x, y)) == (1, -1, -1))
        assert 4*mixed == m[0]*m[7]+m[1]*m[6]-m[2]*m[5]-m[4]*m[3]
    for a, b in product(range(8), repeat=2):
        wt = lambda x, y, z: a if x*y*z else b
        pair = lambda x, y, z: wt(x, y, z)*wt(x, 1-y, 1-z)
        assert (pair(0, 0, 0)*pair(1, 0, 1)-pair(0, 0, 1)*pair(1, 0, 0)
                == b**3*(b-a))


if __name__ == "__main__":
    mask_test()
    for d, n, budget in ((2, 8, 0), (3, 7, 1), (3, 8, 0)):
        cols = list(columns(d, n, budget))
        for w in (lambda k: 1, lambda k: int(k == 1), lambda k: 1+(-1)**k):
            print(d, n, budget, len(cols), waterfill(target(d, n, w), cols))
