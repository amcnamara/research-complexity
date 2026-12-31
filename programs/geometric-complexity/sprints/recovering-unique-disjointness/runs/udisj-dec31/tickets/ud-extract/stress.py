"""Exact local replays for the selector, padding and split-copy arguments."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def pairs(n):
    return tuple(combinations(range(n), 2))


def complement():
    cases = 0
    for n in range(2, 8):
        for target in product((0, 1), repeat=n - 1):
            words = [(h,) + tuple(t ^ h for t in target) for h in (0, 1)]
            assert all(a + b == 1 for a, b in zip(*words, strict=True))
            cut = {
                (i, j): F(sum(x[i] + x[j] - 2 * x[i] * x[j] for x in words), 2)
                for i, j in pairs(n)
            }
            assert tuple(cut[0, i] for i in range(1, n)) == target
            for i, j in combinations(range(1, n), 2):
                assert (cut[0, i] + cut[0, j] - cut[i, j]) / 2 == target[
                    i - 1
                ] * target[j - 1]
            cases += 1
    print(f"complement: {cases} midpoint columns")


def compensation():
    # First four labels are reference, selector and two data bits.
    # Fix the dense pair reading sum(X_ij)/15 by moving the last pair.
    eps = F(1, 32)
    for data in product((0, 1), repeat=2):
        activated = (0, 1) + data
        correction = F(sum(activated[i] != activated[j] for i, j in pairs(4)), 2)
        theta = 4 * eps * correction / (1 - eps)
        assert 0 <= theta <= 1
        singles = [F(0)] * 6
        moment = dict.fromkeys(pairs(6), F(0))
        total = 0
        for h, active, a, b in product((0, 1), repeat=4):
            x = tuple(h ^ (active * y) for y in activated) + (a, b)
            weight = (
                eps if active else (1 - eps) * (1 + theta * (1 - 2 * a) * (1 - 2 * b))
            ) / 8
            assert weight >= 0
            total += weight
            for i in range(6):
                singles[i] += weight * x[i]
            for i, j in moment:
                moment[i, j] += weight * x[i] * x[j]
        assert total == 1 and set(singles) == {F(1, 2)}
        assert sum(moment.values()) / 15 == F(7, 20)  # 6 halves, 9 quarters
        assert all(moment[i, j] == F(1, 4) for i in range(4) for j in (4, 5))
        assert moment[4, 5] == F(1, 4) + eps * correction
        # Read the actual moments, not the hidden activation bit.
        cut = {e: 1 - 2 * p for e, p in moment.items()}
        z, u, v = (cut[0, i] for i in (1, 2, 3))
        zu, zv, uv = (
            (cut[0, i] + cut[0, j] - cut[i, j]) / 2
            for i, j in combinations((1, 2, 3), 2)
        )
        assert z == eps and (u, v) == (zu, zv)
        assert (u / z, v / z, uv / z) == (*data, data[0] * data[1])
        for r, s in ((0, 1), (1, 0), (1, 1)):
            score = -z - r * u - s * v + 2 * r * zu + 2 * s * zv - 2 * r * s * uv
            assert score == -eps * (1 - r * data[0] - s * data[1]) ** 2
    print("compensation: 4 mixtures, 12 row scores")


def recenter():
    # A scalar inequality F and a scalar affine output with nonzero offset.
    cases = 0
    for center, t, row, y0, trial in product(
        (-2, 0, 5), (F(1, 37), F(1, 2), F(1)), (-3, 0, 7), (-2, 3), range(-4, 5)
    ):
        columns = [center + t * v for v in (-1, 1, 3)]
        rhs = max(row * y for y in columns)
        y = center + t * trial
        assert (row * y <= rhs) == (row * trial <= max(row * v for v in (-1, 1, 3)))
        padded = max(row * (c + y0) / 2 for c in columns)
        assert padded == (rhs + row * y0) / 2
        assert (row * (y + y0) / 2 <= padded) == (row * y <= rhs)
        assert 2 * (3 * (y + y0) / 2 + 7) == (3 * y + 7) + (3 * y0 + 7)
        cases += 1
    print(f"recenter and padding: {cases} scalar trials")


def contrast():
    # Four measured edges in a cycle. Two diagonal edges carry the motion.
    # This tests the local proof using an actual dependence at small k.
    cycle = {(0, 1): 1, (1, 2): -1, (2, 3): 1, (0, 3): -1}
    moving = {(0, 2): 1, (1, 3): -1}
    cases = 0
    for signs in product((-1, 1), repeat=4):

        def sign(e):
            return signs[e[0]] * signs[e[1]]

        direction = {e: desired * sign(e) for e, desired in moving.items()}
        for ref, selector in product((-1, 1), (0, 1)):
            for s in product((-1, 1), repeat=4):
                y = [(1 - signs[i] * s[i] * ref) // 2 for i in range(4)]

                def score(row):
                    return -((selector - sum(y[i] for i in row)) ** 2)

                contrast = sum(c * y[i] * y[j] for (i, j), c in cycle.items())
                observed = sum(
                    c * sign((i, j)) * s[i] * s[j] for (i, j), c in cycle.items()
                )
                via_prices = sum(
                    c * (score((i, j)) - score((i,)) - score((j,)))
                    for (i, j), c in cycle.items()
                )
                assert observed == 4 * contrast == -2 * via_prices
                assert sum(sign(e) * v for e, v in direction.items()) == 0
                assert [F(-sign(e) * v, 2) for e, v in direction.items()] == [
                    F(-1, 2),
                    F(1, 2),
                ]
                cases += 1
    print(f"contrast: {cases} signed evaluations")


def widths():
    cases = 0
    for eps in (F(1), F(1, 7), F(1, 137)):
        f = (F(1, 3), F(1, 3) + eps / 4)
        for choices in product((F(0), F(1, 2), F(1)), repeat=4):
            s = [choices[i] * f[i] for i in (0, 1)]
            t = [choices[i + 2] * (1 - f[i]) for i in (0, 1)]
            lower = min(s) + min(t)
            upper = (
                1
                - min(f[i] - s[i] for i in (0, 1))
                - min(1 - f[i] - t[i] for i in (0, 1))
            )
            for i in (0, 1):
                point = s[i] + t[i]
                assert lower <= point <= upper
                assert upper - lower >= max(f) - min(f)
                # Opposite half slopes, segment magnified by 16.
                losses = (8 * (point - lower) / eps, 8 * (upper - point) / eps)
                assert min(losses) >= 0 and max(losses) >= 1
                cases += 1
    print(f"split intervals: {cases} retained-column tests")


def masks():
    assert 2 * 63**64 < 64**64
    n = 512
    d = comb(n + 1, 2)
    k = (d**24 - 1).bit_length()
    assert k <= n
    m = comb(k, 2)
    p = 2 * F(2, 3) ** m + m**2 * comb(m - 2, k) * F(5, 6) ** (m - 2 - k)
    assert p * 2 ** (k + 1) * (n + 2) ** (k + 2) < F(1, 2**100)
    print(f"mask union bound: n={n}, k={k}, below 2^(-100) for this k")


if __name__ == "__main__":
    complement()
    compensation()
    recenter()
    contrast()
    widths()
    masks()
