"""Count structural cases of the two low masks and the exceptional endpoint.

No circuit, linear system or large matrix is constructed. Checked quantities are
counts, unit deficits, guard intervals, votes and the small transversal model.
"""

from itertools import combinations
from math import isqrt


def ceiling_sqrt(k):
    return isqrt(k - 1) + 1


def fixture(P, g):
    M = 16 * P
    A, m, K, R = M + g - 1, M + 2 * g, 15 * P, P // 4
    c = 7 * g + 1
    length = P // (2 * c)
    W = A - K - R - c * length
    F = 2 * M - A - R - 2 * c
    assert length >= 3 and W >= P // 4 >= 2 * (g - 1)
    assert K + W + R + c * (length - 1) + 2 <= m
    assert A + R + 2 * c + F == 2 * M
    assert 3 * (2 * M + 1) < 256 * (M // 32)
    assert max(M // 4 - K, m - K - F + M // 4,
               2 * M + 3 - ceiling_sqrt(9 * M)**2) < -10
    for a in range(M, A + 1):
        # Contract the units and remove only spare directions.
        rank = K + R + W - (A - a) + c * (length - 1) + 1
        assert a - rank == 7 * g
        assert a - 1 - (rank - 1) == 7 * g  # break the unique changed block
        assert a - 1 - rank == 7 * g - 1  # break any other block
    n = 2 * M
    u = (n + 1).bit_length()
    r, p = ceiling_sqrt(20 * u), 16 * u + 1
    b = 7 * g + r
    d = b + 6
    q = g + b + d + 6
    assert 2 * u + 2 - (r - 2)**2 < -12
    assert 2 * u - 6 * p < -12
    assert (p << (2 * u + 12)) < (1 << (2 * p))
    half = r // 2
    assert 2 - half**2 < -12
    gap = q - (A + d - (M - 6 * g - 3 - half))
    assert gap == g + r + 4 - half
    assert (p * p << 10) < (1 << gap)
    assert d + 2 * q == 37 * g + 5 * r + 30
    return (K, R, c, length, W, F, u, r, p, d, q, gap)


def boundary():
    cases = hits = 0
    # At i=n the guard forces w=a. A full-support difference can occur
    # only on the unique promised superset of the maximum-size mask.
    for M in range(3, 11):
        for g in range(2, M + 2):
            A = M + g - 1
            n = 2 * M
            T = frozenset(range(A - 1)) | {n - 1}
            for a in range(M, A + 1):
                for i in range(n + 1):
                    s = sum(x < i for x in T)
                    for w in range(max(0, s + a - A), min(a, s) + 1):
                        cases += 1
                        assert 0 <= s - w <= A - a
                        hidden = s == A and w <= M
                        assert hidden == (i == n and w == a == M)
                        hits += hidden
    return cases, hits


def dual_arms():
    tests = unique = 0
    for r in range(1, 8):
        for bits in range(1 << r):
            for transversal in range(1 << r):
                tests += 1
                vanishes = all(((bits >> j) & 1) ^ ((transversal >> j) & 1)
                               == 0 for j in range(r))
                assert vanishes == (bits == transversal)
                unique += vanishes
    return tests, unique


def votes():
    cases = 0
    # Distinct honest map sets are allowed at the two lists.
    for p in (3, 5, 7, 9):
        h = p // 2 + 1
        for bad in range(h):
            for x in combinations(range(p), bad):
                for y in combinations(range(p), bad):
                    cases += 1
                    assert max(len(x), len(y)) < h
                    if 2 * bad >= h and set(x).isdisjoint(y):
                        assert len(set(x).union(y)) >= h
        for n in range(1, 12):
            for poison in range(p + 1):
                for trials in range(2 * n + 2):
                    observed = (trials if poison >= h else 0) >= n + 1
                    assert observed == (poison > p // 2 and trials > n)
    return cases


if __name__ == "__main__":
    print("first fixture", fixture(2**16, 16))
    checks = 0
    for exponent in (16, 17, 18, 22, 30, 64, 128, 256, 512, 1024):
        for g in {16, exponent, max(16, isqrt(exponent))}:
            for P in (2**exponent, 2**exponent + 16):
                fixture(P, g)
                checks += 1
    print("orders and widths", checks)
    print("live and exceptional", boundary())
    print("dual pairs and hits", dual_arms())
    print("paired vote failures considered", votes())
