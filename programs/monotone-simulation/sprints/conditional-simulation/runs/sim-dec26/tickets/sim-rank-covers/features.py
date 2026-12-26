"""Stress the incidence assignment, independently of asymptotic prefix density."""

from itertools import combinations, product


def supports(bits):
    return [set(t) for size in (1, 2) for t in combinations(bits, size)]


def run():
    core, fresh = {0, 1, 2}, {3, 4, 5}
    orders = swaps = overlaps = 0
    # Interleave three fresh supports and three core supports, allowing repeats.
    # A fresh support immediately precedes each possible loss at equal weight.
    for up in product(supports(fresh), repeat=3):
        for down in product(supports(core), repeat=3):
            orders += 1
            match = {e: [] for e in core}
            load = [0] * len(up)
            for j, support in enumerate(down):
                for e in sorted(support):
                    i = next(i for i in range(j + 1)
                             if load[i] < 2 and i not in match[e])
                    load[i] += 1
                    match[e].append(i)
            for e, gains in match.items():
                y = set().union(*(up[i] for i in gains))
                assert len(gains) == len(set(gains))
                if len(y) < sum(len(up[i]) for i in gains):
                    overlaps += 1
                # Worst case over nonconstant monotone functions on each support.
                # A touched core support could lose its whole weight. A fully
                # added fresh support gains its weight however it is defined.
                loss = sum(3 - j for j, a in enumerate(down) if e in a)
                gain = sum(3 - i for i, a in enumerate(up) if a <= y)
                assert gain >= loss
                swaps += 1
    # Reusing the same gain within an edge would invalidate the comparison.
    terms = [{0, 1}, {0, 2}, {3, 4}]
    x, z = core, (core - {0}) | fresh
    assert sum(t <= x for t in terms) == 2
    assert sum(t <= z for t in terms) == 1
    return orders, swaps, overlaps


if __name__ == "__main__":
    print("orders, swaps, overlapping gains", run())
