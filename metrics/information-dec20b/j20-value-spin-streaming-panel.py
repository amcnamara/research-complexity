"""Explicit two-word cancellation and fair sign projection tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def chi(s, word):
    ans = 1
    for i in s:
        ans *= word[i]
    return ans


def tree(answers, target):
    x, y, z, w = answers
    i = 2 if x*y == target else 4
    return {0: x, 1: y, i: z, i+1: w}


def vector(word, triples):
    seen = set(word)
    u = Counter({e: chi(e, word) for e in triples if e <= seen})
    a = Counter({(e, f): chi(e ^ f, word) for e, f in combinations(triples, 2)
                 if e-seen and e-seen == f-seen})
    return u, a


def add(x, y):
    return Counter({i: x[i]+y[i] for i in x.keys() | y.keys()})


def pairing(m, a):
    return sum(2*val*m[e]*m[f] for (e, f), val in a.items())


def run():
    n = 6
    triples = [frozenset(e) for e in combinations(range(n), 3)]
    answers = list(product((-1, 1), repeat=4))
    cond = 0
    for target in (-1, 1):
        mean_c = Counter()
        mean_a = Counter()
        mean_u = Counter()
        for record in answers:
            word = tree(record, target)
            rest = set(range(n))-set(word)
            comp = [word | dict(zip(rest, fill))
                    for fill in product((-1, 1), repeat=len(rest))]
            u, a = vector(word, triples)
            mean_u = add(mean_u, u)
            for e, f in combinations(triples, 2):
                val = a[e, f]+u[e]*u[f]
                assert len(comp)*val == sum(chi(e ^ f, full) for full in comp)
                mean_c[e, f] += val
                mean_a[e, f] += a[e, f]
                cond += 1
        assert not any(mean_c.values())
        assert not any(mean_u.values())
        assert mean_a[frozenset((0, 2, 3)), frozenset((1, 2, 3))] == -8*target

    count = correction = mixed = trace = 0
    for r in answers:
        initial = dict(zip((0, 1, 4, 5), r))
        m0, a0 = vector(initial, triples)
        tr0 = 2*sum(v*v for v in a0.values())
        for s in answers:
            word = tree(s, r[0]*r[1])
            u, a = vector(word, triples)
            m, mat = add(m0, u), add(a0, a)
            trace += 2*sum(v*v for v in mat.values())-2*tr0
            mixed += pairing(m, mat)
            correction += pairing(m0, a)
            count += 1
    assert trace and mixed and trace+2*mixed == 2*correction
    print("leaf identities", cond, "paths", count, "mean deviations",
          [F(z, count) for z in (trace, mixed, correction)])


def moments():
    ratios = 0
    for p in range(2, 102, 2):
        for j in range(p//2+1):
            assert comb(p, 2*j) <= comb(p//2, j)*(p-1)**j
            ratios += 1
    print("moment coefficients", ratios)


if __name__ == "__main__":
    run()
    moments()
