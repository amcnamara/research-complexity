"""Exact replay for the finite diagonal tests in cycles.md. Python 3.12+."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod


def paths_ok(a, d):
    """Check the proposed diagonal against simple cycles, including loops."""
    support = [i for i, v in enumerate(d) if v]
    for n in range(1, len(support) + 1):
        for subset in combinations(support, n):
            for tail in permutations(subset[1:]):
                seq = subset[:1] + tail
                if prod(a[i][j] for i, j in zip(seq, seq[1:] + seq[:1])) < prod(
                    d[i] for i in seq
                ):
                    return False
    return True


def witness(a, d):
    """Direct multiplicative potential on the support, or None."""
    s = [i for i, v in enumerate(d) if v]
    dist = {i: F(1) for i in s}
    for _ in range(len(s) - 1):
        dist = {
            j: min([dist[j]] + [dist[i] * a[i][j] / d[i] for i in s])
            for j in s
        }
    if not all(dist.values()):
        return None
    v = [dist.get(i, F(0)) for i in range(len(d))]
    u = [val / t if t else F(0) for val, t in zip(d, v)]
    if any(u[i] * v[j] > a[i][j] for i in s for j in s):
        return None
    return u, v


def check(a, d, expected=None):
    pair = witness(a, d)
    assert (pair is not None) == paths_ok(a, d)
    if expected is not None:
        assert (pair is not None) == expected
    if pair is not None:
        u, v = pair
        assert all(x >= 0 for x in u + v)
        for i, row in enumerate(a):
            assert u[i] * v[i] == d[i]
            assert all(u[i] * v[j] <= val for j, val in enumerate(row))


def ordered(n, eps):
    return [[eps ** ((j > i) - (j < i)) for j in range(n)] for i in range(n)]


def energy(a):
    """Energy at the uniform distribution."""
    return sum(
        min(F(1), a[i][j] * a[j][i] / (a[i][i] * a[j][j]))
        for i, j in product(range(len(a)), repeat=2)
    ) / len(a) ** 2


def replay():
    count = 0
    for upper in product((F(0), F(1, 2), F(2)), repeat=6):
        p = iter(upper)
        a = [[F(1) if i == j else next(p) for j in range(3)] for i in range(3)]
        for d in product((F(0), F(1, 2), F(1)), repeat=3):
            check(a, d)
            count += 1
    print(count, "support and cycle comparisons")
    for n in range(2, 7):
        e = F(1, n)
        for c in (F(0), e, F(1)):
            a = [[F(1) if i == j else c for j in range(n)] for i in range(n)]
            assert energy(a) == (1 + (n - 1) * c**2) / n
            check(a, [F(1)] + [c**2] * (n - 1), True)
        a = ordered(n, e)
        assert energy(a) == 1
        for pair in combinations(range(n), 2):
            check(a, [F(1) if i in pair else e for i in range(n)], True)
        check(a, [F(1)] * n, n == 2)
        for d in product((e**2, e, F(1)), repeat=n):
            if witness(a, d):
                assert sum(d) <= 2 + (n - 2) * e
        a = [[F(1), e, 1 / e], [1 / e, F(1), e], [e, 1 / e, F(1)]]
        for i in range(3):
            check(a, [e**3 if j == i else F(1) for j in range(3)], True)
        check(a, [F(1), F(1), e**2], False)
        assert energy(a) == 1
    print("ones, identity, small crosses, reciprocal triangles and orders checked")
    for n in range(3, 9):
        # One long directed cycle. Remove any one vertex to pass every shorter test.
        e = F(1, n)
        a = [[F(1) if i == j else e if j == (i + 1) % n else e ** (2 - n)
              for j in range(n)] for i in range(n)]
        assert energy(a) == 1
        for i in range(n):
            check(a, [F(j != i) for j in range(n)], True)
        check(a, [F(1)] * n, False)
    print("short-cycle truncation checked through order eight")


if __name__ == "__main__":
    replay()
