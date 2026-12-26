"""Finite incidence, algebra and sharp-price checks. Standard library, exact arithmetic."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


def central(n):
    return comb(n, n // 2)


def fraction(n):
    return F(central(n), 2**n)


def counts(z, n, r):
    return tuple(((z >> (n * i)) & ((1 << n) - 1)).bit_count() for i in range(r))


def cell(z, n, r):
    return sum((k % 2) << i for i, k in enumerate(counts(z, n, r)))


def support(n, r, a, difference):
    """Penalize unflipped counts away from the center and differences of flipped counts."""
    fixed = [i for i in range(r) if not (difference >> i) & 1]
    moving = sorted(set(range(r)) - set(fixed))
    center_cell = sum((n // 2 % 2) << i for i in fixed)
    shift = sum(((a ^ center_cell) >> i & 1) << (n * i) for i in range(r))
    for z in range(2 ** (n * r)):
        c = counts(z ^ shift, n, r)
        penalty = sum((c[i] - n // 2) ** 2 for i in fixed)
        penalty += sum((c[i] - c[moving[0]]) ** 2 for i in moving)
        if not penalty:
            yield z


def incidence(n, r):
    words = 2 ** (n * r)
    cells = 2**r
    labels = [cell(z, n, r) for z in range(words)]
    sizes = [sum(comb(n, j) ** d for j in range(n + 1)) for d in range(r + 1)]
    sizes[0] = 1
    tests = 0
    for a, b in [*((a, a) for a in range(cells)), *combinations(range(cells), 2)]:
        diff = a ^ b
        d = diff.bit_count()
        u = list(support(n, r, a, diff))
        expected = central(n) ** (r - d) * sizes[d]
        assert len(u) == expected
        target = {z for z, c in enumerate(labels) if c in {a, b}}
        shifts = [z for z, c in enumerate(labels) if c in {0, diff}]
        assert set(u) <= target and len(target) == len(shifts)
        times = Counter(x ^ shift for shift in shifts for x in u)
        assert set(times) == target and set(times.values()) == {expected}
        if r == 2:
            assert expected == [central(n) ** 2, 2**n * central(n), central(2 * n)][d]
            h = F(9, 4 * words)
            assert h * expected <= 1
            if (a, b) == (0, 3):
                assert all(z.bit_count() % 2 == 0 for z in u)
                assert h * expected == F(9, 4) * fraction(2 * n)
        tests += 1
    return tests


def calibration(n):
    m = 4 ** (n - 1)
    h = F(9, 16 * m)
    eps = F(1, 100)
    j = eps // (2 * h)
    s = F(j, m)
    assert 0 <= 2 * j <= 3 * j <= m
    delta = 2 * j * h
    assert 0 <= eps - delta < 2 * h
    assert delta == 3 * j * (h - h / 3)
    assert (m - 2 * j) * h + (m - 3 * j) * h / 3 + 3 * j * h + m * (h / 3 + h / 9) == 1
    b = fraction(n)
    L, J = 1 / (2 * b), 1 / (2 * fraction(2 * n))
    assert F(1, 2) - eps > 0
    assert (F(1, 4) - 2 * eps) / (F(9, 4) * fraction(2 * n)) == 23 / (
        225 * fraction(2 * n)
    )
    lower = F(7, 150) / b**2
    bound = lower + 2 * L + J + 1 / (m * b * b)
    assert (F(1, 8) - 2 * eps) / (F(9, 4) * b**2) == lower
    for a in [1 / (4 * b * b), 0, -1 / (b * b)]:
        middle = L - a * F(1, 3)
        opposite = J - a * F(1, 9)
        raised = L - a
        cost = (
            (1 - 2 * s) * a + (1 - 3 * s) * middle + 3 * s * raised + middle + opposite
        )
        assert cost == (F(2, 9) - 4 * s) * a + 2 * L + J
        assert cost <= bound
    if n in (3, 4, 100, 10000):
        print(
            f"n={n}, b_n² times interval [{float(lower * b * b):.8f}, {float(bound * b * b):.8f}], joint/product price {float(fraction(2 * n) / b**2):.4f}"
        )


def refine(h, v, repeat):
    """Test the interval proof using a subadditive, nonconcave integer profile."""
    a = [t.bit_count() - 2 * t for t in range(h + 1)]
    b = [((3 * t) % 13) + 2 * t for t in range(h + 1)]
    L = max(a[t] + b[t] for t in range(v + 1))
    length = repeat * h
    k, remainder = divmod(length, v)
    cuts = sorted(set(range(0, length + 1, h)) | set(range(0, length + 1, v)))
    pieces = [y - x for x, y in zip(cuts, cuts[1:])]
    assert sum(pieces) == length and len(pieces) <= repeat + k
    assert repeat * a[h] <= sum(a[t] for t in pieces)
    assert k * b[v] + b[remainder] <= sum(b[t] for t in pieces)
    assert repeat * a[h] + k * b[v] <= (repeat + k) * L + max(a)
    assert v * a[h] + h * b[v] <= (v + h) * L
    if h % v == 0:
        assert v * a[h] + h * b[v] <= h * L


if __name__ == "__main__":
    cases = [(2, n) for n in range(3, 6)] + [(3, 2), (3, 3), (4, 2), (5, 1)]
    print("singletons and pairs tested", sum(incidence(n, r) for r, n in cases))
    for n in [*range(3, 201), 10000]:
        calibration(n)
    for h in range(1, 51):
        for v in range(1, h + 1):
            for repeat in (1, 2, 7, 31):
                refine(h, v, repeat)
    print("199 calibrations and 5100 nonconcave interval checks passed")
