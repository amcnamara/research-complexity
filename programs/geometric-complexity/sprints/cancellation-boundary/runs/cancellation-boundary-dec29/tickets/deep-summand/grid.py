"""Arithmetic checks of the radius-two sign argument, with no optimization oracle."""

from itertools import product


def univariate():
    k = 128**2
    gap = 8 * 128
    # A double zero, separated simple zeros and a dominant linear term.
    rows = [
        (1, -k, (k // 2) ** 2),
        (1, -k, 3 * k * k // 16),
        (1, -6 * k, k * k),
        (0, k, -5 * k),
    ]
    bad_counts = []
    for a, b, c in rows:

        def f(x):
            return a * x * x + b * x + c

        change = 4 * k * abs(a) + 2 * abs(b)
        bad = []
        for x in range(2, k - 2):
            if abs(f(x)) <= change:
                bad.append(x)
            else:
                assert all(f(x) * f(y) > 0 for y in range(x - 2, x + 3))
        assert len(bad) <= 2 * gap
        bad_counts.append(len(bad))
    return bad_counts


def bivariate():
    count = 0
    changed = 0
    k = 21
    n = 2
    for a, b, c, lx, ly in (
        (2, 1, 2, -55, -55),
        (0, 3, 0, -60, -60),
        (1, 1, -1, 300, 0),
        (0, 0, 0, 1, 2),
    ):
        alpha = max(abs(a), abs(b), abs(c))
        beta = max(abs(lx), abs(ly))
        variation = 4 * n * n * k * alpha + 2 * n * beta
        if beta <= 4 * n * k * alpha:
            assert max(abs(a), abs(c), abs(a + 2 * b + c)) >= alpha / 2
        else:
            assert variation < 3 * n * beta

        def f(x, y):
            return a * x * x + 2 * b * x * y + c * y * y + lx * x + ly * y - 100

        for x, y in product(range(2, k - 2), repeat=2):
            for i, j in product(range(-2, 3), repeat=2):
                assert abs(f(x + i, y + j) - f(x, y)) <= variation
                changed += f(x + i, y + j) * f(x, y) <= 0
                count += 1
    return count, changed


def ties():
    # Identical restrictions can be a permanent tie. Thresholds breaking on
    # every step show that the grid size needs a relation to the budget.
    k = 23
    for a in range(k):
        assert [t for t in range(k) if (a - t) ** 2 == 0] == [a]
        assert sum(2 * a > 2 * t + 1 for t in range(k - 1)) == a
    # The opposite list can share values but have no single winning index.
    for a in range(2, k - 2):
        assert not any(
            all((x - t) ** 2 == 0 for x in range(a - 2, a + 3)) for t in range(k)
        )
    for n, layers in product((1, 2, 3, 32, 1024), (0, 1, 3, 31, 1000)):
        root = 128 * n * (layers + 1)
        k = root * root
        assert k - 4 > 4 * 8 * n * root * layers


if __name__ == "__main__":
    print("univariate excluded counts", univariate())
    print("cube comparisons and weak crossings", bivariate())
    ties()
