"""Deterministic checks of the original and reassigned splits in (23)."""

from itertools import combinations, product
from math import comb


def check_splits(m, p, n, width, reserve_size):
    assert 1 + n * width + reserve_size <= m
    group = (1 << width) - 1
    reserve = ((1 << reserve_size) - 1) << (1 + n * width)
    full = (1 << n) - 1
    raw, local, moved, new_local, patterns, outside = [], [], [], [], [], []
    for positions in combinations(range(m), p):
        word = sum(1 << i for i in positions)
        y = word & 1
        bits = sum(1 << j for j in range(n) if word >> (1 + width * j) & group)
        trigger = full if word & reserve else 0
        raw.append(full if y else bits)
        local.append(trigger & ~bits)
        moved.append(full if y else 0)
        new_local.append(trigger | bits)
        patterns.append(bits)
        outside.append(y)
        assert raw[-1] | local[-1] == moved[-1] | new_local[-1]
    universe = range(len(raw))
    assert len(universe) == comb(m, p)
    accept = {i for i in universe if raw[i] | local[i] == full}

    def covered(r, tests, mask):
        passing = [i for i in universe if mask & r[i] == mask]
        implied = full
        for i in passing:
            implied &= r[i]
        found = {i for i in passing if implied | tests[i] == full}
        assert found <= accept
        return implied, found

    sets = []
    for mask in range(full + 1):
        implied, hits = covered(raw, local, mask)
        for i in hits:
            assert outside[i] or patterns[i] == implied
        sets.append(hits)
    assert set.union(*sets) == accept
    after = [covered(moved, new_local, mask)[1] for mask in (0, 1)]
    assert after[0] | after[1] == accept
    before = max(len(a | b) for a, b in product(sets, repeat=2))
    print("weight", p, "of", m, "accepted", len(accept), "of", len(universe),
          "old identifiers", len(sets), "best pair", before,
          "after reassignment", len(after[0] | after[1]))
    return before, len(accept)


if __name__ == "__main__":
    for case in [(12, 4, 3, 2, 2), (16, 4, 5, 2, 3), (19, 5, 6, 2, 4)]:
        before, total = check_splits(*case)
    assert 2 * before < total
