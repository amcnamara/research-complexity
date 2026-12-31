"""Exact checks of the necessary conditions on a triangular charge."""

from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def crossing():
    # Two diagonal prices and columns. Only indices 0 and 1 are tested.
    count = 0
    for u, v, x, y, h, z in product(range(4), repeat=6):
        if h + u * y + z:
            continue
        assert (u * x > 0) + (v * y > 0) <= 1
        count += 1
    return count


def packing_average():
    # Exact probability of a positive entry surviving the selected zeros.
    checks = 0
    for b in (8, 10, 16, 20, 32):
        delta = F(8, b)
        for n in range(b + 1, 8 * b):
            select = F(b, 2 * n)
            for zeros in range(n // b + 1):
                survive = select * (1 - select) ** zeros
                assert survive >= F(b, 4 * n)
                assert survive * delta * n >= 2
                checks += 1
    return checks


def stress():
    # A positive array of coordinates with separated ratios. Test signed
    # functionals on these coordinates. No polytope or optimization is needed.
    z = [1 << (64 * j) for j in range(6)]
    X = [(1, x, x * x) for x in z]
    d, h, q = 3, 128, 1 << 62
    pairs = list(combinations(range(d), 2))
    b = len(pairs)
    eps = F(d, h)
    lam = F(1, 1 << (b + 1))
    beta = F(2 * d * h, isqrt(q))
    assert eps <= F(1, 32) and b * beta <= lam / 16
    for a, t in pairs:
        assert all(u[a] * v[t] > q * u[t] * v[a] for u, v in zip(X, X[1:]))

    rows = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for x in z:
        rows.extend([(x * x, -2 * x, 1), (x * x + 1, -2 * x, 1),
                     (x * x, x, 1), (x, 1, 0)])
    rows += [(x * y, -x - y, 1) for x, y in zip(z, z[1:])]
    tests = 0
    max_bad = zero_bad = near_bad = 0
    for coeff in rows:
        a = [sum(u * v for u, v in zip(coeff, col)) for col in X]
        assert min(a) >= 0
        bad = {}
        for j, col in enumerate(X):
            terms = [abs(u * v) for u, v in zip(coeff, col)]
            s, t = sorted(range(d), key=lambda k: -terms[k])[:2]
            if terms[t] * h >= terms[s]:
                bad[j] = tuple(sorted((s, t)))
                zero_bad += a[j] == 0
                near_bad += 0 < a[j] * h < terms[s]
            else:
                assert (1 - eps) * terms[s] <= a[j] <= (1 + eps) * terms[s]
        assert len(set(bad.values())) == len(bad)
        max_bad = max(max_bad, len(bad))
        total = [F(0)] * len(z)
        for flags in product((0, 1), repeat=len(z)):
            selected = [j for j in bad if flags[j]]
            for test in list(range(d)) + pairs:
                if isinstance(test, int):
                    values = [col[test] for col in X]
                    factor = (1 - eps) * abs(coeff[test]) * F(2) ** (len(bad) - b)
                    if selected:
                        factor = 0
                else:
                    s, t = test
                    values = [isqrt(col[s] * col[t]) for col in X]
                    assert all(v * v == col[s] * col[t] for v, col in zip(values, X))
                    factor = 0
                    if len(selected) == 1 and bad[selected[0]] == test:
                        j = selected[0]
                        factor = F(a[j], values[j]) * F(2) ** (len(bad) - b - 1)
                        for k in range(len(z)):
                            if k not in bad:
                                assert a[j] * values[k] <= beta * a[k] * values[j]
                for k, val in enumerate(values):
                    cell = factor * val * flags[k]
                    assert 0 <= cell <= a[k]
                    total[k] += cell
                    tests += 1
        for k in range(len(z)):
            expected = total[k] / (2 ** len(z))
            assert abs(expected - lam * a[k]) <= lam * a[k] / 8
            if k in bad:
                assert expected == lam * a[k]
    assert max_bad >= 2 and zero_bad and near_bad
    return tests, max_bad, zero_bad, near_bad


if __name__ == "__main__":
    print("Cross zeros", crossing())
    print("Packing probabilities", packing_average())
    print("Cells, most exceptions in one row, exact zeros, near cancellations", *stress())
