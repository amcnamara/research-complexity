"""Exact rank certificate for the fixed six-bit binary matching example."""

from math import gcd


def sides():
    # Fixed permutations. Each integer denotes a nonzero word, low bit first.
    left = (50, 34, 60, 27, 15, 38, 17, 32, 52, 23, 19, 20, 55, 58, 41,
            2, 51, 21, 13, 31, 35, 46, 14, 48, 49, 7, 10, 37, 42, 61, 26,
            57, 5, 53, 59, 8, 4, 16, 47, 43, 28, 29, 11, 25, 3, 45, 62,
            36, 54, 6, 39, 63, 33, 22, 1, 44, 56, 12, 9, 18, 24, 40, 30)
    right = (42, 15, 21, 30, 47, 43, 53, 59, 11, 7, 16, 25, 31, 50, 14,
             28, 44, 36, 56, 48, 29, 17, 20, 40, 63, 41, 23, 46, 51, 19, 24,
             34, 39, 18, 4, 3, 12, 10, 61, 62, 45, 26, 5, 27, 57, 52, 32,
             37, 54, 33, 2, 35, 9, 6, 1, 22, 60, 55, 58, 13, 38, 49, 8)
    return left, right


def bits(x):
    return tuple((x >> i) & 1 for i in range(6))


def edge(a, b):
    return bits(a) + tuple(-v for v in bits(b)) + (-1,)


def extend(rows, v):
    # Fraction-free echelon form. Each stored row has its own first nonzero column.
    for i, w in rows:
        if v[i]:
            x, y = w[i], v[i]
            v = tuple(x * a - y * b for a, b in zip(v, w, strict=True))
    common = gcd(*v)
    if not common:
        return rows
    j = next(i for i, a in enumerate(v) if a)
    return sorted(rows + [(j, tuple(x // common for x in v))])


def count(pairs, rows, i=0):
    # Every continuation of an already spanning prefix spans.
    if len(rows) == 13:
        return 1 << (len(pairs) - i)
    if i == len(pairs):
        return 0
    return sum(count(pairs, extend(rows, v), i + 1) for v in pairs[i])


def check():
    left, right = sides()
    assert set(left) == set(right) == set(range(1, 64))
    # The cycle alternates A_i, B_i, A_(i+1), in cyclic index order.
    for side in ("A", "B"):
        for start in range(3):
            pairs = []
            for i in range(start, 63, 3):
                same = edge(left[i], right[i])
                other = (edge(left[i], right[i - 1]) if side == "A"
                         else edge(left[(i + 1) % 63], right[i]))
                pairs.append((same, other))
            total = count(pairs, [])
            print(side, start, total)
            assert total == 2**21


if __name__ == "__main__":
    check()
