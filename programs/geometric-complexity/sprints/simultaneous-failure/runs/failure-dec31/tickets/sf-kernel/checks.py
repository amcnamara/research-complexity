"""Exact checks of the lower-bound identities. No LP routines or search for lifts."""
from fractions import Fraction as F
from itertools import combinations, product


def test_split():
    """Check the two incidence marginals and the off-measurement slack identity."""
    count = 0
    for n in range(2, 8):
        edges = list(combinations(range(n), 2))
        for seed in range(9):
            # A fixed arbitrary nonnegative list of measured slacks.
            h = {(i, j): F((i + 4 * j + seed) % 7, 3) for i, j in edges}
            cap = 2 * n
            share = {e: h[e] / cap for e in edges}
            unused = [1 - sum(share[e] for e in edges if i in e) for i in range(n)]
            assert min(unused) >= 0
            for shift in range(5):
                # The first orientation pays for the low endpoint at positive price.
                mix = [F((i * seed + shift) % 5, 4) for i in range(n)]
                weights = [(1 - t, t) for t in mix]
                for prices in (
                    [0] * n,
                    [(-1) ** i * (i + 1) for i in range(n)],
                    [F((seed + i + shift) % 7 - 3, 5) for i in range(n)],
                ):
                    fees = [(max(v, 0), max(-v, 0)) for v in prices]
                    expected = sum(fees[i][a] * weights[i][a]
                                   for i in range(n) for a in (0, 1))
                    actual = sum(unused[i] * fees[i][a] * weights[i][a]
                                 for i in range(n) for a in (0, 1))
                    for i, j in edges:
                        measured = 0
                        for a, b in product(range(2), repeat=2):
                            mass = share[i, j] * weights[i][a] * weights[j][b]
                            actual += mass * (fees[i][a] + fees[j][b])
                            measured += mass * cap
                        assert measured == h[i, j]
                    assert expected == actual
                    count += 1
    return count


def test_exchange():
    """Arbitrary joint masses, including non-product representatives."""
    count = 0
    for p, q, r, s in product((F(0), F(1, 3), F(2), F(11, 5)), repeat=4):
        for left, other, common in product((-3, 0, 2), (-4, 0, 7), (0, 13)):
            a, b = max(left, 0), max(-left, 0)
            c, d = max(other, 0), max(-other, 0)
            old = (p * (a + c) + q * (a + d) + r * (b + c) + s * (b + d)
                   + common * (p + q + r + s))
            low = (p + r) * (a + c + common) + (q + s) * (a + d + common)
            high = (p + r) * (b + c + common) + (q + s) * (b + d + common)
            assert low == old + (r + s) * left
            assert high == old - (p + q) * left
            count += 1
    return count


def test_panels():
    """Every ordered row pair and every differing data index in small panels."""
    count = 0
    for n in range(3, 10):
        # The selector is the last label. Other labels may be absent in both rows.
        for first in range(1, 1 << (n - 1)):
            for second in range(1, 1 << (n - 1)):
                mask = first & ~second
                while mask:
                    mask &= mask - 1
                    # First contains the distinguishing label. Second misses it.
                    downward = n + 1 - (1 + first.bit_count())
                    upward = 1 + second.bit_count()
                    assert min(downward, upward) >= 1
                    # At the singleton: the pair readout is 1, the scores are 0,-1.
                    cap, price, demand = 13, 13 * 17, 17
                    for numerator in (0, 2, 3):
                        lo = F(numerator, 3 * cap)
                        hi = F(1, cap) - lo
                        assert price * (lo * downward + hi * upward) - 1 >= demand - 1
                    count += 1
    return count


if __name__ == "__main__":
    print("split checks", test_split())
    print("exchange checks", test_exchange())
    print("ordered differences", test_panels())
