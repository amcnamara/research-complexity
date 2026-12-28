"""Exact weighted miss probabilities and finite greedy-selection checks."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def weighted_tests():
    sides = list(range(1, 8))
    weights = [F(9, 16), F(5, 8), F(1, 16), F(3, 4), F(1, 8), F(1, 4), F(7, 16)]
    # Independent activation on repeated positions, unequal probabilities.
    names = [1, 2, 4, 2]
    inclusion = [F(7, 8), F(3, 4), F(7, 8), F(2, 3)]
    mass = [F(0)]*8
    for draw in product((0, 1), repeat=len(names)):
        mask = 0
        for x, bit in zip(names, draw):
            if bit:
                mask |= x
        mass[mask] += prod(p if b else 1-p for p, b in zip(inclusion, draw))
    assert sum(mass) == 1

    def prob(event):
        return sum(mass[m] for m in range(8) if event >> m & 1)

    events = []
    for R in range(1 << len(sides)):
        miss = [sum(weights[i] for i, side in enumerate(sides)
                    if R >> i & 1 and not m & side) for m in range(8)]
        if sum(x*p for x, p in zip(miss, mass)) > F(1, 8):
            continue
        ev = sum(1 << m for m, v in enumerate(miss) if v <= F(1, 2))
        assert prob(ev) >= F(3, 4)
        events.append(ev)
    n = 0
    for a, b in product(events, repeat=2):
        assert prob(a & b) >= prob(a)*prob(b)
        n += 1
    return len(events), n


def greedy():
    checks = 0
    # Column stars on four points, half of every incidence from its
    # row and half from its column. Check every demand set of size 3.
    p = [F(0), F(1, 7), F(2, 7), F(4, 7)]
    for columns in combinations(range(1, 16), 3):
        for fac in (1, 2, 4):
            # Give individual miss estimates to row and column terms.
            missrow = [F(fac, 64), F(0), F(fac, 16), F(fac, 32)]
            misscol = [F(fac, 64), F(fac, 32), F(fac, 16)]
            G = list(range(3))
            while G:
                supports = {x: [i for i in G if columns[i] >> x & 1]
                            for x in range(4)}
                A = {x for x in supports if supports[x]}
                a = sum(p[x] for x in A)
                if not a:
                    break
                val = {x: (missrow[x] + sum(misscol[i] for i in supports[x]))/2
                       for x in A}
                aggregate = (sum(p[x]*missrow[x] for x in A) +
                             sum(misscol[i]*sum(p[x] for x in A if i in supports[x])
                                 for i in G))/2
                assert aggregate == sum(p[x]*val[x] for x in A)
                if aggregate > a/8:
                    break
                x = min(A, key=val.get)
                assert val[x] <= F(1, 8)
                for sample in range(16):
                    # Missed charge in the chosen supplier's test.
                    loss = F(int(not sample >> x & 1) +
                             sum(not sample & columns[i] for i in supports[x]), 2)
                    if loss < 1:
                        assert all(sample & columns[i] for i in supports[x])
                    checks += 1
                G = [i for i in G if i not in supports[x]]
    return checks


if __name__ == "__main__":
    print("weighted tests and ordered pairs", weighted_tests())
    print("greedy test masks", greedy())
