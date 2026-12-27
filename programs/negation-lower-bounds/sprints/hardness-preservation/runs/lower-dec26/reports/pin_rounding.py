"""Independent finite check of lb-share-many/integer.md (5)-(6).

Count labelled zero sets explicitly. Test the signed rounding pass at one
fixed total with all possible graph splits up to a cap. This checks column
arithmetic, not tree realizability, shadow margins or circuit complexity.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import prod, comb


def columns(capacities):
    labels = [i for i, count in enumerate(capacities) for _ in range(count)]
    width = 1 + len(labels)
    counts = defaultdict(lambda: [0] * width)
    for word in product((0, 1), repeat=len(labels)):
        z = tuple(sum(x for x, label in zip(word, labels) if label == i)
                  for i in range(len(capacities)))
        counts[z][0] += 1
        for e, value in enumerate(word, 1):
            counts[z][e] += value
    for z, row in counts.items():
        mass = prod(comb(n, k) for n, k in zip(capacities, z))
        assert row[0] == mass
        for e, i in enumerate(labels, 1):
            assert row[e] * capacities[i] == z[i] * mass
    return counts


def check_pass(capacities, rows, limit, first_two, stats):
    order = sorted((z for z in rows if sum(z) <= limit), key=sum, reverse=True)
    dim, size = len(capacities), sum(capacities)
    zero = (0,) * dim
    unit = [tuple(int(i == j) for j in range(dim)) for i in range(dim)]

    def observe(values):
        return [sum(x * rows[z][i] for z, x in values.items())
                for i in range(size + 1)]

    # Force integral targets by compensating the high splits in the last
    # columns. A constant integer shift leaves arbitrary signs of transfers.
    values = {z: Fraction((t + 1) * (-1)**t, 2 * t + 3)
              for t, z in enumerate(order) if sum(z) >= 2}
    initial = observe(values)
    for i, u in enumerate(unit):
        values[u] = -initial[1 + sum(capacities[:i])]
    values[zero] = -observe(values)[0]
    shift = 2**(size + 2)
    values = {z: x + shift for z, x in values.items()}
    target = observe(values)
    assert all(y.denominator == 1 for y in target)
    before = values.copy()
    for z in order:
        if sum(z) < 2:
            continue
        positions = [i for i, count in enumerate(z) for _ in range(count)]
        i, j = positions[:2] if first_two else (positions[0], positions[-1])
        stats["same class" if i == j else "distinct classes"] += 1
        part = values[z] % 1
        values[z] -= part
        for removed, sign in [((i,), 1), ((j,), 1), ((i, j), -1)]:
            y = tuple(k - removed.count(a) for a, k in enumerate(z))
            values[y] += sign * part * rows[z][0] / rows[y][0]
    assert all(x.denominator == 1 for x in values.values())
    assert observe(values) == target
    assert max(abs(values[z] - before[z]) for z in order) <= (
        1 + 2 * size**2 * (dim + dim * (dim + 1) // 2))
    stats["passes"] += 1
    stats["labelled observations"] += len(target)


def main():
    stats = Counter()
    for dim in range(1, 4):
        for capacities in product(range(1, 4), repeat=dim):
            rows = columns(capacities)
            stats["partitions"] += 1
            for limit in range(1, sum(capacities) + 1):
                for first_two in (False, True):
                    check_pass(capacities, rows, limit, first_two, stats)
    # In two singleton classes the signed square preserves both single
    # incidences. The joint incidence sees the missing corner.
    delta = {(1, 1): -1, (1, 0): 1, (0, 1): 1, (0, 0): -1}
    assert sum(delta.values()) == 0
    assert all(sum(z[i] * x for z, x in delta.items()) == 0 for i in (0, 1))
    assert sum(a * b * x for (a, b), x in delta.items()) == -1
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
