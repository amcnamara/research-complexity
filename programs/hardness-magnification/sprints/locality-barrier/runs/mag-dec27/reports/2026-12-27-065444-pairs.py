"""Exhaustive two-edge check for the matching used at alignment.

Maps onto two bits and the two translations are enumerated with multiplicity.
An edge (u, v) stands for a complementary pair, with no orientation specified.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def check(m):
    size = 1 << m
    words = range(size)
    all_edges = list(combinations(words, 2))
    disjoint = {e for e in combinations(all_edges, 2)
                if len(set(e[0] + e[1])) == 4}
    singles, doubles = Counter(), Counter()
    total = 0
    for a, b in product(range(1, size), repeat=2):
        if a == b:
            continue
        high = [(x & a).bit_count() % 2 for x in words]
        low = [(x & b).bit_count() % 2 for x in words]
        shifts = [x for x in words if low[x] and not high[x]]
        for d in product(shifts, repeat=2):
            partner = [x ^ d[high[x]] for x in words]
            assert all(partner[x] != x and partner[partner[x]] == x for x in words)
            edges = [(x, partner[x]) for x in words if x < partner[x]]
            singles.update(edges)
            doubles.update(combinations(edges, 2))
            total += 1
    assert set(singles) == set(all_edges)
    assert set(doubles) == disjoint
    assert min(singles.values()) * size >= total
    assert min(doubles.values()) * 4 * size**2 >= total

    # One common translation gives the same difference on both linear rows
    # at every pair. Distinct balanced words can realize all four syndromes.
    col = [x % 4 for x in words]
    for d in range(1, size):
        assert len({col[x] ^ col[x ^ d] for x in words}) == 1
    syndromes = set()
    for support in combinations(words, size // 2):
        value = 0
        for x in support:
            value ^= col[x]
        syndromes.add(value)
        if len(syndromes) == 4:
            break
    assert syndromes == set(range(4))
    print("suffixes, samples, disjoint pairs, min single and double probability",
          size, total, len(disjoint), Fraction(min(singles.values()), total),
          Fraction(min(doubles.values()), total))


if __name__ == "__main__":
    for dimension in (3, 4, 5):
        check(dimension)
