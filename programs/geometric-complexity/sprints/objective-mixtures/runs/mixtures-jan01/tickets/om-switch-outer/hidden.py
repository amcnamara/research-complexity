"""Exact checks for hidden.md on the direct nonnegative losses."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def rays(a, b, c):
    # Chambers of the subset sums on three ordered masses.
    assert 0 < a <= b <= c
    if c >= a+b:
        return [(a, (1, 1, 2)), (b-a, (0, 1, 1)), (c-a-b, (0, 0, 1))]
    return [(c-b, (1, 1, 2)), (b-a, (0, 1, 1)), (a+b-c, (1, 1, 1))]


def ordered():
    forms = list(product(range(2), repeat=3))
    def dot(x, y):
        return sum(i*j for i, j in zip(x, y))
    checked = 0
    for a, b, c in combinations(range(1, 16), 3):
        for vals in ((a, b, c), (a, a, c), (a, c, c), (a, a, a)):
            z = rays(*vals)
            for j in range(3):
                assert sum(q*v[j] for q, v in z) == vals[j]
            for i in forms:
                for j in forms:
                    if dot(i, vals) <= dot(j, vals):
                        assert all(q*dot(i, v) <= q*dot(j, v) for q, v in z)
                        checked += 1
    return checked


def fixture(weights, base):
    r, s, t = 8, 2, 3
    k = 3*r
    core = set(range(r-s))
    labels = list(range(k))
    masks = [{1, 2, 3, 5, 6, 7, 10, 11}, {0, 2, 4, 6, 9, 11, 13, 14},
             {3, 4, 5, 7, 8, 9, 11, 12}]
    marked = {0, 1, 2}
    d = [len(marked-m) for m in masks]
    assert d == [1, 1, 3]
    extra = [F(x, n) for x, n in zip(weights, d)]
    back = [(core | {6, i}, base * F(i, sum(range(7, k)))) for i in range(7, k)]
    total = base + sum(extra)
    p = {i: sum(q for a, q in back if i in a) for i in labels}
    pairs = {i: {j: sum(q for a, q in back+list(zip(masks, extra))
                         if i in a and j in a)/total for j in labels} for i in labels}
    dist = lambda i, j: pairs[i][i]+pairs[j][j]-2*pairs[i][j]
    m = [sum(pairs[j][j]-pairs[i][j] for i in marked) for j in labels]
    assert all(m[j]*total == sum(x for x, a in zip(weights, masks) if j in a)
               for j in labels)
    C = 32*comb(k, 2)*(12*r+2)**2+2
    K = 20*(t+1)
    cap = 4*K + 2*K*t*factorial(t)
    assert r*(r-1)*r*F(cap, C) < F(1, 2)
    kept = dropped = 0
    for scale in [1, 10**20, 10**60, 10**100]:
        rem = F(0)
        # Coarse readings model unresolved comparisons. Reverse label order at ties.
        def order(read):
            return sorted(labels, key=lambda j: (read(j)*scale*C//(2*K), -j))
        if scale*base*C > 4*K*total:
            classes = {}
            for i in core:
                classes.setdefault(tuple(i in a for a in masks), set()).add(i)
            union = set()
            for cl in classes.values():
                i = min(cl)
                perm = order(lambda j: dist(i, j))
                union.update(perm[:max(perm.index(j) for j in cl)+1])
            assert core <= union and len(union-core) <= 2*s
            assert all(2*p[i] > base for i in union-core)
            kept += 1
        else:
            rem += scale*base/total
            dropped += 1
        perm = order(lambda j: m[j])
        for q, v in rays(*weights):
            if not q:
                continue
            w = [F(q*x, b) for x, b in zip(v, d)]
            if scale*q*sum(v)*C > 2*K*factorial(t)*total:
                active = [sum(x for x, a in zip(w, masks) if j in a) for j in perm]
                assert sorted(bool(x) for x in active) == list(map(bool, active))
                assert min(x for x in active if x)*t*factorial(t) >= sum(w)
                kept += 1
            else:
                rem += scale*sum(w)/total
                dropped += 1
        assert rem*C <= cap
        for sel in [set(range(k)), set(), core, marked, *masks]:
            for a in masks + [b for b, _ in back]:
                j = len(sel & a)
                assert 1-j+comb(j, 2) >= 0
    return kept, dropped


if __name__ == "__main__":
    print("ordered pairs", ordered())
    cases = [(1, 1, 1), (1, 2, 3), (1, 2, 10**70), (2, 3, 4), (1, 10**30, 10**65)]
    tests = [fixture(x, b) for x in cases for b in (F(1, 10**20), F(3), F(10**72))]
    print("retained and dropped", tuple(map(sum, zip(*tests))))
