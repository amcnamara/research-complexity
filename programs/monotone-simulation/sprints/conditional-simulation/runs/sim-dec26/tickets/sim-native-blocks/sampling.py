"""Exact checks for (7)-(12) on overlapping and unequal parts."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod


def subsets(items):
    for size in range(len(items)+1):
        for subset in combinations(items, size):
            yield frozenset(subset)


def instance(first_halves):
    labels = frozenset(range(8))
    parts = {}
    for j, left in enumerate(first_halves):
        parts[2*j] = frozenset(left)
        parts[2*j+1] = labels - parts[2*j]
    inc = {i: frozenset(b for b in parts if i in parts[b]) for i in labels}
    K = 40
    p = {b: F(len(parts[b]), K) for b in parts}
    weight = lambda S: prod((p[b] for b in S), start=F(1))
    rate = min(map(weight, inc.values()))
    coin = {i: rate / weight(inc[i]) for i in labels}
    masks = {S: weight(S) * prod(1-p[b] for b in parts if b not in S)
             for S in subsets(parts)}
    assert sum(masks.values()) == 1
    # The finite check uses actual cell sizes in place of their asymptotic bounds.
    covers = [frozenset(pair) for pair in ((0, 2), (1, 3), (0, 5), (1, 4))]
    assert all(sum(p[b] for b in pair) <= F(1, 4) for pair in covers)
    supports = [parts[a] | parts[b] for a, b in covers]
    ranks = [(len(S)+1)//2 for S in supports]
    high = [{x for x in subsets(labels) if len(x & S) >= r}
            for S, r in zip(supports, ranks)]
    all_high = set.intersection(*high)
    pivot = {x: {g: {i for i in x if x-{i} not in H}
                 for g, H in enumerate(high)} for x in all_high}
    joint = defaultdict(F)
    solo = defaultdict(F)
    moments = defaultdict(F)
    retained = set()
    projected = set()
    cases = 0
    for chosen, mass in masks.items():
        candidates = frozenset(i for i in labels if inc[i] <= chosen)
        grouped = {b: [g for g, L in enumerate(covers) if L & chosen == {b}]
                   for b in (0, 1) if b in chosen}
        for live in subsets(sorted(candidates)):
            q = mass*prod(coin[i] if i in live else 1-coin[i] for i in candidates)
            if not q:
                continue
            cases += 1
            for b, tests in grouped.items():
                I = live & parts[b]
                moments[b] += q*len(I)**2
                for i, j in product(I, repeat=2):
                    joint[b, i, j] += q
                for g in tests:
                    assert supports[g] & live <= I
                    for i in I:
                        if inc[i] & covers[g] == {b}:
                            solo[b, i, g] += q
                retained.add((I, tuple(tests)))
                projected.add((I, live-I))
    checked = 0
    for b in (0, 1):
        expected = F(0)
        for i, j in product(parts[b], repeat=2):
            if i == j:
                prob = rate/p[b]
            else:
                prob = (rate/p[b])**2 * p[b]/weight(inc[i] & inc[j])
            assert joint[b, i, j] == p[b]*prob
            expected += prob
            checked += 1
        assert moments[b]/p[b] == expected
        for g, L in enumerate(covers):
            for i in parts[b]:
                if L & inc[i] == {b}:
                    assert solo[b, i, g] == rate*prod(1-p[c] for c in L-{b})
                    assert solo[b, i, g] >= 3*rate/4
    # Each assignment from a full high word still gives a pivotal bit in
    # its surviving test. Check the fair first moment inside every fiber.
    edges = fibers = 0
    for I, tests in retained:
        H = {x for x in subsets(labels) if all(x in high[g] for g in tests)}
        for x in all_high:
            for g in tests:
                for i in pivot[x][g] & I:
                    assert x in H and x-{i} not in H
                    edges += 1
        for fixed in subsets(labels-I):
            total = sum(1 for y in subsets(I) if fixed | y in H
                        for i in y if fixed | (y-{i}) not in H)
            assert total**2 <= len(I)*4**len(I)
            fibers += 1
    # Arbitrary deletion certificates in a group plus already exposed
    # bits. A zero certificate for a threshold needs n-r+1 zeros.
    forced = 0
    for I, others in projected:
        for x in all_high:
            for g, S in enumerate(supports):
                for i in pivot[x][g] & I:
                    if len((S-(x-{i}))-others) >= len(S)-ranks[g]+1:
                        assert x | others in all_high
                        assert (x | others) - {i} not in all_high
                        forced += 1
    for size in range(len(parts)+1):
        terms = sum(weight(J) for J in combinations(parts, size))
        assert factorial(size)*terms <= sum(p.values())**size
    assert edges > 0
    assert forced > 0
    return cases, checked, edges, fibers, forced


if __name__ == "__main__":
    checks = [instance(([0, 1, 2, 3], [0, 1, 4, 5], [0, 2, 4, 6])),
              instance(([0, 1, 2, 3, 4], [0, 1, 2, 5], [0, 1, 6])),
              instance(([0, 1, 2], [0, 1, 2], [0, 1, 3, 4, 5]))]
    print("positive outcomes, pair probabilities, pivot survivals, fair fibers, certificates")
    print(tuple(map(sum, zip(*checks))))
