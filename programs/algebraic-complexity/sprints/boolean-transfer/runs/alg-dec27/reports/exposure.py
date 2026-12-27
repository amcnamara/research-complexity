"""Audit control for the order of exposure in bt-dense/charge.md (E).

After fixing one high bit per word, keep two independent fair low bits.
The retained factor is constant. The other factor sees both low bits
and has T+1 data bits. Condition only in the deliberately adverse test.
"""
from fractions import Fraction as Q
from itertools import product


def prefixes(t):
    # One indicator per first one before the last bit, then two points.
    return [(0,) * j + (1,) for j in range(t)] + [(0,) * t + (z,) for z in (0, 1)]


def control(t):
    parts = prefixes(t)
    # A prefix of length j has weight 2^-j and peak 2^j.
    # Each label is the product of unary densities on the data bits.
    assert sum(Q(1, 2 ** len(w)) for w in parts) == 1
    assert 2 * (len(parts) + 1) <= 2**t  # includes spare labels
    if t <= 9:
        for a in product(range(2), repeat=t + 1):
            assert sum(a[:len(w)] == w for w in parts) == 1
    for hi in product(range(2), repeat=2):
        kept = {}
        all_mass = {}
        for lo in product(range(2), repeat=2):
            # Equal lows give a single constant-density label.
            labels = [()] if lo[0] == lo[1] else parts
            masses = [(len(w), Q(1, 4 * 2 ** len(w))) for w in labels]
            all_mass[lo] = sum(p for _, p in masses)
            kept[lo] = sum(p for peak_log, p in masses if peak_log <= t)
            assert all_mass[lo] == Q(1, 4)
        k = sum(kept.values())
        assert k == 1 - Q(1, 2 ** (t + 1))
        for i in (0, 1):
            assert sum(p for w, p in kept.items() if w[i] == 0) == k / 2
        repeat = sum(p for w, p in kept.items() if w[0] == w[1]) / k
        assert repeat == Q(2**t, 2 ** (t + 1) - 1) > Q(1, 2)
        # Equal highs give actual address collisions after dropping injectivity.
        # Unequal highs make all addresses distinct. Low-bit blocks still repeat.
        for w in all_mass:
            a, b = (2 * h + bit for h, bit in zip(hi, w))
            assert (a == b) == (hi[0] == hi[1] and w[0] == w[1])
            assert kept[w] <= all_mass[w]
        # With only the retained cutoff the law is exactly the original one.
        for u, v in product(range(4), repeat=2):
            def cost(m):
                return sum(p * (u if a == b else v) for (a, b), p in m.items())
            assert cost(kept) <= cost(all_mass) == Q(u + v, 2)
    return repeat


if __name__ == "__main__":
    for threshold in (4, 5, 6, 7, 8, 9, 16, 64, 256):
        print(threshold, control(threshold))
    print("36 high-bit cases and 576 nonnegative tests passed")
