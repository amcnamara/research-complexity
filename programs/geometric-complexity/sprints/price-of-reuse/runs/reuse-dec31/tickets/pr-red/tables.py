"""Exact controls for the diagonal bounds, with no optimization oracle."""
from fractions import Fraction as F
from itertools import product


def score(table, weights):
    n = len(weights)
    mass = sum(table[i][i] * wi for i, wi in enumerate(weights))
    den = sum(
        weights[i] * weights[j]
        * min(table[i][i] * table[j][j], table[i][j] * table[j][i])
        for i, j in product(range(n), repeat=2)
    )
    return mass, den


def controls():
    for k in range(1, 25):
        weights = [F(1, k)] * k
        for r in (0, 1, F(1, k)):
            table = [[1 if i == j else r for i in range(k)] for j in range(k)]
            mass, den = score(table, weights)
            assert mass == 1
            assert den == (1 + (k - 1) * r ** 2) * F(1, k)
            assert 1 / den >= (1 if r == 1 else F(k, 2))
    for d in range(2, 15):
        e = F(1, d)
        cycle = [[(1, e, 1 / e)[(j - i) % 3] for j in range(3)] for i in range(3)]
        assert score(cycle, [F(1, 3)] * 3) == (1, 1)
        assert cycle[0][1] * cycle[1][2] * cycle[2][0] == e ** 3
        assert F(3, 1) / (2 + e) > 1


def addition():
    # Rational weights may put all mass on a zero diagonal of either summand.
    count = 0
    for a, b in product(product(range(3), repeat=4), repeat=2):
        A, B = (t[:2] for t in (a, b))
        for w in ((0, 1), (1, 0), (1, 1), (F(2, 5), F(1, 7))):
            x, c = score((A, a[2:]), w)
            y, d = score((B, b[2:]), w)
            total = tuple(u + v for u, v in zip(a, b))
            z, f = score((total[:2], total[2:]), w)
            assert z == x + y and f >= c + d
            px = F(x * x, c) if c else 0
            py = F(y * y, d) if d else 0
            assert z * z <= (px + py) * f
            count += 1
    return count


if __name__ == "__main__":
    controls()
    print(f"Controls passed. Checked {addition()} sums with weights.")
