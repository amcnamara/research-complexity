"""Exact sign traces for the published precision folds on prescribed segments.

Only tests fixed geometric fixtures. Each integer price list has one common
scale. The extra comparison with zero does not update the next block.
"""
from itertools import combinations, product
from math import comb


def trace(a, b, j):
    signs = 0

    def record(gap):
        nonlocal signs
        assert gap
        signs = (signs << 1) + (gap > 0)

    record(a)
    record(b)
    a, b = abs(a), abs(b)
    for _ in range(j + 1):
        for power in reversed(range(j)):
            a -= b << power
            record(a)
            a = abs(a)
        record(2 * a - b)
        c = min(a, b - a)
        record(c)
        a, b = b, c
    return signs


def check_segments():
    total = 0
    for j, i, l, sign in product((3, 4, 7, 16, 32), range(1, 8), range(1, 8), (-1, 1)):
        scale = 1 << (j + 18)
        # Two different points on one side of each exact ratio.
        assert trace(i * scale + 4 * sign, l * scale, j) == trace(
            i * scale + sign, l * scale, j)
        total += 1
    return total


def fixture(k, precision):
    n = 1 + k * (k + 1) // 2
    j = precision + (n - 1).bit_length() + 1
    r = max(1, k // 3)
    scale = 1 << (20 + j + 8 + 6 * k)
    tau = scale >> (20 + j)
    step = tau >> 4
    # Write the linear prices and one endpoint displacement separately.
    pairs = list(combinations(range(k), 2))
    signs = [-1 if i < r else 1 for i in range(k)]
    z = [tau * (1 if i < r else 2) + (tau >> (8 + 6 * i)) for i in range(k)]
    w, move = [2 * scale], [-step]
    for i in range(k):
        degree = (0 < i < r) + (i + 1 < r)
        w.append((2 * (i == 0) - 3 * degree - 1) * scale - signs[i] * z[i])
        move.append(0)
    for i, l in pairs:
        adjacent = l < r and l == i + 1
        w.append((6 * adjacent - 2 * signs[i] * signs[l]) * scale
                 - signs[i] * z[l] - signs[l] * z[i])
        move.append(step if l < r and not adjacent else 0)
    loss = (1 + comb(r - 1, 2)) * step
    assert len(w) == n and max(map(abs, w)) < 8 * scale
    assert (loss << (precision + 40)) > 16 * scale

    # Use a fixed layer label and two small positive Hamming tilts.
    label = [int(i < 2 * r) for i in range(k)]
    tilt = [2 * r] + [2 * x - 1 for x in label] + [0] * len(pairs)
    row = [1] + [-x for x in label] + [-label[i] * label[l] for i, l in pairs]
    points = []
    for delta in (0, 1, 64):
        for side in (-1, 0, 1):
            v = [a + side * b + delta * c for a, b, c in zip(w, move, tilt)]
            assert sum(x * y for x, y in zip(row, v)) == -side * loss
            points.append(v)
    count = 0
    for i, l in combinations(range(n), 2):
        for u, v in ((i, l), (l, i)):
            expected = trace(w[u], w[v], j)
            for prices in points:
                assert trace(prices[u], prices[v], j) == expected
                count += 1
    return count


def thin():
    count = 0
    for j in (3, 6, 18, 34):
        for bits in (24, 128, 512):
            scale = 1 << (j + bits)
            w = [2 * scale + 1, 2 * scale, scale + 2, -scale - 1]
            assert w[0] == sum(w[1:]) and w[0] - w[1] == 1
            for a, b in combinations(w, 2):
                trace(a, b, j)
                trace(b, a, j)
                count += 2
    return count


if __name__ == "__main__":
    print("small integral ratio segments", check_segments())
    print("ordered traces on thin two-bit walls", thin())
    print("ordered traces on common segments and tilts",
          sum(fixture(k, p) for k, p in ((2, 0), (3, 9), (4, 32), (6, 0),
                                        (8, 1), (9, 3), (12, 0), (15, 2))))
