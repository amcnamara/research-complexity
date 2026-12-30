"""Exact corner and support checks for grid.md, with a moving negative word."""
from itertools import product

P, R, Q = 3, 2, 2
M = P * Q + 1
cells = list(product(range(R), range(Q)))
arrays = list(product(range(1, P + 1), repeat=len(cells)))
bits = list(product((0, 1), repeat=P + Q))
categories = list(range(R + P))


def score(array, l, x):
    u, y = x[:P], x[P:]
    s = sum(u)
    penalty = M * sum((1 - u[a]) * u[b] for b in range(P) for a in range(b))
    if l < R:
        tags = array[l * Q:(l + 1) * Q]
        a = [sum(max(0, t - tag) for tag in tags) for t in range(P + 1)]
        return (sum((s - tag) * v for tag, v in zip(tags, y))
                - sum((b - c) * v for b, c, v in zip(a[1:], a, u)) - penalty)
    t = l - R + 1
    return (s - t) * sum(y) - penalty - M * sum(b != (a < t) for a, b in enumerate(u))


def wins(array, l, x):
    u, y = x[:P], x[P:]
    if l >= R:
        return all(v == (a <= l - R) for a, v in enumerate(u))
    s = sum(u)
    return (list(u) == sorted(u, reverse=True)
            and all(s == k or b == (s > k)
                    for k, b in zip(array[l * Q:(l + 1) * Q], y)))


def main():
    table = {}
    for a, i, x in product(arrays, categories, bits):
        price = score(a, i, x)
        assert price <= 0 and (price == 0) == wins(a, i, x)
        table[a, i, x] = price

    # Use a quarter-size copy of the displayed hull as the negative summand.
    # Integral singles identify the target word in every translated column.
    # Choose one negative word per array at prefix one in ordinary category 0.
    def translate(a):
        return (1, 0, 0) + tuple(int(k == 1) for k in a[:Q])

    tests = moved = quads = 0
    signatures = set()
    for a in arrays:
        v = translate(a)
        assert table[a, 0, v] == 0
        witnesses = set()
        for (i, j), t in zip(cells, a):
            d = R + t - 1
            for x in bits:
                if sum(x[:P]) != t or x[P + j] or table[a, i, x]:
                    continue
                x1 = x[:P + j] + (1,) + x[P + j + 1:]
                quad = [(i, x1), (i, x), (d, x1), (d, x)]
                assert all(table[a, row, col] == 0 for row, col in quad)
                quads += 1
                witnesses.update(quad)
                for b in arrays:
                    # Slack multiplied by four. The translate need not win at b.
                    offset = -table[b, 0, v]
                    z = [offset - 4 * table[b, row, col] for row, col in quad]
                    assert min(z) >= 0
                    assert z[0] - z[1] - z[2] + z[3] == 4 * (b[i * Q + j] - t)
                    tests += 1
                    moved += offset > 0
        # The trivial one-hot column factorization must separate the witnesses.
        for b in arrays:
            if a != b:
                assert any(table[b, row, col] < 0 for row, col in witnesses)
        signatures.add(frozenset(witnesses))
    assert len(signatures) == len(arrays)
    print("scores, arrays, tied rectangles, comparisons, translated losses",
          len(table), len(signatures), quads, tests, moved)


if __name__ == "__main__":
    main()
