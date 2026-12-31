"""Finite arithmetic checks for balanced.md. No lower bound is inferred from them."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from collections import Counter, defaultdict


def check_tuples():
    # Three protected gates and eight others. The labels in each ordered
    # record are signed statuses. They need not arise from a circuit.
    probes = list(product((-1, 0, 1), repeat=3))
    probes = [a + tuple((sum(x*y for x, y in zip(a, b)) > 0)
                        for b in product((-1, 1), repeat=3)) for a in probes]
    counts = defaultdict(list)
    for pair in combinations_with_replacement(probes, 2):
        sig = tuple((z.count(-1), z.count(1)) for z in zip(*pair))
        counts[sig[:3]].append(sig)
    cases = hits = 0
    for tables in counts.values():
        for u, v in product(tables, repeat=2):
            outside = [i for i in range(3, 11) if not sum(u[i]) and sum(v[i])]
            for t in {sum(v[i]) for i in outside}:
                cases += 1
                for i, (x, y) in enumerate(zip(u, v)):
                    scale = F(1, t)
                    strict = (sum(y)-sum(x))*scale
                    pos = (y[1]-x[1])*scale
                    for g in [-2, 0, 3]:
                        h = max(g, 0)
                        actual = h + scale*((y[1]-x[1])*g -
                                            (sum(y)-sum(x))*h)
                        assert actual == (1-strict)*h + pos*g
                        if i < 3:
                            assert actual == h
                        if i in outside and sum(y) == t:
                            assert strict == 1 and actual == pos*g
                            hits += 1
    return cases, hits


def check_freq():
    count = 0
    for d in range(1, 10):
        for a in combinations_with_replacement(range(1, 10), d):
            load = sum(a)
            peak = max(Counter(a).values())
            assert 4 * load * peak >= d*d
            count += 1
    return count


def check_budget():
    checks = 0
    for p in range(8, 81):
        for s in range((p+1)//2, p*p//32 + 1):
            r = p*p//(32*s)
            for degree in (3, 4, 8):
                k = p*r//16
                b = p*r//(16*(degree+1))
                w = r*s+b
                d = 2*w//p
                assert r <= p and d*16 <= 3*p
                assert 2*k + degree*b + d*r < p*r
                checks += 1
    return checks


if __name__ == "__main__":
    print("balanced comparisons and linear hits", check_tuples())
    print("frequency tables", check_freq())
    print("dimension and exponent budgets", check_budget())
