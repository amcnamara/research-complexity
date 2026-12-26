"""Finite checks for prefix.md and tables.md. No asymptotic inference."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import ceil


def root_bound(z, degree):
    """Rational upper bound by the next 1/4096, exact on grid points."""
    if not z:
        return Q(0)
    a, b = 0, 4096 * max(1, ceil(z))
    target = z.numerator * 4096 ** degree
    while a + 1 < b:
        mid = (a + b) // 2
        if mid ** degree * z.denominator >= target:
            b = mid
        else:
            a = mid
    return Q(b, 4096)


def orders(size, cells, degree, positive):
    # Conditional on the cell, the law is uniform on its members.
    law = [(mass / len(cell), cell) for mass, cell in cells]
    nu = [sum(w for w, c in law if x in c) for x in range(size)]
    assert sum(nu) == 1
    checks = scaled = changed = 0
    for count in range(1, size + 1):
        for order in permutations(range(size), count):
            f = {x: Q(1, (2 * size) ** rank) for rank, x in enumerate(order)}
            for cap in [Q(1), Q(5, 4), Q(3, 2), Q(2)]:
                pi = {x: Q(1) for x in order}
                for _ in range(4):
                    checks += 1
                    moment = Q(0)
                    load = {x: Q(0) for x in order}
                    for prob, c in law:
                        inside = [x for x in order if x in c]
                        if not inside:
                            continue
                        mean = sum(f[x] * pi[x] for x in inside) / len(c)
                        prefix = Q(0)
                        for x in inside:
                            value = f[x] * pi[x] / mean
                            load[x] += prob * value / nu[x]
                            moment += prob * value * root_bound(value, degree)
                            prefix += value
                            if pi[x] == 1:
                                assert 2 * prefix >= len(c)
                                if any(pi[y] < 1 for y in inside[:inside.index(x)]):
                                    changed += 1
                        assert prefix == len(c)
                    # Test (4) with the actual maximum load of this iterate.
                    M = max(Q(1), max(load.values()))
                    if positive:
                        assert moment <= 2 * M
                    else:
                        assert moment ** 2 <= M
                    small = [x for x in order if pi[x] < 1]
                    assert all(load[x] >= cap for x in small)
                    scaled += bool(small)
                    assert sum(nu[x] for x in small) * cap <= 1
                    new = {x: min(Q(1), cap * pi[x] / load[x]) for x in order}
                    assert all(0 < new[x] <= pi[x] for x in order)
                    pi = new
    assert scaled and changed
    return checks, scaled, changed


BITS = (0, 1)
PAIRS = tuple(product(BITS, repeat=2))
TABLES = tuple(product(range(4), repeat=2))


def split(averages):
    # Counts have a common denominator, suppressed here.
    low = min(averages.values())
    return {None: low, **{a: x - low for a, x in averages.items()}}


def expansion(group, frame):
    # Two nodes. The first symbol anticipates the second position p.
    # The second averaging law may use the first position j.
    j, mask, p, other = frame
    first = [split({(a, t): sum((x, y) in group for x in range(4)
                               if (x >> j & 1) == mask ^ a ^ t)
                    for a, t in PAIRS}) for y in range(4)]
    terms = {}
    for i in first[0]:
        second = split({b: sum(first[y][i] for y in range(4)
                               if (y >> p & 1) == other ^ j ^ b) for b in BITS})
        if i is None or i[1] == p:
            terms[None if i is None else i[0]] = second
    return terms


def density(terms, a, b, width=2):
    return sum(terms[i][r] for i in (None, a) for r in (None, b)
               if (i is not None) + (r is not None) <= width)


def dyadic(order):
    # Check every prefix against the sum of its interval expansions.
    tests = tight = 0
    for frame in product(BITS, repeat=4):
        j, mask, p, other = frame
        cells = {(a, b): {(x, y) for x, y in TABLES
                           if (x >> j & 1) == mask ^ a ^ p
                           and (y >> p & 1) == other ^ j ^ b}
                 for a, b in PAIRS}
        intervals = {}
        budget = 0
        for h in (16, 8, 4, 2, 1):
            maximum = 0
            for l in range(0, 16, h):
                group = set(order[l:l+h])
                terms = expansion(group, frame)
                intervals[l, h] = terms
                for a, b in PAIRS:
                    assert density(terms, a, b) == len(group & cells[a, b])
                maximum = max(maximum, sum(terms[i][r] for i, r in PAIRS))
            budget += maximum
        for end in range(1, 17):
            group = set(order[:end])
            end0, used = end, []
            while end0:
                h = end0 & -end0
                end0 -= h
                used.append(intervals[end0, h])
            for a, b in PAIRS:
                tests += 1
                count = len(group & cells[a, b])
                assert sum(density(t, a, b) for t in used) == count
                low = sum(density(t, a, b, width=1) for t in used)
                assert 0 <= count - low <= budget
                tight += int(count - low == budget > 0)
                if low:
                    assert all(group & cells[a, i] for i in BITS) or all(
                        group & cells[i, b] for i in BITS)
    return tests, tight


if __name__ == "__main__":
    pos = [(Q(1, 4), [x for x in range(4) if (x >> j & 1) == v])
           for j, v in PAIRS]
    neg = [(Q(1, 4), [0]), (Q(1, 8), [1]), (Q(1, 8), [2]),
           (Q(1, 4), [0, 1]), (Q(1, 4), [0, 2])]
    print("iteration tests, scaled cases, surviving prefixes with scaled points")
    print("positive", orders(4, pos, 2, True))
    print("negative", orders(3, neg, 300, False))
    totals = [dyadic(sorted(TABLES, key=lambda t: (a * t[0] + b * t[1]) % 17))
              for a in range(1, 5) for b in range(1, 5)]
    print("prefix counts, positive tight bounds", tuple(map(sum, zip(*totals))))
