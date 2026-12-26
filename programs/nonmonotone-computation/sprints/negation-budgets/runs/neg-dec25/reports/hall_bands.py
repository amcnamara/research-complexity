"""Check the structural inequalities in the alignment note. No search for matchings."""

from itertools import product


def support(words):
    result = 0
    for w in words:
        result |= w
    return result


def check_shapes(n):
    full = (1 << n) - 1
    high = (n + 1) // 2
    cuts = nonisolated = rectangles = 0
    for row in product(range(1 << n), repeat=n):
        weight = sum(x.bit_count() for x in row)
        col = tuple(sum(1 << i for i, x in enumerate(row) if x >> j & 1)
                    for j in range(n))
        for shore in (row, col):
            low = sum(x.bit_count() < high for x in shore)
            assert n * low <= 2 * (n * n - weight)
        paired = 0
        if all(row) and all(col):
            nonisolated += 1
            for i, x in enumerate(row):
                if x.bit_count() == 1 and col[x.bit_length() - 1] == 1 << i:
                    paired |= 1 << i
            assert n - paired.bit_count() <= 3 * (weight - n)
        # Tabulate the neighbor count identity and the smaller rectangle side.
        neighbors = [0]
        for s in range(1, 1 << n):
            bit = s & -s
            neighbors.append(neighbors[s - bit] | row[bit.bit_length() - 1])
            if paired:
                assert neighbors[s].bit_count() == (
                    neighbors[s & ~paired].bit_count() + (s & paired).bit_count())
                cuts += 1
            b = full ^ neighbors[s]
            if s.bit_count() + b.bit_count() <= n:
                continue
            rectangles += 1
            if 2 * s.bit_count() <= n + 1:
                assert all(x.bit_count() < high for i, x in enumerate(row) if s >> i & 1)
            else:
                assert all(x.bit_count() < high for j, x in enumerate(col) if b >> j & 1)
    print(n, "per shore,", nonisolated, "no isolates,", cuts,
          "nonempty cuts with pairs,", rectangles, "deficient rectangles")


def check_intervals(n):
    d = (n - 1) ** 2
    checked = 0
    for a in range(n * n + 1):
        for b in range(a, n * n + 1):
            m = min((b - a) // 3, max(0, b - n) // 2, (n * n - a) // n)
            if m:
                fixed = max(a, n - m)
                assert n - m <= fixed <= n * (n - m)
                assert a <= fixed <= fixed + 3 * m <= b
                checked += 1
            if b <= d:
                r = min((b - a) // 3, (d - a) // (n - 1))
                assert 0 <= r < n
                assert a <= (n - r - 1) * (n - 1)
                assert a + 3 * r <= b
                checked += 1
    return checked


if __name__ == "__main__":
    # A pair of opposite stars attains the factor three on the sparse side.
    assert (1, 1, 6).count(1) == 2 and support((1, 1, 6)) == 7
    # All rows are high, but the last two columns have only one neighbor.
    example = [15] * 5 + [63]
    assert min(x.bit_count() for x in example) >= 3
    assert sum(bool(x & 48) for x in example) == 1
    for side in range(1, 5):
        check_shapes(side)
    print(sum(check_intervals(n) for n in range(2, 26)), "interval bounds")
