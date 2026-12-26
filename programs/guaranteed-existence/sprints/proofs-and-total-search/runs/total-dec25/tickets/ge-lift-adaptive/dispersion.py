"""Rational finite tests for the two adaptive scores and the sign-orbit marginals."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb


def cut_checks(m):
    count = 0
    for r in range(1, m):
        d = F(r, m)
        for s in range(1, m + 1):
            for k in range(max(0, s + r - m), min(s, r) + 1):
                gap = d * s - k
                L = max(gap, 0) ** 2 / s
                for g in (d / 2, d / 3, d / 7):
                    assert gap - g * s <= L / (4 * g)
                count += 1
    return count


def scores(m):
    n = 0
    # Values are in units of the hit cap. Some deliberately exceed that cap.
    for xs in combinations_with_replacement((0, F(1, 5), F(9, 10), F(1), F(7, 5)), m):
        x = [min(F(1), v) for v in xs]
        if sum(x) == 0:
            continue
        mu = sum(x) / m
        D = [i for i, v in enumerate(x) if v < mu]
        delta = sum((mu - x[i] for i in D), F(0)) / m
        t = F(221, 225)
        if mu >= t:
            assert sum(min(v, t) for v in x) >= m * (t - delta)
        if not D:
            continue
        g = delta / (2 * mu)
        d = F(len(D), m)
        assert 0 < g <= d / 2
        target = sum(
            (d - g - (i in D)) * (v if i in D else x[i]) for i, v in enumerate(xs)
        )
        assert target == m * delta / 2
        n += 1
    return n


def orbit(n):
    # Sign flips preserving both parities act by XOR on the 2n-2 free bits.
    # Any fixed deletion/promotion sets have the same orbit marginals.
    m = 4 ** (n - 1)
    j = 2 * m // 225
    h = F(9, 16 * m)
    assert 2 * j * h <= F(1, 100) < (2 * j + 2) * h
    # A non-prefix choice, with exactly 2j elements.
    deleted = {(77 * x + 9) % m for x in range(2 * j)}
    raised = {(41 * x + 11) % m for x in range(3 * j)}
    count = 0
    for side, size in [(deleted, 2 * j), (raised, 3 * j)]:
        visits = [0] * m
        for mask in range(m):
            for z in side:
                visits[z ^ mask] += 1
                count += 1
        assert set(visits) == {size}
    d = F(2 * j, m)
    mean = 1 - d
    delta = mean * d
    assert delta == sum(max(0, mean - int(i not in deleted)) for i in range(m)) / m
    return count


def tail(m):
    # Exactly average exp-free polynomial moments over fixed-size subsets.
    # These checks only concern the uniform conditional subset law.
    total = 0
    for r in range(m + 1):
        for s in range(m + 1):
            target = comb(m, r)
            counts = [0] * (m + 1)
            for D in combinations(range(m), r):
                counts[sum(x < s for x in D)] += 1
            assert sum(counts) == target
            assert sum(i * v for i, v in enumerate(counts)) * m == target * s * r
            assert counts == [
                comb(s, k) * comb(m - s, r - k) if k <= r else 0 for k in range(m + 1)
            ]
            total += 1
    return total


if __name__ == "__main__":
    A, H = F(221, 400), F(9, 16)
    assert (2 * A - 1 - 4 * A * F(7, 150)) / H == F(56, 16875)
    assert F(21, 442) > F(7, 150)
    print("Cut counts", sum(cut_checks(m) for m in range(2, 23)))
    print("Nonconstant clipped profiles", sum(scores(m) for m in range(2, 12)))
    print("Conditional size pairs", sum(tail(m) for m in range(1, 13)))
    print("Orbit incidences", sum(orbit(n) for n in range(5, 8)))
