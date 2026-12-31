"""Exact checks of the high-degree correction by sign-count classes."""

from fractions import Fraction
from math import comb


def level(n, negative, degree):
    """Sum of all Walsh characters of the indicated degree at one sign word."""
    return sum(
        (-1)**i * comb(negative, i) * comb(n - negative, degree - i)
        for i in range(degree + 1)
    )


def dense(n, t, degrees):
    # F is the sum of all characters at these levels. Its span is unchanged
    # by arbitrarily large nonzero rescaling. L is its squared norm.
    assert 4 <= t and 16 * t**2 <= n
    assert all(s >= 4 and s % 2 == 0 for s in degrees)
    L = sum(comb(n, s) for s in degrees)
    count = sum(comb(t, s) for s in degrees)
    F = [sum(level(n, v, s) for s in degrees) for v in range(n + 1)]
    assert sum(comb(n, v) * z**2 for v, z in enumerate(F)) == L * 2**n
    assert sum(comb(n, v) * z for v, z in enumerate(F)) == 0

    # Aggregate by negative signs inside and outside I. W = count * |F|/L.
    # All masses below are multiplied by L * 2^n.
    base = L * 2**n
    w_total = w_high = w_low = 0
    classes = []
    for a in range(t + 1):
        low = level(t, a, 2)
        for b in range(n - t + 1):
            outside = comb(n - t, b)
            size = comb(t, a) * outside
            z = F[a + b]
            w = count * abs(z)
            w_total += size * w
            w_high += size * w * z
            w_low += size * w * low
            classes.append((a, outside, size, z, w, low))
    kappa = Fraction(w_total, base)
    assert kappa**2 * L <= count**2
    assert 2 * t**2 * kappa <= 1

    # A seed and its reversal count twice even at equal local weights.
    # The projector of this two-atom local density equals c * F / L.
    # The correction must be nonnegative pointwise, including off the seed.
    for q in range(t + 1):
        c = sum(level(t, q, s) for s in degrees)
        total = high = low_total = 0
        for a, outside, size, z, w, low in classes:
            assert w >= abs(c * z)
            seeds = int(a == q) + int(a == t - q)
            y = L * 2**(t - 1) * seeds * outside + size * (w - c * z)
            total += y
            high += y * z
            low_total += y * low
        assert total == base + w_total
        assert high == w_high
        assert low_total == base * level(t, q, 2) + w_low
        # Residuals need to vanish exactly, regardless of the coefficient.
        assert 10**80 * (high - w_high) + low_total - w_low == base * level(t, q, 2)
    assert w_high != 0  # a common expectation need not vanish
    return t + 1


def check():
    tests = 0
    for n, t in [(256, 4), (1024, 4), (576, 6), (1024, 8)]:
        # A single quartic has envelope mass one exactly on containing sets.
        hit = Fraction(comb(n - 4, t - 4), comb(n, t))
        assert hit == Fraction(comb(t, 4), comb(n, 4))
        assert hit <= Fraction(t, n)**4
        for levels in [(4,), (4, 6)]:
            tests += dense(n, t, levels)
        print(f"N={n} t={t} single quartic hit probability {hit}")
    print("Dense projection and normalization checks by local sign count", tests)


if __name__ == "__main__":
    check()
