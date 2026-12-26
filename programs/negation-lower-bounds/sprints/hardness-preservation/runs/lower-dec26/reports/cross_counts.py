"""Finite incidence, random-role, sign and coupling checks. Run with Python 3."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, prod


def incidences():
    trials = failed_single_restorations = 0
    for d in range(1, 7):
        # Edges are indexed by position. For d=1 the two positions
        # are different even though the endpoints agree.
        edges = [(j, (j+1) % (2*d)) for j in range(2*d)]
        for seed in range(2*d):
            path = [(seed+j) % (2*d) for j in range(1, 2*d)]
            lost = {seed, *path[1::2]}
            gained = set(path[::2])
            count = lambda group: Counter(v for j in group for v in edges[j])
            assert count(lost) == count(gained) and not lost & gained
            # The toy monotone function requires every originally lost bit.
            y = gained.copy()
            failed_single_restorations += not lost <= (y | {seed})
            for j in [seed, *path[1::2]]:
                y.add(j)
            assert lost <= y and len(y) > len(gained)
            trials += 1
    return trials, failed_single_restorations


def marks():
    lengths = (2, 4, 6)
    cycles = []
    start = 0
    for size in lengths:
        cycles.append(set(range(start, start+size)))
        start += size
    n = start + 3
    c = 3
    misses = 0
    orders = 0
    for selection in combinations(range(n), c):
        chosen = set(selection)
        good = [cycle for cycle in cycles if len(cycle & chosen) == 1]
        misses += c - len(good)
        orders += 1
    expected = sum(Fraction(d * comb(n-d, c-1), comb(n, c)) for d in lengths)
    assert orders == comb(n, c)
    assert Fraction(misses, orders) == c - expected
    # Independent bit slots, including the parallel-edge cycle.
    patterns = [tuple(j % 2 for j in range(d-1)) for d in lengths]
    law = Counter()
    for draws in product((0, 1), repeat=sum(map(len, patterns))):
        pos, success = 0, []
        for pattern in patterns:
            end = pos + len(pattern)
            success.append(draws[pos:end] == pattern)
            pos = end
        law[tuple(success)] += 1
    for outcome in product((False, True), repeat=3):
        assert law[outcome] == prod(1 if ok else 2**(d-1)-1
                                    for ok, d in zip(outcome, lengths))
    return orders, sum(law.values()), str(Fraction(misses, orders))


def refills():
    laws = 0
    for m in range(2, 8):
        space = set(range(m))
        for s in range(m):
            eligible = space - set(range(s))
            dist = {(): Fraction(1)}
            for size in range(1, min(m-s, 4)+1):
                updated = defaultdict(Fraction)
                for prefix, mass in dist.items():
                    available = eligible - set(prefix)
                    for shadow in space:
                        choices = {shadow} if shadow in available else available
                        for x in choices:
                            updated[prefix + (x,)] += mass / (m*len(choices))
                dist = updated
                targets = set(permutations(eligible, size))
                assert set(dist) == targets
                assert set(dist.values()) == {Fraction(1, len(targets))}
                laws += 1
    return laws


if __name__ == "__main__":
    print("cycle anchors and failed one-point restorations", *incidences())
    print("markings, signs, mean misses", *marks())
    print("ordered refill laws", refills())
