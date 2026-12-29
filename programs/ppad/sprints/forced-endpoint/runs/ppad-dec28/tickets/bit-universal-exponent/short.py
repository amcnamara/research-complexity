"""Test differing even orders with an extra fixed command on parity samples."""
from itertools import combinations, product
from math import prod


def project(point, family, j):
    return sum(prod(1 if point[i] == v else -1 for i, v in active)
               for words in family for active in combinations(words, j))


def audit(r, p, n):
    all_points = list(product(range(2), repeat=n))
    even = [x for x in all_points if sum(x) % 2 == 0]
    comparisons = failures = misses = 0
    for mode in range(8):
        family = [tuple((1 + (i+j) % (n-1), (i ^ (mode >> j)) & 1)
                        for j in range(r)) for i in range(n-1)]
        states = {x: [project(x, family, j) for j in range(1, r+1)]
                  for x in all_points}
        for x, terms in states.items():
            hits = sum(all(x[i] == v for i, v in words) for words in family)
            assert sum(terms) + len(family) == hits * 2**r
            if not hits and x[0]:
                misses += 1
                assert max(map(abs, terms)) * r >= len(family)
        for j in range(1, r+1):
            t = 2 * ((p+j-1)//j)
            for power in (t, t+2):
                full = sum(x[0] * states[x][j-1]**power for x in all_points)
                half = sum(x[0] * states[x][j-1]**power for x in even)
                if j*power+1 < n:
                    comparisons += 1
                    assert full == 2*half
                else:
                    failures += int(full != 2*half)
    return comparisons, failures, misses


if __name__ == "__main__":
    rows = [audit(3, 2, 9), audit(3, 3, 11)]
    print("equal moments, higher-order differences, misses",
          *[sum(column) for column in zip(*rows)])
