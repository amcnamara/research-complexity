"""Integer tests of signed pair projections and the mass calculation."""

from itertools import combinations, product
from math import comb, lcm


def check(n):
    edges = list(combinations(range(n), 2))
    d = comb(n, 2)
    # All quantities are even under global sign reversal.
    words = [(1, *s) for s in product((-1, 1), repeat=n - 1)]
    count = len(words)
    pair = [tuple(s[a] * s[b] for a, b in edges) for s in words]

    # Orthogonal projection subtracting the mean on each group of
    # edges with the same smaller endpoint. Clear the denominators.
    groups = [[k for k, (a, _) in enumerate(edges) if a == i] for i in range(n - 1)]
    scale = lcm(*map(len, groups))

    def projected(v):
        out = list(v)
        for group in groups:
            offset = sum(v[k] for k in group) * (scale // len(group))
            for k in group:
                out[k] = scale * v[k] - offset
        return out

    trace_sum = 0
    cuts = [tuple(int(x == -1) for x in p) for p in pair]
    for p in pair:
        v = projected(p)
        trace_sum += sum(x * x for x in v)
        assert projected(v) == [scale * x for x in v]
        # A uniformly random split is represented by its sign pairs.
        avg = [0] * d
        for cut in cuts:
            image = projected([a * b for a, b in zip(p, cut)])
            for k, val in enumerate(image):
                avg[k] += val
        assert [2 * x for x in avg] == [count * x for x in v]
    assert trace_sum == count * (d - len(groups)) * scale**2

    rows = 0
    for sigma, direction in zip(words, pair):
        base = [sum(a * b for a, b in zip(sigma, s)) ** 2 for s in words]
        assert min(base) == n % 2
        z = [sum(a * b for a, b in zip(direction, p)) for p in pair]
        assert [2 * a + n for a in z] == base
        assert sum(a**3 for a in base) <= 15 * n**3 * count
        for shift in (0, n):
            h = [a - n % 2 + shift for a in base]
            assert min(h) >= 0 and sum(h) == (n - n % 2 + shift) * count
            # The one-payment test of the limitation in the note.
            assert [sum(g * p[k] for g, p in zip(h, pair)) for k in range(d)] == [
                2 * count * x for x in direction
            ]
            assert sum(g * a for g, a in zip(h, z)) == 2 * d * count
            assert sum(g * a**2 for g, a in zip(h, z)) <= 16 * n**3 * count
            # Test the normalized mass conclusion on truncated payments.
            for threshold in set(z):
                y = [g if a >= threshold else 0 for g, a in zip(h, z)]
                if 2 * sum(g * a for g, a in zip(y, z)) >= n**2 * count:
                    assert 64 * sum(y) >= count * n
            rows += 1
    print("labels, split checks, shifted rows:", n, count**2, rows)


if __name__ == "__main__":
    for size in range(5, 9):
        check(size)
