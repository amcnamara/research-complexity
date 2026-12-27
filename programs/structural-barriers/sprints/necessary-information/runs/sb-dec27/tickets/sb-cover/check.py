"""Finite checks for the excluded-position example, using only the standard library."""

from collections import Counter
from itertools import combinations, product


def subsets(items, cap):
    return [frozenset(values) for k in range(cap + 1)
            for values in combinations(items, k)]


def replay():
    # A length-four parity check over four symbols embeds in the stated
    # sixteen-symbol entry alphabet and retains all 64 table labels.
    d, n = 2, 4
    t = 2 * (d + 1)
    positions = range(n)
    tables = [v + (-sum(v) % n,) for v in product(positions, repeat=n - 1)]
    assert len(tables) == len(set(tables)) == n ** (d + 1)
    allowed = subsets(positions, d)
    choices = subsets(positions, n)[1:]
    large = [row for row in choices if len(row) > d]
    small = [row for row in choices if len(row) <= d]
    witnesses = 0
    for v, w in combinations(tables, 2):
        agree = frozenset(i for i in positions if v[i] == w[i])
        assert agree in allowed
        # For reader (u, agree, v), both tables are legal with one and
        # the same supplier. Check each possible large projection.
        for row in large:
            remaining = row - agree
            assert remaining and all(w[i] != v[i] for i in remaining)
            witnesses += 1

    # If the projection is small, these tables admit a collision: sending
    # the restriction to the projection is sufficient inside this cell.
    for row in small:
        images = {tuple(v[i] for i in sorted(row)) for v in tables}
        assert len(images) < len(tables)

    # Check the separate observer code for every legal entry, dropping
    # the common row address on both sides.
    legal = 0
    for s, g, v in product(allowed, tables, tables):
        if v == g or all(v[i] != g[i] for i in positions if i not in s):
            for i in positions:
                if i not in s:
                    assert (v[i] == g[i]) == (v == g)
                    legal += 1

    # The other arm of (1) is tight at the level of supplier partitions.
    counts = Counter(tuple(i // d for i in x)
                     for x in product(positions, repeat=t))
    assert len(counts) == len(tables)
    assert set(counts.values()) == {d**t}

    # Keep repeated color classes with multiplicity, as in Cover.lean.
    paints = (2 * d)**n
    hits = Counter()
    for h in product(range(2 * d), repeat=n):
        for color in range(2 * d):
            left = {i for i in positions if h[i] == color}
            for s in allowed:
                if left.isdisjoint(s):
                    for i in left:
                        hits[i, s] += 1
    assert set(hits) == {(i, s) for i in positions for s in allowed if i not in s}
    assert 2 * min(hits.values()) >= paints
    print(f"{len(tables)} tables, {len(large)} large and {len(small)} small projections")
    print(f"{witnesses} pair witnesses, {legal} legal comparisons")
    print(f"{sum(counts.values())} suppliers, {len(counts)} cells of size {d**t}")
    print(f"{len(hits)} legal incidences per row, minimum coverage "
          f"{2 * min(hits.values())}/{paints}, total weight {4*t*d}")


if __name__ == "__main__":
    replay()
