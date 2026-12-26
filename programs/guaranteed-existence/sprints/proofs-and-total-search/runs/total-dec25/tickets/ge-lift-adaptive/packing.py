"""Exact finite controls for partitions, central-slice intersections and moment constants."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def process(total):
    # A finite binary split flow. Simulate its expected leaf counts top down
    # and compare with an independent recursion on partitions.
    def choices(t):
        if t == 1:
            return [(F(1), (1,))]
        return [(F(1, 3), (t,)), (F(1, 2), (t // 2, t - t // 2)), (F(1, 6), (1, t - 1))]

    pending = Counter({total: F(1)})
    leaves = Counter()
    for t in range(total, 0, -1):
        for p, parts in choices(t):
            count = pending[t] * p
            dest = leaves if len(parts) == 1 else pending
            for s in parts:
                dest[s] += count
    laws = {}
    for t in range(1, total + 1):
        ans = Counter()
        for p, parts in choices(t):
            if len(parts) == 1:
                ans[parts] += p
            else:
                x, y = parts
                for a, pa in laws[x].items():
                    for b, pb in laws[y].items():
                        ans[tuple(sorted(a + b))] += p * pa * pb
        laws[t] = ans
    observed = Counter()
    assert sum(laws[total].values()) == 1
    for parts, w in laws[total].items():
        assert sum(parts) == total
        for s in parts:
            observed[s] += w
    assert observed == leaves


def phases(j):
    patterns = list(product((-1, 1), repeat=j))
    peaks = []
    for h in product(range(4), repeat=j):
        exact = all(sum(x * y for x, y in zip(h, v)) % 2 == 0 for v in patterns)
        assert exact == (sum(h) % 2 == 0)
        if exact:
            peaks.append(h)
    assert len(peaks) == 4**j // 2


def central_intersection(n, d):
    assert d % 2 == 0 and 0 <= d <= n
    # Relative to one central orientation, another differs at d sites.
    a = (1 << (n // 2)) - 1
    b = a ^ ((1 << d) - 1)
    assert a.bit_count() % 2 == b.bit_count() % 2 == n // 2 % 2
    size = sum(
        1
        for z in range(2**n)
        if z.bit_count() % 2 == 0
        and (a ^ z).bit_count() == (b ^ z).bit_count() == n // 2
    )
    assert size == comb(d, d // 2) * comb(n - d, (n - d) // 2)


if __name__ == "__main__":
    for t in range(1, 16):
        process(t)
    assert F(5, 3) * F(3, 10) == F(1, 2) and 2 * F(3, 10) > F(1, 2)
    for j in range(1, 7):
        phases(j)
    for n in range(2, 16):
        for d in range(0, n + 1, 2):
            central_intersection(n, d)
    alpha = F(14, 75)
    assert (F(1, 8) - F(2, 100)) / F(9, 16) == alpha
    assert F(1, 300) < F(4, 221) * alpha
    margin = alpha**2 - F(221, 225) * (alpha**2 + alpha / 300)
    assert margin > 0
    print(
        "partition flows through 15, lattice peaks through 6, intersections through 15 passed"
    )
    print("Second-moment contradiction margin", margin)
