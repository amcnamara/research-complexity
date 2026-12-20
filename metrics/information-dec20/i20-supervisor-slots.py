"""Finite test of the single shuffle in i20-mix-support, independent of later folds."""
from collections import Counter
from itertools import permutations, product


def probes(words, slots, axes):
    # Sample indices without replacement, allowing repeated padding values.
    return Counter(tuple(labels[slot][j] for slot, j in zip(slots, axes))
                   for labels in permutations(words, max(slots) + 1))


def main():
    # Two parity bits times a loose six-cycle. No 2x2 rectangle on the last two sites.
    pools = [[], []]
    for a, b, x, direction in product(range(2), range(2), range(3), range(2)):
        pools[a ^ b ^ direction].append((a, b, x, (x + direction) % 3))
    assert set(pools[0]).isdisjoint(pools[1])
    both = set(pools[0] + pools[1])
    assert len(both) == 24
    assert all(len({y for a, b, x, y in both if x in pair}) == 3
               for pair in permutations(range(3), 2))
    for w in pools:
        w.extend([(0, 0, 0, 0)] * 4)
    count = 0
    for slots in [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 1, 2)]:
        for axes in product(range(4), repeat=3):
            c, d = (probes(w, slots, axes) for w in pools)
            assert c == d
            count += 1
    # Full-word indicators differ. Treating repeated slots as separate draws also fails.
    assert probes(pools[0], (0,) * 4, range(4)) != probes(pools[1], (0,) * 4, range(4))
    assert probes(pools[0], (0, 0), (0, 0))[(0, 1)] == 0
    assert probes(pools[0], (0, 1), (0, 0))[(0, 1)] == 60
    print(count, "three-probe tables matched, fourth-order and repeated-slot controls passed")


if __name__ == "__main__":
    main()


def restriction():
    from collections import defaultdict
    from fractions import Fraction as F
    # Six-cycle probabilities 2/9 on diagonal, 1/9 on directed neighbors.
    # First two doublings unrestricted. Last one requires matching signed margins.
    support = [(i, (i + d) % 3) for i in range(3) for d in range(2)]
    groups = defaultdict(Counter)
    for square in product(support, repeat=4):
        signs = (1, -1, -1, 1)
        key = tuple(sum(s * (word[j] == v) for s, word in zip(signs, square))
                    for j, v in product(range(2), range(3)))
        count = sum(s * (a == b) for s, (a, b) in zip(signs, square))
        weight = 2 ** sum(a == b for a, b in square)
        groups[key][count] += weight
    law, kept = Counter(), F(0)
    for counts in groups.values():
        mass = sum(counts.values())
        kept += F(mass ** 2, 9 ** 8)
        for i, a in counts.items():
            row = F(0)
            for j, b in counts.items():
                prob = F(a * b, mass * 9 ** 4)
                row += prob
                law[i - j] += prob
            assert row == F(a, 9 ** 4)
    assert sum(law.values()) == 1 and law[3] == law[-3] > 0 and law[0] > 0
    assert set(law) == {0, -3, 3}
    assert kept < 1
    print(len(groups), "classes, signed contrast law", sorted(law.items()), "raw retained", kept)


restriction()
