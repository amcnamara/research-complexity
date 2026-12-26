"""Integer checks for the four-row reflection and the failed pairing."""

from itertools import combinations_with_replacement, product
from math import comb, prod


def weight(n, j):
    return comb(n, j) if 0 <= j <= n else 0


def rows(n):
    tests = 0
    # Empty, full, interval, or the complement of an interval.
    for u in range(n+2):
        for v in range(u, n+2):
            for outside, parity in product(range(2), repeat=2):
                support = [i for i in range(n+1) if (u <= i < v) != outside]
                total = sum(weight(n, i) * (1 if i % 2 == parity else -1)
                            for i in support)
                biggest = max((weight(n, i) for i in support if i % 2 == parity),
                              default=0)
                assert total <= biggest
                tests += 1
    return tests


def reflect(z):
    assert len(z) == 4 and sum(z) % 2 == 0
    return [sum(z)//2 - x for x in z]


def reflection(n):
    tests = 0
    B = weight(n, n//2)
    for parity in range(2):
        for j in combinations_with_replacement(range(parity, n+1, 2), 4):
            k = reflect(j)
            assert sum(x*x for x in j) == sum(x*x for x in k)
            assert sum(j) == sum(k)
            assert min(weight(n, x) for x in k) >= sum(weight(n, x) for x in j) - 3*B
            tests += 1
    return tests


def moments():
    even = [x for x in product((-1, 1), repeat=3) if prod(x) == 1]
    for j in [(2, 0, 4, 0), (1, 1, 3, 7)]:
        before = [[1]*4, *zip(*even), j]
        after = [reflect(z) for z in before]
        assert all(list(a) == [-t for t in b] for a, b in zip(before[1:4], after[1:4]))
        for i, k in product(range(5), repeat=2):
            assert sum(x*y for x, y in zip(before[i], before[k])) == sum(
                x*y for x, y in zip(after[i], after[k]))


def pairing():
    cells = [[] for _ in range(4)]
    for x in product(range(2), repeat=6):
        i, j = sum(x[:3]), sum(x[3:])
        cells[2*(i % 2) + j % 2].append(2*i*(j-i)-1)
    words = [sum(q > 0 for q in g) for g in cells]
    pairs = [sum(p+q > 0 for p, q in product(g, repeat=2)) for g in cells]
    assert words == [0, 3, 9, 3]
    assert pairs == [0, 33, 81, 69]
    assert all(p+q != 0 for g in cells for p, q in product(g, repeat=2))
    print("positive words", words, "positive pair sums", pairs)


if __name__ == "__main__":
    moments()
    print("row tests", sum(rows(n) for n in range(1, 42, 2)))
    print("reflections up to permutation", sum(reflection(n) for n in range(1, 42, 2)))
    pairing()
