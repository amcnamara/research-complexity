"""Finite checks for (35)–(38) using exact arithmetic, including entropies.

The asymptotic size claims are not hypotheses of any finite test.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

from fibers import spaces, dot
from scalar import row, column, rank
from supports import binary_rank_3


def bits(mask):
    return [1 << i for i in range(mask.bit_length()) if mask & (1 << i)]


def bank(allowed, syndrome):
    # One disjoint set of independent columns and all represented sums.
    tab = {0: 0}
    used = 0
    for i in bits(allowed):
        if syndrome[i] not in tab:
            tab.update({s ^ syndrome[i]: word | i for s, word in tab.items()})
            used |= i
    return used, tab


def entropy_and_pivots():
    # exp(3^n H(X_mask | syndrome)), where p=1/3. If c are the masses
    # scaled by 3^n the ratio is prod c^c before splitting / after splitting.
    n = 5
    vals = range(1 << n)
    full = (1 << n)-1
    mass = [2**(n-x.bit_count()) for x in vals]
    assert sum(mass) == 3**n
    tests = overlaps = 0
    for w in spaces(n):
        sy = [sum(dot(x, b) << j for j, b in enumerate(w)) for x in vals]
        def statistic(mask):
            c = Counter()
            for x in vals:
                c[sy[x], x & mask] += mass[x]
            return prod(z**z for z in c.values())
        stats = [statistic(mask) for mask in vals]
        single = {i: Fraction(stats[i-1], stats[2*i-1]) for i in bits(full)}
        assert prod(single.values()) == Fraction(stats[0], stats[full])
        for mask in vals:
            assert Fraction(stats[0], stats[mask]) >= prod(single[i] for i in bits(mask))
            tests += 1
            used, first = bank(mask, sy)
            more, second = bank(mask ^ used, sy)
            rest = mask ^ used ^ more
            target = rest
            while target:
                e = target ^ first[sy[target]]
                f = target ^ second[sy[target]]
                assert not (sy[e] or sy[f]) and e & f == target
                assert e+f-(e ^ f) == 2*target
                overlaps += 1
                target = (target-1) & rest
    print("conditioned projection comparisons", tests, "two pivot extensions", overlaps)


def minor_records():
    records = {}
    for x in range(512):
        h = binary_rank_3(x)
        for rowset, colset in product(range(8), repeat=2):
            if rowset.bit_count() != h or colset.bit_count() != h:
                continue
            r = sum(7 << (3*j) for j in range(3) if rowset >> j & 1)
            c = colset*73
            if binary_rank_3(x & r & c) != h:
                continue
            key = (rowset, colset, x & (r | c))
            assert key not in records
            records[key] = x
    assert set(records.values()) == set(range(512))
    print("distinct pivot records on 3 by 3 binary matrices", len(records))


def ranks():
    # Scalar construction (19) on every even subcube through B=0. At
    # this column the active column in every raw group starts with 1.
    a = [1, 2, 4, 8, 16, 32]
    n = len(a)
    vals = range(1 << n)
    cols = column(0, a)
    func = {(i, x): row(x, a).get((i, 1), (0, 0)) for x in vals for i in range(n)}
    dims, individual = {}, {}
    checks = changes = 0
    for mask in vals:
        active = [i for i in range(n) if mask >> i & 1]
        even = [x for x in vals if not (x & ~mask or x.bit_count() % 2)]
        high = [j for j in vals if not j & ~mask and 1 < j.bit_count() < len(active)-1]
        rows = {i: [sum((-1)**dot(j, x)*func[i, x][t] for x in even)
                    for j in high for t in range(2)] for i in active}
        dims[mask] = rank(rows.values())
        for i in active:
            q = rank([rows[i]])
            individual[mask, i] = q
            assert dims[mask ^ (1 << i)] + q <= dims[mask]
            checks += 1
        if len(active) <= 3:
            continue  # the even equation could itself be a short check
        for e, f in product(even, repeat=2):
            total = [[0, 0], [0, 0]]
            budget = 0
            for i in active:
                delta = [func[i, e][t]+func[i, f][t]-func[i, e ^ f][t] for t in range(2)]
                if (e & f) >> i & 1:
                    budget += 1
                elif (e | f) >> i & 1:
                    assert rank([delta]) <= individual[mask, i]
                    budget += individual[mask, i]
                else:
                    assert not any(delta)
                for u, v in product(range(2), repeat=2):
                    total[u][v] += cols[i, 1][u] * delta[v]
            z = 2*sum(a[i] for i in active if e & f & (1 << i))
            assert total == [[z, 0], [0, z]] and rank(total) <= budget
            changes += 1
    print("quotient restrictions", checks, "three-change tests on signed factors", changes)


if __name__ == "__main__":
    entropy_and_pivots()
    minor_records()
    ranks()
