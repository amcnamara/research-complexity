"""Finite witnesses for the two-axis argument. Only the standard library."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from math import log2


def grids(m, n):
    # Row i of the veto is 1 on a prefix of j. States 0 are the two
    # preceding steps, outside the law of the fresh indices.
    for pref in combinations_with_replacement(range(n+2), m+1):
        yield tuple(reversed(pref))


def check_grid(m, n):
    cells = list(product(range(1, m+1), range(1, n+1)))
    tests = 0
    for pref in grids(m, n):
        def b(i, j):
            return int(j < pref[i])
        drops = {(i, j) for i, j in cells if
                 not b(i, j) and b(i-1, j) and b(i, j-1)}
        assert len(drops) <= min(m, n)
        assert all(b(u, y) or b(x, v)
                   for (u, v), (x, y) in combinations(drops, 2))
        mixed = [b(i-1, j-1) - b(i, j-1) - b(i-1, j) + b(i, j)
                 for i, j in cells]
        assert sum(t == -1 for t in mixed) == len(drops)
        assert abs(sum(mixed)) <= 1
        assert 2 * len(drops) <= sum(map(abs, mixed)) + 1
        for a in grids(m, n):
            if not all(x <= y for x, y in zip(pref, a)):
                continue
            hits = {(i, j) for i, j in cells if b(i, j) == 0 and j < a[i]}
            left = {(i, j) for i, j in hits if not b(i-1, j)}
            right = {(i, j) for i, j in hits if not b(i, j-1)}
            assert len(hits) - len(left) - len(right) <= len(hits & drops)
            tests += 1
    return tests


def tv(p, q):
    return sum(abs(p[k]-q[k]) for k in set(p) | set(q))/2


def counts(width, fresh, sign):
    c = Counter()
    for step, value in enumerate(fresh):
        for p in range(width):
            c[p+sum(fresh[:step])+sign*value] += F(1, width*len(fresh))
    return c


def product_error():
    tests = 0
    for a, b in product(range(3, 18), repeat=2):
        x, y = (counts(a, [1, 3, 2], z) for z in (0, 1))
        u, v = (counts(b, [2, 1], z) for z in (0, 1))
        mix = Counter()
        independent = Counter()
        for i, j in product(set(x) | set(y), set(u) | set(v)):
            mix[i, j] = (x[i]*v[j]+y[i]*u[j])/2
            independent[i, j] = (x[i]+y[i])*(u[j]+v[j])/4
        assert tv(mix, independent) == tv(x, y)*tv(u, v)/2
        tests += 1
    return tests


def words():
    # All strictly increasing 2 by 3 arrays with three-bit entries.
    m, n = 2, 3
    tests = 0
    for rows in product(combinations(range(8), n), repeat=m):
        if not all(a < b for a, b in zip(*rows)):
            continue
        mixed = 0
        for p in range(3):
            bits = [[(x >> p) & 1 for x in r] for r in rows]
            across = any(len(set(r)) > 1 for r in bits)
            down = any(len(set(c)) > 1 for c in zip(*bits))
            mixed += int(across and down)
        assert m*n <= 2**(3+mixed)
        tests += 1
    # An additive diagonal word needs joint bits at every growing order.
    for t in range(1, 9):
        m = 2**t
        v = [[i+j for i in range(m)] for j in range(m)]
        for p in range(t+1):
            assert {0, 1} == {(x >> p) & 1 for x in v[-1]}
        assert log2(2*m) == t+1
    return tests


def diagonal():
    trials = 0
    for m, n in product(range(1, 26), repeat=2):
        steps = [3+(i % 4) for i in range(m+n)]
        w = max(steps)
        for r in range(1, min(m, n)+1):
            cap = w*(m+n-r-1)
            hits = 0
            for i in range(1, m+1):
                for j in range(1, n+1):
                    tail = steps[i:m]+steps[m+j:]
                    total = sum(tail) + sum(w-x for x in tail)
                    hit = total == cap
                    assert hit == (i+j == r+1)
                    hits += hit
            assert hits == r
            trials += 1
    return trials


if __name__ == "__main__":
    print("veto/acceptance pairs", check_grid(4, 4))
    print("product corrections", product_error())
    print("ordered transcript grids", words())
    print("equalized complementary diagonals", diagonal())
