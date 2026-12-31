"""Exact checks of the ordered payment proof on small finite instances.

Each duration is in quarter-units. The finite tests check stated identities and
the interval certificates by enumeration. There are no optimization solvers.
"""

from fractions import Fraction
from itertools import combinations, permutations, product


def trace_test():
    # Two labels, two controls and one payload bit.
    words = list(product(range(2), range(4), range(2)))
    prices = list(product(range(2), range(4)))
    hit = {}
    for e in prices:
        h, s = e
        hit[e] = {c for c in words if (((c[1] >> h) & 1) == c[2] != ((s >> c[0]) & 1))}
        assert len(hit[e]) == len(words) // 4
    count = 0
    for order in permutations(prices):
        live, mass = set(words), 0
        for u, e in enumerate(order, 1):
            live.intersection_update(hit[e])
            if not live:
                break
            labels = len({c[0] for c in live})
            controls = len({r[0] for r in order[:u]})
            assert len(live) <= labels * (1 << (2 - controls))
            assert u <= controls * (1 << (2 - labels))
            mass += len(live)
        # The mask expectation divides by four and there are eight words per label.
        assert mass <= 8 * 4 * 8
        count += 1
    return count


def interval_test():
    # A complete audit with two columns, three prices, including initial fees.
    endpoints = list(combinations(range(4), 2))
    disjoint = []
    for n in range(4):
        for family in combinations(endpoints, n):
            if all(j <= k for (_, j), (k, _) in zip(family, family[1:])):
                disjoint.append(family)
    count = strips = 0
    for a in product((0, 1, 4), repeat=6):
        # A zero denotes a target zero. A positive entry is the payment there.
        f = [(0, 0), a[0:2], a[2:4], a[4:6]]
        w = {(u, v): max((f[v][j] for j in range(2) if f[u][j] == 0), default=0)
             for u, v in endpoints}
        # Verify all packing bounds against every integral certificate up to 12.
        weights = {sum(w[e] for e in family) for family in disjoint}
        feasible = set()
        for fees in product(range(5), repeat=3):
            budget = (0, fees[0], sum(fees[:2]), sum(fees))
            if any(budget[v] - budget[u] < w[u, v] for u, v in endpoints):
                continue
            assert all(value <= budget[-1] for value in weights)
            feasible.add(budget[-1])
            for j in range(2):
                previous = set()
                for v in range(1, 4):
                    lower = max(budget[u] for u in range(v + 1) if not f[u][j])
                    current = set(range(lower + 1, budget[v] + 1))
                    assert len(current) >= f[v][j]
                    assert f[v][j] or not current
                    assert {t for t in current if t <= budget[v - 1]} <= previous
                    previous = current
                    strips += 1
        assert min(feasible) in weights
        count += 1
    return count, strips


def crossed_test():
    count = 0
    for end, start, slack, excess in product((1, 2, 7), (1, 2, 8), (1, 3), (0, 1)):
        if start < end:
            continue
        for scale in (Fraction(1, 10**100), Fraction(1), Fraction(10**100)):
            f = scale * Fraction(slack, 32)
            w = (end / scale) * f
            cross = (start / scale) * f
            gap = cross + excess
            assert 0 < w <= cross <= gap
            for left in (0, Fraction(1, 3), 1):
                shares = [left * gap, (1 - left) * gap]
                debits = [w * d / gap for d in shares]
                assert sum(debits) == w and all(x <= y for x, y in zip(debits, shares))
                count += 1
    return count


def antichain_test():
    count = 0
    for p in range(2, 10):
        masks = [set(s) for s in combinations(range(p), p // 2)]
        for start, end in permutations(masks, 2):
            j = min(start - end)
            assert j in start and j not in end
            # With the two target bits equal to one the cost is 1-s_j.
            assert (1 - int(j in start), 1 - int(j in end)) == (0, 1)
            count += 1
    return count


if __name__ == "__main__":
    print("nested histories", trace_test())
    print("payment arrays and level checks", *interval_test())
    print("rescaled crossed payments", crossed_test())
    print("ordered mask pairs", antichain_test())
