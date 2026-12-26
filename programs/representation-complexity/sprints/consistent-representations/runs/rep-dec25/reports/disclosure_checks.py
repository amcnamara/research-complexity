"""Finite controls for the pre-disclosure information bound and cost scales."""

from fractions import Fraction as F
from math import isqrt


def flip_count(table, mask):
    # Number of orientations where a deterministic one-bit transcript changes.
    return sum(((table >> u) ^ (table >> (u ^ mask))) & 1 for u in range(16))


def check_blind_channel():
    # Two groups with two independent swaps each. Conditioning on all swaps
    # and the other group bit leaves two equally likely physical orientations.
    # In bits, the conditional information is the fraction of separated pairs.
    cases = 0
    for table in range(1 << 16):
        singles = [flip_count(table, mask) for mask in [1, 2, 4, 8]]
        assert flip_count(table, 3) <= sum(singles[:2])
        assert flip_count(table, 12) <= sum(singles[2:])
        cases += 1
    # With advance knowledge of a swap, a channel can output the group bit.
    # This bit is independent of the physical orientation under the prior.
    joint = [[0, 0] for _ in range(16)]
    for swaps in range(16):
        for signs in range(4):
            physical = swaps ^ (3 * (signs & 1)) ^ (12 * (signs >> 1))
            response = (physical ^ swaps) & 1
            assert response == (signs & 1)
            joint[physical][response] += 1
    assert all(row == [2, 2] for row in joint)
    return cases


def check_costs():
    # Suppress fixed design constants. Test normalized real cost comparisons
    # including ceilings in the number of repetitions and both threshold cases.
    cases = 0
    for power in [16, 24, 32, 48]:
        n = 1 << power
        for d in [10, 10 * (isqrt(n) // 10), 10 * (n // 40960)]:
            if d > n // 4096:
                continue
            for t in [1024, isqrt(n), d, n // 4, n]:
                if t < 24 * power:
                    continue
                blind = F(d * n**3, t**2)
                first = F(d * n**2, t)
                floor = F(d**2 * n**2, t**2)
                assert first**2 == n * d * blind
                for x in [0, first / 2, first, 2 * first, 4 * first, blind / 4]:
                    if x > blind:
                        continue
                    y = max(floor, first**2 / (first + x))
                    assert y >= d * t / 2
                    assert y * (d * n + x + y) >= first**2 / 2
                    if x <= 2 * first:
                        assert first + floor <= 4 * y
                    else:
                        m = x // n
                        assert m * n <= x and m >= d * F(n, t)
                        count = F(d * n**2, t**3) * (1 + F(n, m))
                        assert d * t * (-(-count // 1)) <= 6 * y
                    cases += 1
    return cases


if __name__ == "__main__":
    print("blind channels", check_blind_channel(), "cost checks", check_costs())
