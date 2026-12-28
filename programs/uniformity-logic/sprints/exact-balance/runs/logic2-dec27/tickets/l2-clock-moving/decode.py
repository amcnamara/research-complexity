"""Stress separate error sets and finite population estimates with supplied bits."""

from itertools import combinations, product
from math import comb


def tests(u, n):
    # Threshold maps for a small instance with the same leaf-permutation rule.
    maps = []
    for size in (1, 2, 4):
        for offsets in combinations(range(n), size):
            counts = [sum((u >> (i ^ j)) & 1 for j in offsets) for i in range(n)]
            for t in range(1, size+1):
                maps.append(sum((v >= t) << i for i, v in enumerate(counts)))
    return maps


def minimax():
    n = 8
    codes = [tests(x, n) for x in range(1 << n)]
    w = len(codes[0])
    assert w == sum(d*comb(n, d) for d in (1, 2, 4))
    sep = min(max((a ^ b).bit_count() for a, b in zip(x, y))
              for x, y in combinations(codes, 2))
    assert sep > 2
    for x, code in enumerate(codes):
        # One wrong row in each report, no position clean across all maps.
        reports = [v ^ (1 << ((i + x) % n)) for i, v in enumerate(code)]
        score = [max((a ^ b).bit_count() for a, b in zip(g, reports)) for g in codes]
        assert score[x] == min(score) == 1 and score.count(1) == 1
    print("messages, maps, least max-distance in positions", len(codes), w, sep)


def seed_tests():
    pairs = 0
    for bits in range(1, 6):
        d = 4
        n = 1 << bits
        for i, j in combinations(range(d), 2):
            cnt = [0]*(n*n)
            for mask, raw in product(range(n), range(n << (d-1))):
                a = mask ^ ((raw >> i) % n)
                b = mask ^ ((raw >> j) % n)
                cnt[n*a+b] += 1
            assert set(cnt) == {1 << (d-1)}
            pairs += len(cnt)
    print("ordered output pair counts", pairs)


def grid_tests():
    checked = spoiled = 0
    # Profiles include equality with the threshold, equality at each margin,
    # and all possible empirical classifications of the near values.
    for q in (2, 4):
        width = q**6
        for x in range(q*width+1):
            center = x//q
            for i in range(max(1, center-1), min(width, center+1)+1):
                for error in (-1, 0, 1):
                    y = max(0, min(q*width, x+error))
                    if abs(x-i*q) <= 1:
                        spoiled += 1
                    else:
                        assert (x >= i*q) == (y >= i*q)
                    checked += 1
            assert 0 <= x - center*q < q
            assert sum(abs(x-i*q) <= 1 for i in {max(1, center), center+1}
                       if i <= width) <= (2 if q == 2 else 1)
    print("grid tests, free cases", checked, spoiled)


def column_tests():
    cases = 0
    for b in range(2, 120):
        q = 1 << b
        n = q**9
        for a in [0, 1, n//q**5-1, n//q**5, n//q**5+1, n]:
            e = n if a*q**5 > n else n//q
            assert q*e <= n + q**6*a
            assert a*q**5 > n or q*q**4*a <= n
            cases += 1
    print("column capacity checks", cases)


if __name__ == "__main__":
    minimax()
    seed_tests()
    grid_tests()
    column_tests()
