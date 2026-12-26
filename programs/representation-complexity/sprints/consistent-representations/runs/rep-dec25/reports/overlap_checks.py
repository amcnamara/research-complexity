"""Small exact tests for quadratic mixtures and overlapping parity constraints."""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from random import Random


def coordinates(basis):
    result = {0: 0}
    for i, column in enumerate(basis):
        result.update({v ^ column: j + (1 << i) for v, j in result.items()})
    return result


def check(columns, m, rng):
    n = len(columns)
    counts = Counter(columns)
    basis = []
    for v in sorted(counts, key=lambda u: (-counts[u], u)):
        if v not in coordinates(basis):
            basis.append(v)
    if len(basis) < m:
        return None
    rank_map = coordinates(basis)
    sizes = [counts[v] for v in basis]
    weights = [
        prod(counts[v] for v in subset)
        for subset in combinations(counts, m)
        if len(coordinates(subset)) == 2**m
    ]
    assert prod(sizes) == max(weights)
    assert sum(weights) == sum(
        len(coordinates(subset)) == 2**m for subset in combinations(columns, m)
    )
    rows = [[rank_map[v] >> i & 1 for v in columns] for i in range(m)]
    for i, row in enumerate(rows):
        assert sizes[i] <= sum(row) <= 2 ** (m - 1) * sizes[i]
        assert all(not b or counts[v] <= sizes[i] for v, b in zip(columns, row))

    # Exact integer exponent after subtracting a single common constant.
    edges = [(i, j, rng.choice([-2, -1, 1, 2])) for i, j in combinations(range(n), 2)]
    fields = [rng.randrange(-3, 4) for _ in columns]
    fibers, cells = {}, defaultdict(list)
    for x in product((0, 1), repeat=n):
        c = 0
        for v, b in zip(columns, x):
            if b:
                c ^= v
        z = tuple(sum(a*b for a, b in zip(x, row)) for row in rows)
        assert sum((k % 2) << i for i, k in enumerate(z)) == rank_map[c]
        assert fibers.setdefault(z, c) == c
        e = sum(a*b for a, b in zip(fields, x))
        e += sum(a*x[i]*x[j] for i, j, a in edges)
        cells[c].append(e)
    assert len(cells) == 2**m
    assert all(len(values) == 2 ** (n - m) for values in cells.values())
    minimum = min(map(min, cells.values()))
    total = sum(1 << (e - minimum) for values in cells.values() for e in values)
    bound = 2 ** (n - sum(sizes)) * prod(comb(s, s//2) for s in sizes)
    tests = 0
    for values in cells.values():
        atoms = [1 << (e - minimum) for e in values]
        outside = total - sum(atoms)
        for t in set(atoms):
            assert sum(min(a, t) for a in atoms) - outside <= t * bound
            tests += 1
    return tests


def check_profiles():
    for m in (3, 4):
        labels = [
            s for s in range(1 << m)
            for _ in range(3 ** (m - s.bit_count()))
        ]
        half = len(labels) // 2
        assert 2 * half == 4**m
        pairs = Counter(tuple(sorted(pair)) for pair in zip(labels[:half], labels[half:]))
        assert all(x != y for x, y in pairs)
        recovered = Counter()
        for (x, y), mass in pairs.items():
            recovered.update({x: mass, y: mass})
        assert recovered == Counter(labels)
        print(m, "blocks,", len(labels), "entries,", len(pairs), "pairs")


def main():
    check_profiles()
    rng = Random(60558)
    cases = clips = 0
    for m in range(1, 4):
        for n in range(m, 7):
            for columns in combinations_with_replacement(range(2**m), n):
                result = check(columns, m, rng)
                if result is not None:
                    cases += 1
                    clips += result
    # Independent arithmetic check of the paired-cut recurrence, empty blocks included.
    central = [comb(n, n//2) for n in range(101)]
    for n, b in enumerate(central):
        assert b*b == sum(comb(n, j)*central[j]*central[n-j] for j in range(0, n+1, 2))
    print(cases, "full rank multisets,", clips, "cell breakpoints, 101 cut identities")


if __name__ == "__main__":
    main()
