"""Finite checks of the rank cut and two product controls, without floating point."""
from fractions import Fraction as F
from itertools import product
from math import ceil


def rank_tests():
    # Each symbol denotes 0 or one of the three distinct lines (1,0),(0,1),(1,1).
    # Test every pair of triples and all nonempty quotas in this dimension.
    answers = 0
    critical = 0
    ranks = {}
    for row in product(range(4), repeat=3):
        for mask in range(8):
            directions = {row[g] for g in range(3) if mask >> g & 1} - {0}
            ranks[row, mask] = min(2, len(directions))
    for a, b in product(product(range(4), repeat=3), repeat=2):
        for q, cap in product((1, 2), repeat=2):
            possible = {row: [m for m in range(8)
                              if m.bit_count() == ranks[row, m] <= q] for row in (a, b)}
            all_sets = [(i, j) for i in possible[a] for j in possible[b]
                        if cap == 2 or not i & j]
            best = max(i.bit_count()+j.bit_count() for i, j in all_sets)
            outside = {h: tuple(min(q, ranks[row, 7 ^ h]) for row in (a, b))
                       for h in range(8)}
            cost = {h: cap*h.bit_count()+sum(outside[h]) for h in range(8)}
            assert min(cost.values()) == best
            for h in range(8):
                if cost[h] != best:
                    continue
                for i, j in all_sets:
                    if i.bit_count()+j.bit_count() != best:
                        continue
                    assert tuple((m & ~h).bit_count() for m in (i, j)) == outside[h]
                    assert sum((m & h).bit_count() for m in (i, j)) == cap*h.bit_count()
                if any(g & h == g and g != h and cost[g] == best for g in range(8)):
                    continue
                for g in range(1, 8):
                    if g & h != g:
                        continue
                    growth = [x-y for x, y in zip(outside[h ^ g], outside[h])]
                    assert sum(growth) > cap*g.bit_count()
                    if g.bit_count() == 1:
                        assert set(growth) <= {0, 1}
                    critical += 1
            answers += 1
    return answers, critical


def upper_slots():
    # N=9 labels: empty or singleton on two data bits, zero or unit payload.
    # One coordinate free in each split. Old columns, multipliers and averages fixed.
    labels = list(product((-1, 0, 1), repeat=2))
    mixed = 0
    for bit, end, activation, coeff in product(range(2), range(2), range(2), (8, 10, 20)):
        slack = int(activation != end)
        base = {label: F(slack, 2) for label in labels}
        plus = {(x, y): z + slack*(int(x == bit and y >= 0)-F(2, 9))/4
                for (x, y), z in base.items()}
        minus = {label: slack-z for label, z in plus.items()}
        assert sum(base.values()) == sum(plus.values()) == sum(minus.values())
        for col in (base, plus, minus):
            assert all(0 <= z <= slack for z in col.values())
            if slack:
                assert coeff * sum(col.values()) / len(labels) >= 1
        for i, j in product(range(2), repeat=2):
            def delta(z):
                return z[i,j]-z[i,-1]-z[-1,j]+z[-1,-1]
            assert delta(base) == delta(plus)+delta(minus) == 0
            assert delta(plus) == F(slack*(i == bit), 4)
            mixed += 1
    return mixed


def guard_tests():
    # Three sources, each has two or three mismatches on a three-bit mask.
    # Up to two distinct physical copies of each orientation.
    cases = 0
    choices = [x for x in range(8) if x.bit_count() >= 2]
    for copies in (1, 2):
        for masks in product(choices, repeat=3):
            adj = [[i*copies+l for i in range(3) if x >> i & 1 for l in range(copies)]
                   for x in masks]
            for q in range(1, min(map(len, adj))+1):
                cap = ceil(F(3*q, 2*copies))
                for removed in range(1 << (3*copies)):
                    survive = [sum(1 for j in row if not removed >> j & 1) for row in adj]
                    assert cap*removed.bit_count()+sum(min(q, z) for z in survive) >= 3*q
                    cases += 1
    return cases


if __name__ == "__main__":
    print("tables and strict increases", rank_tests())
    print("split components", upper_slots())
    print("plain product cuts", guard_tests())
