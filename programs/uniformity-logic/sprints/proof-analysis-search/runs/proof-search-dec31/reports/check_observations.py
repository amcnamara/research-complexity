"""Two fixed eight-point controls for ObservationSupport.lean.

Point numbers are 1 through 8. Each row lists the cycles of one generator.
The projection has the same six-point and two-point fibers in both tests.
"""

from itertools import combinations, product


POINTS = tuple(range(1, 9))
PROJECTION = (0, 0, 0, 0, 0, 0, 1, 1)


def check(name, cycles, expected):
    # The generator acts on all cycles simultaneously.
    generator = {
        x: y for cycle in cycles for x, y in zip(cycle, cycle[1:] + cycle[:1])
    }
    assert tuple(sorted(generator)) == tuple(sorted(generator.values())) == POINTS
    assert sum(map(len, cycles)) == len(POINTS)
    orbit = {x: cycle for cycle in cycles for x in cycle}

    def invariant(q):
        return all(q[x - 1] == q[generator[x] - 1] for x in POINTS)

    maps = [q for q in product((0, 1), repeat=8) if invariant(q)]
    assert PROJECTION in maps and len(maps) == 8
    comparisons = 0
    for k in range(9):
        allowed = [q for q in maps if sum(q) <= k]
        for x, y in combinations(POINTS, 2):
            split = any(q[x - 1] != q[y - 1] for q in allowed)
            predicted = orbit[x] != orbit[y] and min(len(orbit[x]), len(orbit[y])) <= k
            assert split == predicted, (name, k, x, y)
            comparisons += 1
        first = sum(len(set(q[:6])) > 1 for q in allowed)
        second = sum(q[6] != q[7] for q in allowed)
        assert second == 0
        if k in expected:
            assert (len(allowed), first) == expected[k]
            print(f"{name} k={k}: {len(allowed)} allowed, {first} split the first fiber")
    return comparisons


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    a = check(
        "A", ((1, 2, 3), (4, 5, 6), (7, 8)),
        {0: (1, 0), 2: (2, 0), 3: (4, 2), 8: (8, 4)},
    )
    b = check(
        "B", ((1, 2), (3, 4, 5, 6), (7, 8)),
        {0: (1, 0), 2: (3, 1), 3: (3, 1), 8: (8, 4)},
    )
    assert a == b == 252
    print(f"{a + b} comparisons passed over two actions, nine caps and 28 pairs.")
