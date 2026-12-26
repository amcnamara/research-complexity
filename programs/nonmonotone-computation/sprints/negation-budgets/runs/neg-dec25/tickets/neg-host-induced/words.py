"""Small exact controls for the word supports and the rounding step."""

from itertools import product
from math import log2


def bit(x, j):
    return (x >> j) & 1


def periodic_factors(cycle, length):
    n = len(cycle)
    repeated = cycle * (length // n + 2)
    return {repeated[i:i + length] for i in range(n)}


def flip(word, mask):
    # Negative integers denote markers and the delimiter. Nonnegative ones
    # are the indices of the linear forms.
    return tuple(i if i < 0 else i ^ mask for i in word)


def exercise(bands, t, j):
    markers = tuple(range(-bands, -1))
    universe = range(2 ** t)
    labels = [a for a in universe if not bit(a, j)]
    cycle = sum((markers + (a,) for a in [-1] + labels), ())
    period = len(cycle)
    assert period == bands * (1 + 2 ** (t - 1))
    base = set()
    for length in range(1, period):
        base.update(periodic_factors(cycle, length))
    positive = {flip(w, u) for w in base for u in labels}
    negative = {flip(w, 1 << j) for w in positive}
    tail = periodic_factors(cycle, period)
    tail.update(sorted(periodic_factors(cycle, period + 1))[:3])
    # Order by length, then add one word at a time.
    words = positive.copy()
    patterns = set()
    for word in sorted(tail, key=lambda w: (len(w), w)):
        assert word[1:] in words and word[:-1] in words
        pattern = tuple(min(i, 0) for i in word)
        assert pattern not in patterns
        patterns.add(pattern)
        words.add(word)
        assert set(labels).issubset(word)
    assert len(positive) <= len(labels) * period ** 2
    for marker in markers:
        short = [w for w in words | negative if marker not in w]
        assert all(len(w) < bands and sum(i >= 0 for i in w) <= 1 for w in short)
    for beta in universe:
        # Translate beta to zero. The two short dictionaries can interchange.
        swapped = bit(beta, j)
        assert {flip(w, beta) for w in positive} == (negative if swapped else positive)
        assert {flip(w, beta) for w in negative} == (positive if swapped else negative)
        # Restricted coefficients of u + alpha.v are alpha - beta.
        for alpha in universe:
            for i in range(t):
                s = 1 - 2 * bit(beta, i)
                assert bit(alpha, i) - bit(beta, i) == s * bit(alpha ^ beta, i)
        if not swapped:
            assert all(beta in w for w in tail)
        else:
            # u=1, v_j=-1, all other entries zero. Every positive slot fires.
            assert 1 - bit(beta, j) == 0
            assert all(1 - bit(a, j) == 1 for a in labels)
    return len(tail)


def round_weights(m, rate, steps):
    sums = [0]
    for j in range(m):
        # Artificial allowed integer log-base-seven increments, not group orders.
        e = 0
        while e * log2(7) < rate * 2 ** j:
            e += steps[(e + j) % len(steps)]
        sums += [x + e for x in sums]
    sums.sort()
    assert sums[-1] * log2(7) >= rate * (2 ** m - 1)
    assert max(b - a for a, b in zip(sums, sums[1:])) * log2(7) < 28


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    tests = [(bands, t, j) for bands in (1, 2, 3, 5) for t in range(1, 5) for j in range(t)]
    count = sum(exercise(*test) for test in tests)
    print(len(tests), "short dictionary pairs and", count, "single-word extensions passed")
    trials = list(product(range(1, 14), (0.375, 0.5, 1.0), ((1,), (9,), (1, 5, 2, 9))))
    for trial in trials:
        round_weights(*trial)
    print(len(trials), "synthetic rounding trials passed")
