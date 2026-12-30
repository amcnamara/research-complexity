"""Adversarial tests on the full sign list with bank blocks of lengths 2 and 3.

This stresses the algebra at larger erasure rates than the asymptotic construction.
Only a two-label group is enumerated for recovery. A four-label group loses rank.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb


def matrix(f):
    return tuple(tuple(f(i, j) for j in range(5)) for i in range(5))


identity = matrix(lambda i, j: int(i == j))
words = list(product((-1, 1), repeat=5))


def mul(a, b):
    return matrix(lambda i, j: sum(a[i][k] * b[k][j] for k in range(5)))


def invert(a):
    rows = [[Q(t) for t in u + v] for u, v in zip(a, identity)]
    for i, row in enumerate(rows):
        # All Gram matrices used here must be positive definite.
        assert row[i] > 0
        rows[i] = [t / row[i] for t in row]
        for j in range(5):
            if j != i:
                c = rows[j][i]
                rows[j] = [v - c * w for v, w in zip(rows[j], rows[i])]
    return tuple(tuple(row[5:]) for row in rows)


def inside(a, x):
    return a[:2] == x[:2] and sum(i * j for i, j in zip(a[2:], x[2:])) > 0


removed = {x: frozenset(a for a in words if inside(a, x)) for x in words}
# The true one-bank moments, computed without the diagonal formula.
moment = {a: tuple(Q(sum(x[i] for x in words if inside(a, x)), 32)
                   for i in range(5)) for a in words}
scale = (Q(1, 8),) * 2 + (Q(1, 16),) * 3
for a in words:
    assert len(removed[a]) == 4
    assert moment[a] == tuple(v * z for v, z in zip(a, scale))


@cache
def check_side(erased):
    keep = set(words) - erased
    gram = matrix(lambda i, j: sum(a[i] * a[j] for a in keep))
    actual = matrix(lambda i, j: sum(a[i] * moment[a][j] for a in keep))
    inverse = invert(gram)
    # If the moment is D a, the reconstruction map before inversion is G D.
    correct = matrix(lambda i, j: inverse[i][j] / scale[i])
    reversed_order = matrix(lambda i, j: inverse[i][j] / scale[j])
    assert mul(correct, actual) == identity
    return mul(reversed_order, actual) != identity


def check_groups():
    failures = 0
    tests = list(product((0, 1), words))
    for first, second in product(tests, repeat=2):
        erased = [frozenset(), frozenset()]
        for side, x in (first, second):
            erased[side] |= removed[x]
        # The surviving grid factors exactly. The two identities tensor to I,
        # with one overall coefficient 1/4 for the target I/4.
        left, right = map(check_side, erased)
        failures += left or right
    assert failures > 0
    print(len(tests)**2, "two-label tests,", check_side.cache_info().currsize,
          "distinct one-bank erasures,", failures, "tests with a wrong one-bank inverse")

    # Four aligned left choices erase every left name with equal first two signs.
    aligned = [(a, a, b, b, b) for a, b in product((-1, 1), repeat=2)]
    survivors = set(words) - set().union(*(removed[x] for x in aligned))
    assert len(survivors) == 16
    assert all(moment[a][0] + moment[a][1] == 0 for a in survivors)
    print("four aligned choices destroy the (1,1,0,0,0) direction")


def check_cells():
    for side, fixed in product(range(2), repeat=2):
        target = [1, 1]
        target[side] -= fixed
        moment = Q(0)
        for x, y in product(range(2), repeat=2):
            cell = int([x, y] == target)
            if (x, y)[side] == fixed:
                assert cell == 0
            value = (1 - 2 * fixed) * cell
            assert value == ((x - fixed) * y if side == 0 else x * (y - fixed))
            moment += Q(value * (2 * x - 1) * (2 * y - 1), 4)
        assert moment == Q(1, 4)
    print("16 binary cell cases")


def check_caps():
    cases = 0
    for m in (128, 129, 191, 255, 256, 257, 511, 512):
        tail = [0] * (m + 2)
        for t in range(m, -1, -1):
            tail[t] = tail[t + 1] + comb(m, t)
        for size in range(1, m + 1):
            # Pinned binomial threshold, no floating point.
            j = next(t for t, v in enumerate(tail) if v * 256 * size <= 2**m)
            assert j <= 3 * m // 4 and tail[j] * 1024 * size > 2**m
            # Alternative strict-majority partition.
            k = (256 * size - 1).bit_length()
            t = m // k
            t -= 1 - t % 2
            pairs, single = divmod(m - k * t, 2)
            parts = [t + 2] * pairs + [t + 1] * single + [t] * (k - pairs - single)
            assert len(parts) == k and sum(parts) == m and max(parts) * k <= 2 * m
            alpha = Q(1)
            for u in parts:
                positive = (2**u - (comb(u, u // 2) if u % 2 == 0 else 0)) // 2
                alpha *= Q(positive, 2**u)
                delta = Q(comb(u - 1, u // 2), positive)
                assert delta**2 * (6 * m) >= k
            assert Q(1, 1024 * size) < alpha <= Q(1, 256 * size)
            cases += 1
    print(cases, "cap thresholds and majority partitions")


if __name__ == "__main__":
    check_groups()
    check_cells()
    check_caps()
