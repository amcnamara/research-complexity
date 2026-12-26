"""Exact scalar margins and finite count checks. Large-window diagnostics are floating point."""

from fractions import Fraction as F
from math import comb, exp, factorial, lgamma, log, sqrt


def series(x, n):
    return sum(x**i / factorial(i) for i in range(n + 1))


def margins():
    c, theta, lam, g = map(F, ("0.222", "0.1884", "0.0184", "0.9999"))
    # Squaring positive quantities suffices for all square-root comparisons.
    assert c * c < (4 * F("0.047300")) ** 2 * (1 + 2 * theta)
    assert F("0.047300") < F(21, 442)
    assert (c * g) ** 2 > F(14, 75) ** 2 * (1 + 2 * (theta + lam))
    assert g * (1 - c) > F(7, 9)
    # At t=9 use exp(-9*lam) >= 1-9*lam and a reciprocal lower Taylor sum.
    assert g * (1 - 9 * lam) * (1 - c / series(9 * theta, 8)) > F(7, 9)
    # pi>3 and exp(9/2)>200/sqrt(6) imply phi(3)<1/200.
    assert 6 * series(F(9, 2), 12) ** 2 > 200**2
    assert g**2 < (F(221, 225) - 4 * lam / (3 * 200)) ** 2 * (1 + 2 * lam)
    print("All strict rational margins passed")


def exact_counts():
    tests = 0
    for n in range(4, 16):
        s = n // 2
        for r in range(s % 2, n + 1, 2):
            shift = (1 << r) - 1
            counts = [0] * (n + 1)
            for x in range(2**n):
                k = x.bit_count()
                if k % 2 == 0 and (shift ^ x).bit_count() == s:
                    counts[k] += 1
            for k in range(0, n + 1, 2):
                u = (k + r - s) // 2
                expected = comb(r, u) * comb(n - r, k - u) if 0 <= u <= k else 0
                assert counts[k] == expected
                tests += 1
            assert sum(counts) == comb(n, s)
    print("Exact incidences", tests)


def logcount(n, k):
    if 0 <= k <= n:
        return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
    return float("-inf")


def profile(n):
    """Compute the finite interpolation without calling the binomial limit."""
    c, theta, lam = 0.222, 0.1884, 0.0184
    sigma = 1 / sqrt(1 + 2 * theta)
    beta = c * sigma
    s = n // 2
    center = n * (1 - sqrt(1 - sigma * sigma)) / 2
    r = min(range(s % 2, n + 1, 2), key=lambda j: abs(j - center))
    logb = logcount(n, s) - n * log(2)
    rows = []
    for k in range(0, n + 1, 2):
        x = (n - 2 * k) / sqrt(n)
        u = (k + r - s) // 2
        wt = exp(logcount(n, k) - (n - 1) * log(2))
        g = 0.9999 * exp(-lam * x * x)
        p = (
            beta
            / 2
            * exp(logcount(r, u) + logcount(n - r, k - u) - logcount(n, k) - logb)
        )
        if abs(x) <= log(n):
            low = max(g, 7 / 9 + p * g)
            assert p <= 0.25 and low <= 1
            rows.append((wt, p * g, low, 1.0, False))
        else:
            rows.append((wt, 0.0, 4 / 9, 4 / 9, True))
    assert abs(sum(row[0] for row in rows) - 1) < 1e-7
    req = (16 / 9 + sum(w * pg for w, pg, _, _, _ in rows)) / 2
    small = sum(w * lo for w, _, lo, _, _ in rows)
    large = sum(w * hi for w, _, _, hi, _ in rows)
    ratio = (req - small) / (large - small)
    assert 0 <= ratio <= 1
    total = 0
    loss = 0
    for w, pg, lo, hi, tail in rows:
        a = lo + ratio * (hi - lo)
        y = a - 4 / 9 - pg
        assert (tail and y == 0) or y >= 1 / 3 - 1e-12
        total += w * 9 / 16 * (a + y + 4 / 9)
        loss += w * 9 / 16 * (1 - a + max(0, 1 / 3 - y))
    assert abs(total - 1) < 1e-7
    print(
        f"n={n} r={r} interpolation={ratio:.7f} TV={loss:.9f} coefficient limit={beta / 4:.9f}"
    )
    return loss


if __name__ == "__main__":
    margins()
    exact_counts()
    for n in (10000, 10001, 40000, 40001, 100000, 100001):
        assert profile(n) < 0.01
