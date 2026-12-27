"""Rational checks of the two-depth local experiment, including the skip rule."""

from fractions import Fraction as F
from itertools import product

PAIRS = range(4)  # high bit a, low bit b
BITS = range(2)
FIRST = (2, 1)    # flip masks for a first and b first


def q(p, s, w):
    a, b = (s >> 1) ^ w, s & 1
    errors = a + (a ^ b) + (b ^ w)
    return p**errors * (1-p)**(3-errors)


def label(p, first, w, t):
    sign = int(t == first) - int(t == (3 ^ first))
    return (1 + (F(1) if w else p/(1-p)) * sign) / 2


def kernel(p, first, o, x, j, w):
    return 2 * q(p, x ^ j, w) * label(p, first, w, j ^ o)


def skip(first, x, j):
    return bool((x ^ j) & first)


def check_kernel(p):
    for o, x, first in product(PAIRS, PAIRS, FIRST):
        total = 0
        for j, w in product(PAIRS, BITS):
            prob = kernel(p, first, o, x, j, w)
            assert prob >= 0
            total += prob
            other = 3 ^ first
            assert prob + kernel(p, other, o, x, j, w) == 2*q(p, x ^ j, w)
            if skip(first, x, j):
                assert skip(first, x ^ other, j)
                assert prob == kernel(p, first, o, x ^ other, j, w)
        assert total == 1


def delta(d):
    return F(1, 1 + 3**d)


def residual(d, err):
    return delta(d)**err.bit_count() * (1 - delta(d))**(2-err.bit_count())


def hit(x, prev, cur, d, D):
    """True pair x, previous and new majorities prev and cur at gaps d,D."""
    weight = F(1)
    for bit in FIRST:
        start = d if not ((prev ^ x) & bit) else -d
        good = (1 - F(1, 3**(D+start))) / (1 - F(1, 3**(2*D)))
        weight *= (1 - good) if (cur ^ x) & bit else good
    return weight


def nested(p, a, b, c):
    # Condition on true c (the third physical bit) throughout. For fixed c,
    # (j,w) indexes every possible physical reconstruction exactly once.
    skipped = wrong = total = 0
    for o, low in product(PAIRS, repeat=2):
        paths = [residual(a, o ^ x) * hit(x, o, low, a, b) for x in PAIRS]
        assert sum(paths) > 0
        for high in [None, *PAIRS]:
            D = b if high is None else c
            mode = low if high is None else high
            likelihood = [paths[x] * (1 if high is None else hit(x, low, high, b, c))
                          for x in PAIRS]
            assert sum(likelihood) > 0
            for x in PAIRS:
                assert likelihood[x] == sum(likelihood) * residual(D, x ^ mode)
            for j, w, first in product(PAIRS, BITS, FIRST):
                mu = [likelihood[x] * kernel(p, first, o, x, j, w) / 8 for x in PAIRS]
                ref = [residual(D, x ^ mode) * q(p, x ^ j, w) for x in PAIRS]
                assert all(m * sum(ref) == r * sum(mu) for m, r in zip(mu, ref))
                if high is None:
                    continue
                total += sum(mu)
                for x, prob in enumerate(mu):
                    skipped += prob * skip(first, x, j)
                    wrong += prob * ((x ^ j) == (first ^ 3))
    assert total == 1
    assert skipped + wrong + q(p, 0, 0) + q(p, 0, 1) == 1
    if p == F(1, 3):
        assert wrong == (1 + 10*delta(a)) / 27
        assert skipped == (17 - 10*delta(a)) / 27
    print("target, depths, wrong, skipped", p, (a, b, c), wrong, skipped)
    return skipped


def finite(skipped):
    # Bound the drop in skip probability when perfect truths are replaced
    # by depth-six estimates. Round each local categorical draw to 20 bits.
    n, d, D, p = 65536, 2, 6, F(5, 16)
    rounding = F(16, 2**20)
    local = 3 * delta(D) + rounding
    low = skipped - local - F(1, 32)
    # At most 36n + 2n reads would also work without using any skips.
    cap = 2 * ((3*D + 1)*n - (D-d)*int(n*low))
    timeout = F(256, n) + F(3*cap, 4*n**2)
    assert p + local + timeout < F(1, 3)
    print("finite: n, raw bits, cap, error upper", n, 3*n, cap, p + local + timeout)


if __name__ == "__main__":
    for p in (F(1, 3), F(5, 16)):
        check_kernel(p)
        for a, b, c in ((1, 2, 4), (2, 3, 5), (4, 7, 9)):
            skipped = nested(p, a, b, c)
            if p == F(5, 16) and a == 2:
                finite(skipped)
