"""Arithmetic replay for the half-class row groups and later charges."""

from fractions import Fraction as F
from math import comb


def log_near(x):
    assert 1 <= x <= 2
    u = (x - 1) / (x + 1)
    a = sum(2 * u**k / k for k in range(1, 37, 2))
    b = a + 2 * u**37 / (37 * (1 - u*u))
    return a, b


def bounds(x):
    x = F(x)
    if x < 1:
        a, b = bounds(1 / x)
        return -b, -a
    k = 0
    while x > 2:
        x /= 2
        k += 1
    a, b = log_near(x)
    c, d = log_near(F(2))
    return a + k*c, b + k*d


def check_logs():
    def log(x):
        return bounds(x)[1]

    def choose(n, k):
        return k * (1 + log(n / k))

    def match(t):
        return -1 + t - t * bounds(t)[0]

    assert choose(F(".502"), F(".004")) < F(".024")
    assert match(F(".004")) < -F(".96")
    assert choose(F("1.003"), F(".002")) < F(".02")
    assert choose(F("1.002"), F(".002")) < F(".02")
    assert choose(F(".55"), F(".1")) + match(F(".1")) < -F(".38")
    assert F(".025")*log("1.01") + F(".024")*log(".92") < -F(".001")
    assert choose(F(1), F(".01")) + log(2)/2 < F(".42")
    assert -sum(F(x)*log(x) for x in (".245", ".755")) > F(".55")
    print("Eight strict log bounds checked with rational enclosures")


def per_unit(q):
    # Directly enumerate the pivotal pairs of the new graph rules.
    # A later coefficient at offset t has t further missing positions.
    A, B = q // 2, (q + 1) // 2
    left = (1 << A) - 1
    right = ((1 << q) - 1) ^ left
    x = q
    rows = [(x - A + 1, left)] + [(x - B + 1 + i, right) for i in range(B - A + 1)]
    for e in range(q):
        counts = [0] * (x + B + 1)
        bit = 1 << e
        for tree_weight, mask in rows:
            for y in range(1 << q):
                if not y & bit and y & mask != mask and (y | bit) & mask == mask:
                    counts[tree_weight + y.bit_count()] += 1
        assert counts == [0] * x + [comb(B, j) for j in range(B + 1)]
    return q


def center(w, extra):
    # Stress the arithmetic with a lower bound profile from a single
    # graph and fixed tree positions. The ranks are synthetic.
    q = comb(w, 2)
    r = q + extra
    E = comb((w + 1) // 2, 2)
    N = r + q - 1
    last = (1000 * r - q) // 1000
    first, end = last + 1, N - last - 1
    B = (q + 1) // 2
    kappa = (q + 99) // 100
    assert first <= end
    positions = 8
    # Use successive ratios to compute exact binomial coefficients.
    t = first - (q - E) - positions
    length = r - 2 * positions
    capacity = comb(length, t)
    profile = []
    reserve = (N + 1) * comb(q - 1, kappa) * 2**B
    for _ in range(first, end + B + 1):
        assert capacity > reserve
        profile.append(capacity)
        capacity = capacity * (length - t) // (t + 1)
        t += 1
    unused = profile.copy()
    debit = [0] * len(profile)
    principal = [0] * len(profile)
    W, coins = [1], [1]
    for i in range(B):
        W.append(W[-1] * (B - i) // (i + 1))
    for i in range(q - 1):
        coins.append(coins[-1] * (q - 1 - i) // (i + 1))
    max_deferred, unequal = 0, 0
    for z, j in enumerate(range(first, end + 1)):
        assert unused[z] > 0
        h = (j + 1) * (r + 1) // (N + 2)
        assert 0 <= h <= j - kappa < r
        for i in range(j - h, kappa - 1, -1):
            count, unused[z] = divmod(unused[z], coins[i])
            principal[z] += count * coins[i]
            if i != j - h:
                assert count < q
        rem = unused[z]
        assert rem < coins[kappa]
        max_deferred = max(max_deferred, rem)
        unequal += j >= r
        for i, coef in enumerate(W):
            debit[z + i] += rem * coef
            unused[z + i] -= rem * coef
            assert unused[z + i] >= 0
        assert unused[z] == 0
    assert max_deferred > 0
    assert all(p == u + a + b for p, u, a, b in zip(profile, unused, principal, debit))
    return end - first + 1, unequal, len(profile)


if __name__ == "__main__":
    check_logs()
    print("Graph labels checked for a unit", sum(per_unit(q) for q in range(4, 14)))
    cases = [center(w, extra) for w in (53, 54, 67, 68, 80, 81) for extra in (-2, 0, 1)]
    print(len(cases), "profiles, central indices, indices at or beyond r, ranks including tail",
          tuple(map(sum, zip(*cases))))
    assert sum(case[1] for case in cases) > 0
