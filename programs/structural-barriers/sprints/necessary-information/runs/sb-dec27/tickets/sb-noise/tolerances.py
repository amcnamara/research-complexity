"""Rational checks for the allocation obtained from the question family."""
from fractions import Fraction as F
from itertools import product
from math import prod


def greedy(limits):
    remaining = set().union(*limits)
    tol = {}
    price = 1  # exp(G)
    while remaining:
        ratio, _, block = max(
            (len(s & remaining) / error, tuple(sorted(s)), s)
            for s, error in limits.items()
        )
        group = block & remaining
        assert group
        tol.update(dict.fromkeys(group, 1 / ratio**2))
        remaining -= group
        price *= ratio**len(group)
    assert prod(tol.values()) * price**2 == 1
    assert all(sum(tol[i] for i in s) <= e for s, e in limits.items())
    return price


def every_family(n, options):
    sets = [frozenset(i for i in range(n) if mask >> i & 1) for mask in range(1, 2**n)]
    count = 0
    for labels in product((None, *options), repeat=len(sets)):
        limits = {s: e for s, e in zip(sets, labels, strict=True) if e}
        if limits:
            greedy(limits)
            count += 1
    return count


def frozen(blocks, k, r):
    m = blocks * k
    s = k - r
    v = s + blocks * r
    tol = [F(1, 3*v)] * s + [F(blocks, 3*v)] * (v-s) + [F(1, 3)] * (m-v)
    prob = {frozenset([i]): F(int(i >= v), m) for i in range(m)}
    for a in range(s, v, r):
        prob[frozenset(range(s)) | frozenset(range(a, a+r))] = F(v, m*blocks)
    assert sum(prob.values()) == 1
    marginal = [F(0)] * m
    for q, weight in prob.items():
        norm = 3 * sum(tol[i] for i in q)
        assert norm <= 1 and (not weight or norm == 1)
        for i in q:
            marginal[i] += weight * 3 * tol[i]
    assert marginal == [F(1, m)] * m
    price = 3**m * v**s * F(v, blocks)**(blocks*r)
    assert prod(tol) * price == 1
    estimate = greedy(dict.fromkeys(prob, F(1, 3)))
    assert estimate <= price <= estimate**2


if __name__ == "__main__":
    print("common error, four coordinates:", every_family(4, (F(1, 3),)))
    print("two possible errors, three coordinates:", every_family(3, (F(1, 3), F(1, 9))))
    cases = 0
    for blocks in range(2, 9):
        for k in range(2, 9):
            for r in range(1, k+1):
                frozen(blocks, k, r)
                cases += 1
    print("core and petals, primal and dual:", cases)
