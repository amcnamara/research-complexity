"""Exact author checks of (2) through (6). Standard library, no numeric tolerances."""
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, lcm, prod


def alpha(r):
    nodes = range(1, 2 * r, 2)
    return {b: prod(Fraction(-d, b - d) for d in nodes if d != b)
            / Fraction((-1)**b * comb(2 * r, b)) for b in nodes}


def kraw(c, w, k):
    return sum((-1)**i * comb(w, i) * comb(c - w, k - i)
               for i in range(k + 1))


def character(x, y):
    return (-1)**((x & y).bit_count() % 2)


def layers():
    count = 0
    for r in (1, 2, 3, 4, 5, 8, 9, 16, 24, 32, 48):
        weights = alpha(r)
        for w in range(r + 1, 3 * r):
            value = sum(a * kraw(4 * r, w, 2 * b) for b, a in weights.items())
            assert value == 1
            count += 1
        # Outside the common band the formula is not an identity on all characters.
        assert sum(a * comb(4 * r, 2 * b) for b, a in weights.items()) != 1
    print("exact middle-layer checks", count)


def block_control():
    # Two independent 2-bit blocks. Keep all four first-block indicators
    # and three second-block indicators. Apply the dense invertible I + 11^T.
    rows = []
    for x, y in product(range(4), repeat=2):
        row = [int(x == i) for i in range(4)] + [int(y == i) for i in range(3)]
        rows.append(row)
    assert sum(map(sum, rows)) == 7 * 4
    assert all(sum(bool(t + sum(row)) for t in row) == 7 for row in rows)
    print("scalar block totals on 16 words", 32, 28, 112)


def small_common_set():
    good = [row for row in product(range(16), repeat=4)
            if all((x ^ y).bit_count() == 2 for x in row[:2] for y in row[2:])]
    assert len(good) == 2688
    print("toy common rows, n=2 and c=4", len(good), "of", 16**4)


def bits(word, c, j):
    return (word >> (j * c)) & ((1 << c) - 1)


@cache
def tag(h, c):
    # Row index is 2p+q. The upper triangular bilinear form uses i<j.
    x0, x1, y0, y1 = (bits(h, c, k) for k in range(4))
    def entry(x, y):
        return sum(((x >> i) & 1) * (y >> (i + 1)).bit_count()
                   for i in range(c)) % 2
    return sum(entry(x, y) << (2 * p + q)
               for p, x in enumerate((x0, x1)) for q, y in enumerate((y0, y1)))


def rectangle(r):
    # A four-row invertible restriction of Omega for two rows in each input array.
    # Exhaust all inputs and all matrix units, skipping zero dictionary entries.
    c = 4 * r
    weights = alpha(r)
    scale = lcm(*(a.denominator for a in weights.values()))
    low = (1 << (2 * r)) - 1
    pair = (low, low ^ 2 ^ (1 << (2 * r)))
    omega = [(y << (2 * c)) | (z << (3 * c)) for y, z in product(pair, repeat=2)]
    cols = [(1 ^ i) | ((1 ^ j) << c) | (2 * i << (2 * c)) | (2 * j << (3 * c))
            for i, j in product(range(2), repeat=2)]
    minor = [[character(w, s) for w in omega] for s in cols]
    for s in range(4):
        for t in range(4):
            assert sum(a*b for a, b in zip(minor[s], minor[t])) == 4 * (s == t)
    # Keep coefficients of all nonzero contributions to (5), independent of z.
    by_h = {}
    for i in range(4):
        p, q = divmod(i, 2)
        for a in range(1 << c):
            if a.bit_count() % 4 != 2:
                continue
            shift = (a << (p * c)) | (a << ((2 + q) * c))
            assert tag(shift, c) == 1 << i
            coeff = int(scale * weights[a.bit_count() // 2])
            for s_idx, s in enumerate(cols):
                by_h.setdefault(s ^ shift, []).append((i * 4 + s_idx, shift, coeff))
    signs = [tag(s, c) for s in cols]
    omitted_tag_failures = 0
    for z in range(16):
        transformed = [[0] * 16 for _ in omega]
        for h, entries in by_h.items():
            sh = tag(h, c)
            # Choose a single y for this h, by evaluating the linear polar form
            # on the coordinate basis. Its choice is independent of data and outputs.
            y = sum((character(z, sh ^ tag(h ^ (1 << k), c) ^ tag(1 << k, c)) < 0) << k
                    for k in range(4 * c))
            for unit, shift, coeff in entries:
                value = character(z, sh) * character(y, shift) * coeff
                for row, w in zip(transformed, omega):
                    row[unit] += character(w, h) * value
        for out in range(4):
            for unit in range(16):
                i, s = divmod(unit, 4)
                before = sum(row[unit] * a for row, a in zip(transformed, minor[out]))
                expected = 4 * scale * (s == out) * character(z, 1 << i)
                assert before * character(z, signs[out]) == expected
                omitted_tag_failures += before != expected
    assert omitted_tag_failures
    print("c, slots with contributions, checked coefficients, missing-tag errors",
          c, len(by_h), 16 * 16 * 4, omitted_tag_failures)


if __name__ == "__main__":
    block_control()
    layers()
    small_common_set()
    rectangle(1)
    rectangle(2)
