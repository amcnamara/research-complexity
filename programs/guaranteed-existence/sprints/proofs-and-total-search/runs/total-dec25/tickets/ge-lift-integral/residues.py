"""Exact checks for the mod-four coloring and conditional products.

The two stages use short character sums and direct enumeration of assignments.
Counts are integers or fractions, including all complex arithmetic below.
"""

from fractions import Fraction as F
from itertools import product
from math import comb, prod


def residues(matrix, constants, mask, target):
    # Actual number of words and paired words in a prescribed class.
    hit = []
    n = len(matrix)
    for x in range(1 << n):
        hit.append(
            all(
                (
                    constants[i]
                    + sum(row[i] for j, row in enumerate(matrix) if (x >> j) & 1)
                )
                % 4
                == target[i]
                for i in range(2)
            )
        )
    return sum(hit), sum(h and hit[x ^ mask] for x, h in enumerate(hit))


def mul(a, b):
    (x, y), (z, t) = a, b
    return (x * z - y * t, x * t + y * z)


def phase(j):
    return [(1, 0), (0, 1), (-1, 0), (0, -1)][j % 4]


def frequency(matrix, constants, mask, target, paired):
    # Use all frequencies, even when the support is too small for asymptotics.
    n = len(matrix)
    sumx = sumy = 0
    survivors = 0
    for u, v in product(
        product(range(4), repeat=2), product(range(4 if paired else 1), repeat=2)
    ):
        theta = phase(sum((u[i] + v[i]) * (constants[i] - target[i]) for i in range(2)))
        for j, row in enumerate(matrix):
            a = sum(x * y for x, y in zip(row, u))
            b = sum(x * y for x, y in zip(row, v))
            left, right = (b, a) if (mask >> j) & 1 else (0, a + b)
            term = tuple(x + y for x, y in zip(phase(left), phase(right)))
            theta = mul(theta, term)
        sumx += theta[0]
        sumy += theta[1]
        survivors += theta == (1 << n, 0)
        if paired and u == v and all(z % 2 == 0 for z in u):
            assert theta == (1 << n, 0)
    assert sumy == 0 and survivors == (4 if paired else 1)
    count = F(sumx, 256 if paired else 16)
    assert count.denominator == 1
    return count


def cubes():
    checked = 0
    for n in (8, 9, 10):
        for s in range(4, n - 3):
            for twist in (0, 1, 2):
                # Each group has an odd coefficient in one block.
                # Even coefficients change the other count without changing parity.
                matrix = [
                    ((1 - 2 * (j % 2)), (j + twist) % 2 * 2)
                    if j < s
                    else (((j + twist + 1) % 2) * 2, 1 - 2 * ((j + twist) % 2))
                    for j in range(n)
                ]
                # Flip two active signs of each parity. Use both ends.
                mask = 3 | (3 << (n - 2))
                c = (3, twist)
                for target in product((0, 2), repeat=2):
                    m, p = residues(matrix, c, mask, target)
                    assert m == frequency(matrix, c, mask, target, False)
                    assert p == frequency(matrix, c, mask, target, True)
                    assert abs(m - F(1 << n, 16)) ** 2 <= F(
                        1 << (2 * n), 1 << min(s, n - s)
                    )
                    assert abs(p - F(1 << n, 64)) ** 2 <= F(1 << (2 * n), 4)
                    checked += 1
    return checked


def B(n):
    return comb(n, n // 2)


def true_rectangles():
    # A pair of shifted central layers. Compare the actual row and column
    # sets of the disagreement relation with the sharp budgets on each side.
    checks = 0
    for n in range(2, 8):
        s = n // 2
        u = (1 << s) - 1
        shift = (u << n) | u
        C = [x for x in range(1 << n) if x.bit_count() % 2 == 0]

        def slice_hit(x):
            z = x ^ shift
            return (z >> n).bit_count() == s and (z % (1 << n)).bit_count() == s

        hits = {x << n | y for x in C for y in C if slice_hit(x << n | y)}
        assert len(hits) == B(n) ** 2
        for g, h in product(C, repeat=2):
            mask = (g << n) | h
            A = [x for x in hits if (x ^ mask) in hits]
            first = {x & mask for x in A}
            second = {x & ~mask for x in A}
            sizes = (g.bit_count(), h.bit_count())
            assert len(first) == prod(B(k) for k in sizes)
            assert len(second) == prod(B(n - k) for k in sizes)
            assert len(A) == len(first) * len(second)
            checks += 1
    return checks


def prices():
    d = F(4, 225)
    H = F(9, 16)
    assert d * H == F(1, 100)
    assert (F(2, 9) - 2 * d) / 4 == F(7, 150)
    assert F(1, 250) < H * (1 - d) * d / 2 == F(221, 45000)
    for j in range(2, 51):
        xi = F(1, j)
        d = F(4, 225) * (1 - xi)
        a = [F(1, 3) + d, F(1, 3), F(1, 9)]
        p = F(2, 9) - 2 * d
        assert d + sum(a) + p == 1
        assert H * (1 - d + sum(a)) == 1
        assert 0 < 9 * d < 1
        assert [9 * z for z in a] == [3 + 9 * d, 3, 1]
    return 49


if __name__ == "__main__":
    print("Mod-four tests", cubes())
    print("Exact true rectangles", true_rectangles())
    print("Probability and coefficient checks", prices())
