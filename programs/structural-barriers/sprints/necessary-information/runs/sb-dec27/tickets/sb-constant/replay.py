"""Finite checks for the restricted-map chain, using only Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import product


def bit(x, i):
    return (x >> i) & 1


def dot(x, y):
    return (x & y).bit_count() % 2


# Scalar entries, two slots and three row/column labels.
SLOTS, LABELS = range(2), range(3)
VECTORS = range(64)


def unit(u, i):
    return 1 << (3 * u + i)


def normal(u, g):
    return sum(unit(u, i) for i in LABELS if i != g)


def domain(u, g):
    return [z for z in VECTORS if not dot(z, normal(u, g))]


def probes():
    # All maps on H at u=0, g=0. Removing coordinate 1, determined
    # by coordinate 2, identifies H with the five free input bits.
    inputs = domain(0, 0)
    reduced = [(z & 1) | ((z >> 2) << 1) for z in inputs]
    assert sorted(reduced) == list(range(32))
    rejected = [sum(dot(a, y) for a in range(8)) for y in range(8)]
    counts = Counter()
    for a, b, c in product(range(32), repeat=3):
        # Each triple specifies the three difference functionals.
        bad = sum(rejected[dot(x, a) + 2 * dot(x, b) + 4 * dot(x, c)]
                  for x in reduced)
        passing = 64 * 8 - bad  # All ambient vectors outside H pass.
        if a == b == c == 0:
            assert passing == 512
        else:
            counts[Fraction(passing, 512)] += 1
    assert sum(counts.values()) == 2**15 - 1
    assert max(counts) == Fraction(7, 8)
    assert max(counts)**9 < Fraction(1, 3) < max(counts)**8
    print("False maps by one-probe escape, nine-probe worst",
          {str(rate): num for rate, num in sorted(counts.items())},
          max(counts)**9)


def split():
    # One arbitrary column. Unchanged columns do not contribute to
    # differences. Include both repeated and distinct sampled labels.
    checks = 0
    for queries in product(LABELS, repeat=2):
        normals = [normal(u, queries[u]) for u in SLOTS]
        for j in set(LABELS) - set(queries):
            encoded = set()
            for col in VECTORS:
                t = tuple(dot(col, unit(v, j)) for v in SLOTS)
                residual = col ^ (t[0] * normals[0]) ^ (t[1] * normals[1])
                assert all(not dot(residual, unit(v, j)) for v in SLOTS)
                encoded.add((residual, t))
                for x in product(range(2), repeat=2):
                    new = residual ^ (x[0] * normals[0]) ^ (x[1] * normals[1])
                    assert tuple(dot(new, unit(v, j)) for v in SLOTS) == x
                    if t == x:
                        assert col == new
                    for u, g in enumerate(queries):
                        if x[1-u] != t[1-u]:
                            continue
                        for z in domain(u, g):
                            assert dot(col, z) == dot(new, z)
                            checks += 1
            assert len(encoded) == 64
            assert len({r for r, _ in encoded}) == 16
    print("Slot invariance comparisons", checks)


def maxima():
    # Adverse control, not the coloring of the existence lemma.
    # Every individual score has exactly zero gap for this color.
    pairs = list(product(range(4), repeat=2))
    sign = [1 if (x ^ y) & 1 else -1 for x, y in pairs]
    assert sum(sign) == 0
    scores = []
    for a, b in product(range(16), repeat=2):
        score = [bit(a, y) + bit(b, x) for x, y in pairs]
        assert sum(s * t for s, t in zip(sign, score)) == 0
        scores.append(score)
    worst = max(abs(sum(s * max(x, y) for s, x, y in zip(sign, f, g)))
                for f, g in product(scores, repeat=2))
    # Eight points of either color and a two-slot mean.
    gap = Fraction(worst, 16)
    assert gap == Fraction(1, 2)
    print("Menus tested, single-message gap, maximum gap", len(scores)**2, 0, gap)


def swap_first(table, i):
    return table if bit(table, 0) == bit(table, i) else table ^ 1 ^ (1 << i)


def control():
    # Use five positions, three selected. Include every false gate
    # output (the claimed color can be arbitrary on a false map).
    n = 5
    masks = range(1 << n)
    count = 0
    for selection, g, table in product(masks, repeat=3):
        if selection.bit_count() != 3:
            continue
        hit = selection & g
        unique = int(hit.bit_count() == 1)
        index = hit.bit_length() - 1 if unique else 0
        for true, color in [(0, 0), (0, 1), (1, unique)]:
            beta = true * color * bit(table, index)
            row = swap_first(table, index)
            assert swap_first(row, index) == table
            for i in range(n):
                if not bit(hit, i):
                    continue
                f = true * color * bit(table, i)
                col = swap_first(table, i)
                assert swap_first(col, i) == table
                assert f == beta == true * color * bit(col, 0) == true * color * bit(row, 0)
                count += 1
    print("Legal tests of the exact message and both relabellings", count)


def constants():
    # Check a nonvacuous finite scale, bounding e by 3 and ln(2) by 1.
    n = 2**24
    p, q, s, k = n // 2**16, n // 2**21, n // 4096, n**2
    t = s // 16
    assert p == t and Fraction(24 * q, s) == Fraction(3, 64)
    # In the color union bound, 2^(6N)/4 >= 2 k 2^N.
    assert 6 * n - 2 >= 1 + 48 + n
    # The replacement and concentration error terms are each <= 1/1024.
    assert n >= 10 and 2 * n * 4096 - n >= 10
    delta_bound = Fraction(2, 1024) + Fraction(1, 64)
    lower = Fraction(1, 5) - delta_bound
    upper = Fraction(7, 64) + Fraction(3, 16)**t
    assert lower > upper
    print("Finite scale N, p, q, lower, upper below", n, p, q, lower, "1/8")
    assert upper < Fraction(1, 8)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    probes()
    split()
    maxima()
    control()
    constants()
