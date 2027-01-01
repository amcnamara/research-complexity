"""Finite checks for grouped quadratic constraints and the path charge."""

from itertools import combinations, product, combinations_with_replacement
from fractions import Fraction as F


def group_test():
    # Two groups of two logical bits and one singleton group.
    # Vary the constant hit count and all five signed coefficients.
    n = 5
    groups = [(0, 1), (2, 3), (4,)]
    base = set()
    for G, H in product(groups, repeat=2):
        if G == H:
            continue
        for i in range(len(H)+1):
            for t in combinations(H, i):
                base.add(tuple(sorted(G+t)))
    def g(h):
        return (h-1)*(h-2)//2
    total = passed = positive = 0
    for bits in product(range(-2, 3), repeat=n):
        for t in range(-4, 7):
            total += 1
            if any(g(t+sum(bits[i] for i in y)) for y in base):
                continue
            passed += 1
            c = g(t)
            positive += c > 0
            for G in groups:
                assert not any(bits[i]*bits[j] for i, j in combinations(G, 2))
            for G, H in combinations(groups, 2):
                block = [bits[i]*bits[j] for i in G for j in H]
                assert min(block) >= 0 and sum(block) == c
            if not c:
                assert all(g(t+sum(b*x for b, x in zip(bits, y))) == 0
                           for y in product((0, 1), repeat=n))
    return total, passed, positive


def flows():
    n = 8
    arcs = list(combinations(range(n), 2))  # topological order by tail
    # All source-sink paths, then feasible flows of demand two at unit capacity.
    paths = []
    for flags in product((0, 1), repeat=n-2):
        nodes = [0]+[i+1 for i, x in enumerate(flags) if x]+[n-1]
        uses = set(zip(nodes, nodes[1:]))
        paths.append(tuple(int(e in uses) for e in arcs))
    pool = [tuple(x+y for x, y in zip(a, b))
            for a, b in combinations_with_replacement(paths, 2)
            if all(x+y <= 1 for x, y in zip(a, b))]
    pool = sorted(set(pool))
    def balance(x, group):
        out = [0]*n
        for i in group:
            tail, head = arcs[i]
            out[tail] -= x[i]
            out[head] += x[i]
        return tuple(out)
    recombined = records = checks = 0
    for size in range(3, 15):
        groups = [range(j, min(j+size, len(arcs))) for j in range(0, len(arcs), size)]
        for path in paths:
            for group in groups:
                val = balance(path, group)
                assert sum(abs(a) for a in val) in (0, 2)
                checks += 1
        buckets = {}
        for flow in pool:
            key = tuple(balance(flow, g) for g in groups)
            buckets.setdefault(key, []).append(flow)
        records += len(buckets)
        assert len(buckets) <= (1+n*n)**(2*len(groups))
        feasible = set(pool)
        for same in buckets.values():
            local = [set(tuple(x[i] for i in g) for x in same) for g in groups]
            for changes in product(*local):
                assert sum(changes, ()) in feasible
                recombined += 1
    return len(paths), len(pool), checks, records, recombined


def product_law():
    # One slot marginal is the row projection of the uniform disjoint law.
    s = 3
    rows = range(1 << s)
    mass = {i: F(2**(s-i.bit_count()), 3**s) for i in rows}
    assert sum(mass.values()) == 1
    best = 0
    checks = 0
    for choices in range(1 << len(rows)):
        a = [i for i in rows if choices >> i & 1]
        b = [j for j in rows if all((i & j).bit_count() != 1 for i in a)]
        count = sum(i & j == 0 for i in a for j in b)
        best = max(best, count)
        checks += 1
    assert best == 2**s
    for family in [lambda i, j: i == j, lambda i, j: i <= j,
                   lambda i, j: i+j <= 3, lambda i, j: i & j == 0]:
        pairs = [(i, j) for i in rows for j in rows if family(i, j)]
        lhs = sum(mass[i]*mass[j] for i, j in pairs)
        assert lhs <= (sum(mass[i] for i in set(i for i, _ in pairs)) *
                       sum(mass[j] for j in set(j for _, j in pairs)))
    return checks, best


if __name__ == "__main__":
    print("quadratics tested, vanishing, positive constant", *group_test())
    print("paths, flows, interval checks, records, recombinations", *flows())
    print("row sets, best rectangle", *product_law())
