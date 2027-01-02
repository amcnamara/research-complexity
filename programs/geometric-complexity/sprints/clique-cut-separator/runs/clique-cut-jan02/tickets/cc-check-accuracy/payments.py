"""Exhaust small raw lists with exact integers. Only the tests fix tiny fields."""
from collections import Counter
from functools import reduce
from operator import xor


def mult(x, y, b):
    """Product in the binary polynomial basis, for b = 1, 2, 3 or 4."""
    mod = (0, 3, 7, 11, 19)[b]
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x <<= 1
        if x >> b:
            x ^= mod
    return z


def labels(n, b, t):
    power = 1
    for i in range(n):
        if i and i % b == 0:
            power = mult(power, t, b)
        yield mult(1 << (i % b), power, b)


def parity(mask, x):
    return (mask & x).bit_count() % 2


def bill(n, b):
    """Each gate is keyed by its two disjoint leaf masks. Count all output uses."""
    q = 1 << b
    use = Counter()
    for t in range(q):
        labels_t = list(labels(n, b, t))
        gates = {}

        def join(left, right):
            assert left & right == 0
            if not left or not right:
                return left | right
            # Empty branches can make distinct functionals use the same gate.
            prior = gates.setdefault(left | right, (left, right))
            assert prior == (left, right)
            return left | right

        def split(groups):
            if len(groups) == 1:
                return [(groups[0], 0)]
            half = len(groups) // 2
            left = split(groups[:half])
            right = split(groups[half:])
            return [(join(a, pair[c]), join(d, pair[1-c]))
                    for c in (0, 1) for (a, d), pair in zip(left, right)]

        groups = [0] * q
        for i, label in enumerate(labels_t):
            groups[label] = join(groups[label], 1 << i)
        roots = split(groups)
        assert len(gates) <= n + 2*q*b
        counts = Counter()
        for ell, (a, d) in enumerate(roots):
            assert d == sum(1 << i for i, label in enumerate(labels_t)
                            if parity(ell, label))
            assert a ^ d == (1 << n)-1 and a & d == 0
            counts.update([a, d])
        for mask, (a, d) in reversed(gates.items()):
            count = counts.pop(mask, 0)
            use[a, d] += count
            counts[a] += count
            counts[d] += count
        assert all(counts[1 << i] == q for i in range(n))
    return +use


def location(n, x):
    tail, radii = 0, []
    for i in reversed(range(n)):
        radius = (1 << (n-i-1)) + tail
        assert 1 <= radius <= (1 << n)
        radii.append(radius)
        tail = radius if x >> i & 1 else -radius
    return (tail + (1 << n) - 1) // 2, radii[::-1]


def experiment(n, b):
    words = range(1 << n)
    q = 1 << b
    gates = bill(n, b)
    prices = (1, 3, 1 << 257)  # shift is 1 / price
    pos, radius = zip(*(location(n, x) for x in words))
    assert sorted(pos) == list(words)
    lost = [0] * len(words)
    for t in range(q):
        v = list(labels(n, b, t))
        for diff in words[1:]:
            if diff.bit_count() % 2:
                continue
            p = reduce(xor, (v[i] for i in range(n) if diff >> i & 1))
            lost[diff] += (p == 0)
    assert max(lost) <= (n-1)//b

    widths = []
    for den in prices:
        # Evaluate actual outer products in units 1 / (den * q^2).
        total = [[0]*len(words) for _ in words]
        width = 0

        def product(weight, f, g):
            nonlocal width
            rows = [f(x) for x in words]
            cols = [g(y) for y in words]
            assert min(weight, *rows, *cols) >= 0
            if weight and any(rows) and any(cols):
                width += 1
                for x, value in enumerate(rows):
                    if value:
                        for y, cost in enumerate(cols):
                            total[x][y] += weight * value * cost

        for i in range(n):
            for orient in (0, 1):
                def row(x):
                    return int((x >> i & 1) == orient)

                def col(y):
                    return 1-row(y)

                product(den*q*q, lambda x: row(x)*(radius[x][i]-1),
                        lambda y: col(y)*radius[y][i])
                product(den*q*q, row, lambda y: col(y)*(radius[y][i]-1))
                product((den-1)*q*q, row, col)
        for (a, d), count in gates.items():
            def color(x):
                return 2*parity(a, x) + parity(d, x)

            for c in range(4):
                product(2*count, lambda x: int(color(x) == c),
                        lambda y: int(color(y) == 3-c))
        assert width <= 6*n + 4*q*(n + 2*q*b)
        widths.append(width)
        for x in words:
            for y in words:
                if x == y:
                    assert total[x][y] == 0
                    continue
                ideal = ((pos[x]-pos[y])**2 * den - 1) * q*q
                assert total[x][y] - ideal == q * lost[x ^ y]
    return len(prices)*len(words)**2, max(widths), max(lost)


if __name__ == "__main__":
    trials = [experiment(n, b) for n in range(1, 7) for b in range(1, 5)]
    print("ordered readings", sum(x for x, _, _ in trials),
          "max width", max(u for _, u, _ in trials),
          "max missed evaluations", max(h for _, _, h in trials))
