"""Finite bookkeeping and compatibility controls. Run with Python 3, no inputs."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def cells():
    # A root contributes c outside the tail and c-a eligible positions.
    # f marks missed votes. Include partial cells and uncovered names.
    cases = 0
    for c in range(2, 5):
        entries = [(a, f) for a in (0, 1) for f in range(c - a + 1)]
        for m in range(5):
            for config in product(entries, repeat=m):
                for u in range(6):
                    n = 1 + sum(2 * c - a for a, _ in config) + u
                    b = 1 + sum(c - a - f for a, f in config)
                    defects = [a for a, _ in config] + [1] * u
                    defects += [2] * sum(f for _, f in config)
                    d = sum(defects)
                    diag = sum(v * (v - 1) for v in defects)
                    cross = 2 * sum(x * y for x, y in combinations(defects, 2))
                    assert d == n + 1 - 2 * b
                    assert diag + cross == (n - 2 * b) * (n + 1 - 2 * b)
                    if not n % 2:
                        assert (diag + cross == 0) == (2 * b == n)
                    cases += 1
    return cases


def compatible(n):
    # All induced radius-one answers at centres 0 and 1. Local convention
    # is simple subcubic with no named isolate or winner constraints here.
    names = frozenset(range(n))
    pairs = list(combinations(names, 2))
    balls = [set() for _ in names]
    actual = set()
    for mask in range(1 << len(pairs)):
        g = [set() for _ in names]
        for i, (x, y) in enumerate(pairs):
            if mask >> i & 1:
                g[x].add(y)
                g[y].add(x)
        if any(len(xs) > 3 for xs in g):
            continue
        answers = []
        for x in names:
            inside = g[x] | {x}
            row = tuple(frozenset(g[y] & inside) if y in inside else None
                        for y in range(n))
            balls[x].add(row)
            answers.append(row)
        actual.add(tuple(answers[:2]))

    def ok(x, row, y, other):
        if row[y] is None:
            return True
        return row[y] == (other[y] & (row[x] | {x}))

    naive = extra = 0
    for p, q in product(*balls[:2]):
        if not (ok(0, p, 1, q) and ok(1, q, 0, p)):
            assert (p, q) not in actual
            continue
        naive += 1
        possible = all(any(ok(0, p, y, a) and ok(1, q, y, a)
                           and ok(y, a, 0, p) and ok(y, a, 1, q)
                           for a in balls[y]) for y in range(2, n))
        assert possible == ((p, q) in actual)
        extra += int(possible)
    assert extra == len(actual)
    assert naive > extra
    return naive, extra


def partial_laws():
    # Uniform single hit on each k-subset, with restriction to smaller
    # subsets. They agree on overlaps and cannot be coupled globally.
    for k in range(2, 11):
        n = k + 1
        laws = {}
        for top in combinations(range(n), k):
            for size in range(k + 1):
                for sub in combinations(top, size):
                    row = Counter(x if x in sub else None for x in top)
                    assert sum(row.values()) == k
                    assert laws.setdefault(sub, row) == row
        total = sum(Fraction(laws[x,][x], k) for x in range(n))
        for x, y in combinations(range(n), 2):
            assert laws[x, y] == Counter({x: 1, y: 1, None: k - 2})
        assert total == Fraction(n, k) > 1


if __name__ == "__main__":
    print("Cell counts", cells())
    for size in (4, 5):
        print("Centres at order", size, "pair only and after extra query", compatible(size))
    partial_laws()
    print("Incompatible global sums for levels 2 through 10")
