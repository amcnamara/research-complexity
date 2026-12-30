"""Small exact tests of the finite mixture bound."""

from itertools import combinations, product
from fractions import Fraction as F
from math import ceil


def compositions(total, n):
    if n == 1:
        yield (total,)
    else:
        for v in range(total + 1):
            for other in compositions(total - v, n - 1):
                yield (v,) + other


def budget():
    rounded = sharp = 0
    for d in range(1, 6):
        for p in (d + 1, 2 * d + 1, 4 * d + 1):
            for w in compositions(9, d + 1):
                counts = [ceil(F((p - d) * x, 9)) for x in w]
                assert sum(counts) <= p
                counts[0] += p - sum(counts)
                for losses in (w, w[::-1], tuple(3 * i + 10 for i in range(d + 1))):
                    assert 9 * sum(
                        c * z for c, z in zip(counts, losses, strict=True)
                    ) >= (p - d) * sum(x * z for x, z in zip(w, losses, strict=True))
                rounded += 1
        for p in range(1, 2 * d + 2):
            # h_Q(u) = -min u_i. The listed prices are p*e_i.
            grid = max(min(q) for q in compositions(p, d + 1))
            continuous = F(p, d + 1)
            assert grid == p // (d + 1)
            if p <= d:
                assert not grid and continuous > 0
            if p == 2 * d + 1:
                assert grid == continuous * F(p - d, p)
                sharp += 1
    return rounded, sharp


def check_support(coeffs):
    """Support of a fixed segment, with ties at zero."""
    return max(0, sum((2 * i - 3) * p for i, p in enumerate(coeffs)))


def grids():
    d = 3
    p = 5
    rows = [(1, -2, 0), (-1, 1, 3), (2, -1, 1), (0, 0, -1)]
    probes = [tuple(7 + p * x for x in row) for row in rows]
    tested = 0
    for mix in combinations(range(len(rows)), d):
        for counts in compositions(p, d):
            mean = tuple(
                sum(c * probes[i][j] for c, i in zip(counts, mix, strict=True))
                for j in range(d)
            )
            assert all(m % p == 0 for m in mean)
            weights = [F(c, p) for c in counts]
            center = tuple(m // p for m in mean)
            average = sum(
                w * check_support(probes[i]) for w, i in zip(weights, mix, strict=True)
            )
            gap = average - check_support(center)
            assert gap >= 0
            for signs in product((-1, 1), repeat=d + 1):
                noisy = sum(
                    w * (check_support(probes[i]) + signs[j])
                    for j, (w, i) in enumerate(zip(weights, mix, strict=True))
                )
                assert abs(noisy - check_support(center) - signs[-1] - gap) <= 2
                tested += 1
    return tested


def thin():
    tested = 0
    for n in range(2, 9):
        m = 2**n
        theta = F(1, n**3)
        vertices = [(theta * F(i, m), -theta * F(i**2, m**2)) for i in range(m + 1)]
        p = 3 * n**3 * m**2
        assert p >= n * (n + 1)
        for a, b in product((0, 1), repeat=2):
            defect = max(a * p * x + b * p * y for x, y in vertices)
            assert defect / p == (theta if a and not b else theta / 4 if a else 0)
            if a != b:
                scores = [a * x + b * y for x, y in vertices]
                assert scores.index(max(scores)) == m * a
                assert scores.count(max(scores)) == 1
        for j in range(m + 1):
            a, b = 6 * n**3 * m * j, p
            assert max(abs(a), abs(b)) <= 2 * n * p
            scores = [a * x + b * y for x, y in vertices]
            assert max(scores) == scores[j] == 3 * j**2
            assert scores.count(scores[j]) == 1
            tested += 1
    return tested


if __name__ == "__main__":
    print("rounded mixtures and sharp simplex cases", budget())
    print("signed perturbations of integer means", grids())
    print("thin polygon price samples", thin())
