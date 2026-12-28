"""Quota arithmetic on finite distributions and the mixed-block control."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement


def check_law(k, excesses):
    n = len(excesses)
    positive = sum(max(x, 0) for x in excesses)
    negative = sum(max(-x, 0) for x in excesses)
    q = F(sum(x > 0 for x in excesses), n)
    slack = F(min(positive, negative), n)
    d = max(F(0), F(sum(excesses), k * n))
    assert d + slack / k <= q <= k * d + slack
    assert F(positive, n) == k * d + slack
    return q, slack, d


def sample(n, r):
    # The suffix of the 2n-bit seed after r is unused. Count each prefix once.
    assert n & (n - 1) == 0 and n <= r < 2 * n
    counts = Counter()
    excesses = []
    first = 1 << (r - 1)
    for x in range(1 << r):
        y = x if x % n == 0 else x ^ first
        counts.update((x, y))
        bits = [r == n or (r % 2 == 0 and w >= first) for w in (x, y)]
        excesses.append(sum(bits) - 1)
    assert len(counts) == 1 << r and set(counts.values()) == {2}
    q, slack, d = check_law(2, excesses)
    if r == n:
        assert (q, slack, d) == (1, 0, F(1, 2))
    elif r % 2 == 0:
        assert (q, slack, d) == (F(1, 2 * n), F(1, 2 * n), 0)
    else:
        assert (q, slack, d) == (0, 0, 0)
    return q


def main():
    tested = 0
    for k in range(1, 7):
        for xs in combinations_with_replacement(range(-k, k + 1), 6):
            check_law(k, xs)
            tested += 1
    print("six-outcome laws", tested)
    for n in (2, 4, 8):
        total = sum(sample(n, r) for r in range(n, 2 * n))
        assert total == 1 + F(n // 2 - 1, 2 * n)
        print("block and total exceedance mass", n, total)
    # Uniform marginal and mean quota alone do not give the desired bound.
    assert check_law(2, (-1, 1)) == (F(1, 2), F(1, 2), 0)


if __name__ == "__main__":
    main()
