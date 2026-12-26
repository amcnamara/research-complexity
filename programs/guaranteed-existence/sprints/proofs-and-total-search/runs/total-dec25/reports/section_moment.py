"""Exact checks of the section calculation in the third audit (Python 3)."""

from fractions import Fraction as F
from itertools import product

Z = F(3, 2)


def one_pair(pattern):
    """Count live sections by raw width, testing both possible raw values."""
    counts = [0, 0]
    for free, pinned in product(range(2), repeat=2):
        hits = []
        for raw in range(2):
            pair = [pinned, pinned]
            pair[free] = raw ^ pinned
            if all(x is None or x == bit for x, bit in zip(pattern, pair)):
                hits.append(raw)
        if hits:
            counts[2 - len(hits)] += 1
    return tuple(F(c, 4) for c in counts)


def check_pairs():
    for pattern in product((None, 0, 1), repeat=2):
        c, v = one_pair(pattern)
        expected = [(1, 0), (F(1, 4), F(1, 2)), (0, F(1, 2))]
        assert (c, v) == expected[2 - pattern.count(None)]
        assert c + Z * v <= 1
    # One complete source pair, two further tests of the first bit.
    # A shared choice of free coordinate and independent fair pins.
    total = F(0)
    for free, a, b, c in product(range(2), repeat=4):
        if a == 0 and (free == 0 or (b, c) == (0, 0)):
            total += Z ** (3 if free == 0 else 1)
    assert total / 16 == F(15, 16)
    # One more first-bit test suffices to exceed one.
    total = F(0)
    for free, a, b, c, d in product(range(2), repeat=5):
        if a == 0 and (free == 0 or (b, c, d) == (0, 0, 0)):
            total += Z ** (4 if free == 0 else 1)
    assert total / 32 == F(21, 16) > 1
    print("9 pair patterns, shared choice gives", total / 32)


def check_truncation():
    checks = 0
    for n in (32, 33, 48):
        Q = 2 * n // 3
        lam = 2 + F(3, n)
        assert lam ** Q <= 3 * 2 ** Q
        for doubles in range(9):
            dist = [F(0)] * doubles + [F(1, 2) ** doubles]
            for singles in range(41):
                bad, small = sum(dist), F(0)
                for q in range(Q + 1):
                    p = dist[q] if q < len(dist) else 0
                    bad -= p
                    small += lam ** q * p
                    assert bad <= Z ** (-q - 1)
                    assert small <= 3 * F(4, 3) ** q
                    checks += 1
                dist = [x / 4 + y / 2 for x, y in
                        zip(dist + [F(0)], [F(0)] + dist)]
    print(checks, "truncated distributions checked")


if __name__ == "__main__":
    check_pairs()
    check_truncation()
