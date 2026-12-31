"""Exact combinatorics of the triangle cover and the geometric colour control."""
from itertools import combinations, permutations
from math import comb


def covers(n):
    pairs = list(combinations(range(n), 2))
    triangles = [sum(1 << pairs.index(e) for e in combinations(t, 2))
                 for t in combinations(range(n), 3)]
    k = n // 2
    count = 0
    for mask in range(1 << len(pairs)):
        if mask.bit_count() > k * (k - 1) or not all(mask & t for t in triangles):
            continue
        assert mask.bit_count() == k * (k - 1)
        # Classes must be equal and complete, up to swapping.
        group = {0} | {b for i, (a, b) in enumerate(pairs) if a == 0 and mask >> i & 1}
        assert len(group) == k
        assert all(bool(mask >> i & 1) == ((a in group) == (b in group))
                   for i, (a, b) in enumerate(pairs))
        count += 1
    assert count == comb(n, k) // 2
    return count


def orders(n):
    # Test all strict score orders, even those not attained by a price.
    def part(x):
        return x >= n // 2

    lines = {(a, b) for a, b in combinations(range(n), 2) if part(a) == part(b)}

    def colour(order):
        inversions = sum(order.index(a) > order.index(b) for a, b in lines)
        return part(order[0]) ^ (inversions % 2)

    seen = set()
    for o in permutations(range(n)):
        swapped = (o[1], o[0], *o[2:])
        assert colour(o) != colour(swapped)
        for a, b in combinations(o[1:], 2):
            if part(a) == part(b):
                seen.add(tuple(sorted((a, b))))
    assert seen == lines
    return len(lines)


if __name__ == "__main__":
    for size in (4, 6):
        print("vertices, minimum covers:", size, covers(size))
    for size in (4, 6, 8):
        print("vertices, within-class directions:", size, orders(size))
