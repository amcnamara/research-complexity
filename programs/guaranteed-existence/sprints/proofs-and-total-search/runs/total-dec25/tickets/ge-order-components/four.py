"""Exact replay of the two-bin cover on one representative of every orbit."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def components_at_most_four(out):
    reach = [row | {i} for i, row in enumerate(out)]
    for i in range(len(out)):
        for row in reach:
            if i in row:
                row.update(reach[i])
    return all(sum(i in reach[v] for v in row) <= 4 for i, row in enumerate(reach))


def cover(out):
    n = len(out)
    base = penalty = 0
    for tri in combinations(range(n), 3):
        a, b, c = tri
        if not ((b in out[a]) == (c in out[b]) == (a in out[c])):
            continue
        ext = set(range(n)).difference(tri)
        base += sum(ext <= out[i] for i in tri)
        for colors in product(range(3), repeat=n - 3):
            red, blue = ({x for x, y in zip(sorted(ext), colors) if y == color}
                         for color in (1, 2))
            r, s = (sum(group <= out[i] for i in tri) for group in (red, blue))
            if r == 3 or s == 3:
                continue
            used = len(red) + len(blue)
            denominator = (n - 2) * comb(n - 3, used) * 2 ** used
            penalty += Fraction(r * s, denominator)
    return Fraction(base, 3), penalty


def test(n):
    vertices = range(n)
    bits = {pair: 1 << i for i, pair in enumerate(combinations(vertices, 2))}
    unseen = set(range(1 << len(bits)))
    bounded = larger = orbits = 0
    while unseen:
        x = min(unseen)
        edges = [(i, j) if x & b else (j, i) for (i, j), b in bits.items()]
        orbit = {sum(bits.get((p[i], p[j]), 0) for i, j in edges)
                 for p in permutations(vertices)}
        assert orbit <= unseen
        unseen -= orbit
        out = [{j for i, j in edges if i == v} for v in vertices]
        if any(len(row) == n - 1 for row in out):
            continue
        orbits += 1
        base, penalty = cover(out)
        assert base + 243 * penalty >= 1
        if components_at_most_four(out):
            assert base == 1 and penalty == 0
            bounded += len(orbit)
        else:
            larger += len(orbit)
    assert bounded + larger == (1 << comb(n, 2)) - n * (1 << comb(n-1, 2))
    print(n, orbits, bounded, larger)


if __name__ == '__main__':
    print("labels, minimum-free orbits, labeled bounded, labeled larger")
    for size in range(3, 7):
        test(size)
