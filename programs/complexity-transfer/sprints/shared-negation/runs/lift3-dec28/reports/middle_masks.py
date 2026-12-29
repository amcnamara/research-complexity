"""Finite checks for the middle weight reduction. No circuit hypothesis tested."""
from itertools import product
from math import comb


def check_indices():
    cases = live = wild = 0
    for n in range(1, 24):
        for h in range(1, min(n, 8) + 1):
            for g in range(1, h + 1):
                for x in range(n + 1):
                    p = n - g * (x // g)
                    m = x + p
                    assert n <= m < n + g
                    assert n - g < 2 * n - m <= n
                    for r in range(x + 1):
                        for R in range(r, n + 1 - x + r):
                            cases += 1
                            rank = r + p
                            d = m - rank
                            dual = R + n - rank
                            assert d == x - r and dual == R - r + n - p
                            qgood = max(0, n - rank) // h * h
                            assert qgood <= n
                            for q in range(0, n + 1, h):
                                t = R + q + 2 * h
                                l = max(0, q - h)
                                if dual >= t + h:
                                    j = t + h * ((dual - h - t) // h)
                                    assert t <= j <= 2 * n and j + h <= dual < j + 2 * h
                                    assert q != qgood
                                    wild += d >= l + 6 * h + 1
                                else:
                                    live += 1
                                    assert d < l + 5 * h
                                if q == qgood:
                                    assert dual + h <= t and d < l + 3 * h
                                    assert l == 0 or l + h <= d
    # If padding is ignored on the other side, a bad zero-row guess can pass.
    h = g = 2
    n = 8 * h
    x = n
    p = 0
    assert x - 0 > 6 * h and n - p >= 3 * h and 0 + h <= 2 * h
    assert wild
    return cases, live, wild


def check_maps():
    # Exact counts over the small binary linear maps by listing basis images.
    maps = 0
    for dim in range(5):
        for rows in range(5):
            miss = noninjective = first = total = moment = 0
            for images in product(range(1 << rows), repeat=dim):
                values = {0}
                for c in images:
                    values |= {c ^ z for z in values}
                total += 1
                miss += len(values) != 1 << rows
                noninjective += len(values) != 1 << dim
                first += 1 in values
                moment += (1 << dim) // len(values)
            assert total == 1 << (rows * dim)
            assert miss * (1 << dim) <= total * ((1 << rows) - 1)
            assert noninjective * (1 << rows) <= total * ((1 << dim) - 1)
            assert first * (1 << rows) <= total * ((1 << dim) - 1)
            assert moment * (1 << rows) == total * ((1 << rows) + (1 << dim) - 1)
            maps += total
    return maps


def check_counts():
    # For the two short-support estimates, including the marked column.
    count = 0
    for n in range(16, 100):
        for h in {1, n // 16}:
            M = 16 * n
            R = M + 2 * h
            K = M - n - h
            ball = sum(comb(2 * M + 1, j) for j in range(M // 32 + 1))
            assert ball < 1 << (M // 3)
            assert ball * (1 << (M // 2)) <= 1 << K
            assert ball * (1 << (R + M // 2)) <= 1 << (2 * M - 2 * n - h)
            count += 1
    return count


if __name__ == "__main__":
    print("configurations, possibly live, blocked with uncontrolled nullity", check_indices())
    print("linear maps", check_maps())
    print("short-support estimates", check_counts())
