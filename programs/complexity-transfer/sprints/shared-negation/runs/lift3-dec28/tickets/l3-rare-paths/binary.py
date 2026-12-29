"""Common row cubes at every connected slope on two finite graphs."""
from collections import Counter
from itertools import combinations, permutations


def xor_all(xs):
    total = 0
    for x in xs:
        total ^= x
    return total


def check(n):
    edges = list(combinations(range(n), 2))
    m = len(edges)
    unit = [(1 << u) | (1 << v) for u, v in edges]
    boundary = [xor_all(b for i, b in enumerate(unit) if x >> i & 1)
                for x in range(1 << m)]
    connected = {}
    for slope in range(1 << m):
        seen = 1
        tree = 0
        while True:
            i = next((i for i, b in enumerate(unit) if slope >> i & 1
                      and (b & seen).bit_count() == 1), None)
            if i is None:
                break
            tree |= 1 << i
            seen |= unit[i]
        if seen == (1 << n)-1:
            connected[slope] = tree
    trials = changes = 0
    parents = Counter()
    for slope, tree in connected.items():
        solve = {b: x for x, b in enumerate(boundary) if not (x & ~tree)}
        assert len(solve) == 1 << (n-1)
        free = [x for x in range(1 << m) if not x & tree]
        for i in range(m):
            if not slope >> i & 1:
                parents[slope | (1 << i)] += 1
        offsets = range(1 << m) if n == 4 else (0, 329, 1023)
        for offset in offsets:
            root = (slope + offset) % n
            error = 1 << root
            charge = 1
            target = charge ^ error ^ boundary[offset]
            rows = [x | solve[target ^ boundary[x & slope]] for x in free]
            assert len(set(rows)) == 1 << (m-n+1)
            assert all(charge ^ boundary[offset ^ (x & slope)] == error for x in rows)
            for i, (u, v) in enumerate(edges):
                if tree >> i & 1:
                    continue
                new_offset = offset ^ solve[error ^ (1 << u)]
                new_slope = slope ^ (1 << i)
                assert new_slope in connected
                outside = ~((1 << u) | (1 << v) | error)
                # Raw local truth tables outside these three vertices agree
                # for every possible word, by their slopes and constants.
                assert not ((boundary[new_offset] ^ boundary[offset]) & outside)
                assert not (unit[i] & outside)
                changes += 1
                for x in rows:
                    bad = charge ^ boundary[new_offset ^ (x & new_slope)]
                    assert bad == 1 << (v if x >> i & 1 else u)
                    trials += 1
    for slope in connected:
        assert parents[slope] == sum((slope ^ (1 << i)) in connected
                                     for i in range(m) if slope >> i & 1)
    print(n, "vertices", len(connected), "connected slopes", changes, "moves", trials, "rows")


def swaps():
    checks = 0
    for q in (4, 6):
        for values in combinations(range(q), q//2):
            for a, b in permutations(range(q), 2):
                other = next(c for c in range(q) if c not in (a, b)
                             and (b in values) != (c in values))
                changed = set(values) ^ {b, other}
                assert len(changed) == q//2 and (a in changed) == (a in values)
                assert (b in changed) != (b in values)
                checks += 1
    print("balanced swaps", checks)


if __name__ == "__main__":
    check(4)
    check(5)
    swaps()
