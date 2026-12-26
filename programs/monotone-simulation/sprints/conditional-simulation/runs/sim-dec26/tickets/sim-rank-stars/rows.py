"""Finite controls for row order, two exposures and a misleading degree test."""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, factorial


def order_control():
    # All monotone Boolean maps on four coordinates. Sums of two include
    # every monotone map into {0,1,2}, by its two nested upper cuts.
    bits = [1, 2, 4, 8]
    top = 15
    arcs = [(s, s | i) for s in range(top) for i in bits if not s & i]
    mono = []
    for mask in range(1 << 16):
        b = tuple((mask >> i) & 1 for i in range(16))
        if all(b[x] <= b[y] for x, y in arcs):
            mono.append(b)
    assert len(mono) == 168
    values = set()
    tested = decreases = compensated = 0
    for left, right in combinations_with_replacement(mono, 2):
        f = tuple(x + y for x, y in zip(left, right))
        values.add(f)
        order = sorted(bits, key=lambda i: f[top ^ i])
        for old in range(1, top):
            first = next(j for j, z in enumerate(order) if not old & z)
            count = 0
            for e in bits:
                if not old & e:
                    continue
                new = top ^ e
                tested += 1
                if f[new] < f[old]:
                    assert order.index(e) < first
                    count += 1
                    decreases += 1
                elif left[new] < left[old] or right[new] < right[old]:
                    compensated += 1
            assert count <= first
    assert decreases and compensated
    print("truth tables, distinct sums, trials, losses, compensated drops",
          len(mono), len(values), tested, decreases, compensated)


def uniformity():
    # Fix one core center at v=9, h=5. Its other eight labels contain
    # four core neighbors. Three of four outsiders occur by the end.
    other = set(range(8))
    by_final = defaultdict(Counter)
    by_core_final = defaultdict(Counter)
    for core in combinations(range(8), 4):
        for perm in permutations(other.difference(core)):
            outsiders = frozenset(perm[:3])
            row = frozenset(core) | outsiders
            batch = frozenset(perm[1:3])
            by_final[row][outsiders] += 1
            by_core_final[core, row][batch] += 1
    for row, dist in by_final.items():
        assert len(dist) == comb(7, 3)
        assert set(dist.values()) == {factorial(3)}
        assert all(s <= row for s in dist)
    for (core, row), dist in by_core_final.items():
        assert len(dist) == comb(3, 2)
        assert set(dist.values()) == {factorial(2)}
        assert all(s <= row.difference(core) for s in dist)
    print("permutations, first exposures, second exposures",
          sum(d.total() for d in by_final.values()), len(by_final), len(by_core_final))


def cutoffs():
    # Neighbors 0,1,2 become 1,2,3. The full degree ties. One subset
    # indicator and a weighted indicator each drop, a third rises.
    old, new = {0, 1, 2}, {1, 2, 3}

    def inner(s):
        return (int(len(s & {0, 1}) >= 2),
                int(3 * (0 in s) + len(s & {1, 2, 3}) >= 4),
                int(len(s & {1, 2, 3}) >= 3))

    assert len(old) == len(new)
    assert inner(old) == (1, 1, 0) and inner(new) == (0, 0, 1)
    assert sum(inner(old)) > sum(inner(new))
    assert sum(inner(old)[:2]) == 2 * inner(new)[2]
    print("same degree, indicators before and after", inner(old), inner(new))


if __name__ == "__main__":
    order_control()
    uniformity()
    cutoffs()
