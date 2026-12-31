"""Exact checks of signed moments on the two layers, without solving any LP."""

from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial


def layer(k):
    m, u = 4 * k, (5 * k + 3) // 4
    t = F(6, 5)
    labels = range(m)
    # By permutation invariance we can fix the first k labels for B.
    counts = [0, 0]
    marg = [[0] * m for _ in counts]
    pair = [[[0] * m for _ in labels] for _ in counts]
    for row in combinations(labels, u):
        j = sum(i < k for i in row)
        if j > 1:
            continue
        counts[j] += 1
        for i in row:
            marg[j][i] += 1
            for h in row:
                pair[j][i][h] += 1
    assert counts == [comb(3 * k, u), k * comb(3 * k, u - 1)]
    assert F(counts[1], counts[0]) == F(u * k, m - u - k + 1)

    def signed(a, b):
        return (1 + t) * F(b, counts[1]) - t * F(a, counts[0])

    assert signed(*counts) == 1
    mu = [signed(marg[0][i], marg[1][i]) for i in labels]
    assert sum(mu) == u
    pp = [[signed(pair[0][i][h], pair[1][i][h]) for h in labels] for i in labels]
    assert -1 + sum(mu[:k]) - 2 * sum(pp[i][h] for i, h in combinations(range(k), 2)) == t

    # The two-bit tests deliberately fail for the uncorrected reference at k=4.
    patterns = []
    for i in labels:
        assert pp[i][i] == mu[i]
        assert sum(pp[i]) == u * mu[i]
        for h in range(i):
            b = pp[i][h]
            patterns.extend([b, mu[i] - b, mu[h] - b, 1 - mu[i] - mu[h] + b])
    assert (min(patterns) < 0) == (k == 4)

    # Sum the two signed segment readings in two different ways.
    n = m + 3
    drops = []
    for i in labels:
        pos = signed(*[(u + 1) * (counts[j] - marg[j][i]) for j in (0, 1)])
        neg = signed(*[(n - u) * marg[j][i] for j in (0, 1)])
        assert pos == 1 - mu[i] + sum(mu[h] - pp[i][h] for h in labels)
        assert neg == (n - m) * mu[i] + sum(mu[i] - pp[i][h] for h in labels)
        drops.append(pos - max(0, pos - neg))
    if min(patterns) >= 0:
        assert all(drops[i] >= min(mu[i], 1 - mu[i]) for i in labels)
        assert sum(drops) >= sum(min(x, 1 - x) for x in mu) >= t
    print(f"k={k} layer counts={counts} least pattern={min(patterns)} drop={sum(drops)}")


def main():
    assert F(11, 16) - F(20, 49) == F(219, 784)
    assert sum(F(219, 196) ** j / factorial(j) for j in range(6)) > 3
    for k in range(44, 1025):
        u = (5 * k + 3) // 4
        assert 4 * k - u + 1 >= 2 * u
        assert 3 * (3 * k - u + 1) >= 4 * u
        exponent = F(3 * (u + k) - 4 * k, 4) - F(4 * u * k, 7 * (3 * k - u + 1))
        assert exponent >= F(219, 784) * k - F(16, 49)
    for k in (4, 5):
        layer(k)


if __name__ == "__main__":
    main()
