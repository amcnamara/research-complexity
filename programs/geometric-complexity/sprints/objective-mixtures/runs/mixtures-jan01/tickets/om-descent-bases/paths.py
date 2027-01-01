"""Three triples, all four ordered partitions into consecutive groups.

Test the relabelings, tag margins and common segment losses. No local-rank
premise is attributed to the test segment.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb

bits = tuple(product((0, 1), repeat=3))
r = 9
fillers = tuple(range(11, 3*r))
pins = {9, 10}


def pad(labels):
    assert len(labels) <= r
    return frozenset(labels) | frozenset(fillers[:r-len(labels)])


def swapped(mask, z):
    return frozenset(a ^ z[a//2] if a < 6 else a for a in mask)


def add(row, epsilon, changes):
    assert sum(w for a, w in changes) == 1
    return [(a, w*(1-epsilon)) for a, w in row] + [(a, w*epsilon) for a, w in changes]


def node(group, z):
    main = pins | {2*i+z[i] for i in group}
    out = [(pad(main), F(3, 4))]
    for i in group:
        pair = {2*i + 1-z[i], 6+i}
        out.extend((pad(pair | p), F(1, 8*len(group))) for p in (set(), {9}))
    return out


def margins(row, groups, z, depth):
    p = [sum(w for a, w in row if j in a) for j in range(6)]
    for group in groups[:depth]:
        alpha = sum(p[2*min(group):])
        for i in group:
            s = p[2*i+z[i]] - p[2*i + 1-z[i]]
            assert 4*len(group)*s > alpha
    if depth < len(groups):
        assert sum(p[2*min(groups[depth]):]) == 0


def hitloss(a, x):
    j = len(a & x)
    return comb(j, 2) + 1 - j


def test():
    nodes = leaves = transported = 0
    survivor_checks = 0
    forced = set()
    canonical = {}
    for split in product((0, 1), repeat=2):
        ends = [0] + [i+1 for i, yes in enumerate(split) if yes] + [3]
        groups = [tuple(range(i, j)) for i, j in zip(ends, ends[1:])]
        for z in bits:
            row = [(pad(pins), F(1))]
            for depth, group in enumerate(groups, 1):
                row = add(row, F(1, 16**depth), node(group, z))
                margins(row, groups, z, depth)
                last = max(group)+1
                for v in product((0, 1), repeat=9):
                    x = pins | {j for j, b in enumerate(v) if b}
                    tight = all(hitloss(a, x) == 0 for a, w in row)
                    keeps = all(v[2*i+z[i]] == 0 and v[2*i+1-z[i]] + v[6+i] == 1
                                for i in range(last))
                    assert tight == keeps
                    survivor_checks += 1
                nodes += 1
            leaves += 1
            forced.add(swapped(pins | {1, 3, 5}, z))
            # In the common inner segment, scores are the two signs of
            # the difference between the (1,3) and (1,5) pair frequencies.
            # Both vanish at each canonical leaf.
            assert all(not ({1, 3} <= swapped(a, z) or {1, 5} <= swapped(a, z))
                       for a, w in row)
            literals = (1, 3, 5, 6, 7, 8)
            for size in range(7):
                for subset in combinations(literals, size):
                    # Private zeros replace the six missing literals.
                    base = {v if v in subset else 11+j for j, v in enumerate(literals)}
                    a0 = frozenset(base | {17, 18, 19})
                    a1 = swapped(a0, z)
                    trial = add(row, F(1, 16**5), [(a1, 1)])
                    margins(trial, groups, z, len(groups))
                    key = (split, subset)
                    copy = tuple((swapped(a, z), w) for a, w in trial)
                    assert canonical.setdefault(key, copy) == copy
                    sign = int({1, 3} <= a0) - int({1, 5} <= a0)
                    for x in bits:
                        word = pins | {2*i+1 if x[i] else 6+i for i in range(3)}
                        expected = hitloss(a0, word)
                        actual = hitloss(a1, swapped(word, z))
                        for q in (-1, 1):
                            # Remove the common positive step.
                            visible = int(swapped({1, 3}, z) <= a1) - int(swapped({1, 5}, z) <= a1)
                            charge = actual + abs(visible) - q*visible
                            assert charge == expected + abs(sign) - q*sign
                            transported += 1
    assert len(forced) == 8
    print(nodes, "node visits,", leaves, "leaves,", survivor_checks,
          "tie checks,", transported, "transported entries")


if __name__ == "__main__":
    test()
