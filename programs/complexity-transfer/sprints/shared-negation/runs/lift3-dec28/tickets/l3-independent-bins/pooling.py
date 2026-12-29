"""Finite controls for signed candidates with a shallow overlap condition."""
from itertools import product, combinations, combinations_with_replacement
from math import isqrt


def zeros(h, veto):
    # List minimal zeros, ignoring preceding states outside the grid.
    return {(i, j) for i, j in product(range(h), repeat=2)
            if (i, j) not in veto and (i == 0 or (i-1, j) in veto)
            and (j == 0 or (i, j-1) in veto)}


def small():
    h = 3
    grid = list(product(range(h), repeat=2))
    choices = []
    for a in combinations_with_replacement(range(h+1), h):
        v = {(i, j) for i, j in grid if j < a[h-1-i]}
        z = zeros(h, v)
        if len(z) <= 2:
            choices.append((v, z))
    tested = 0
    for size in range(1, 6):
        for pool in combinations(choices, size):
            z = set().union(*(x for _, x in pool))
            counts = [sum(t in v for v, _ in pool) for t in z]
            s = max(len(x) for _, x in pool)
            for r in range(1, 4):
                assert sum(c < r for c in counts) <= s*r
                tested += 1
    return tested


def candidate(h, cells, clip):
    def active(i, j, x, y):
        extra = i < x or j < y
        if clip == 0:
            return extra
        if clip == 1:
            return i <= x and extra
        if clip == 2:
            return j <= y and extra
        return i <= x and j <= y and extra
    v = {(i, j) for i, j in product(range(h), repeat=2)
         if any(active(i, j, x, y) for x, y in cells)}
    assert set(cells) <= zeros(h, v)
    return v, cells


def check(h, r, s, pool):
    hits = set().union(*(set(c) for _, c in pool))
    for v, c in pool:
        assert len(zeros(h, v)) <= s
        assert all(p not in v for p in c)
    assert all(sum(p in v for v, _ in pool) < r for p in hits)
    return len(hits)


def grouped():
    tests = 0
    for h in range(3, 15):
        for r in range(1, h//2+1):
            two = [candidate(h, [(i, 2*r-1-i)], 1 if i < r else 2)
                   for i in range(2*r)]
            assert check(h, r, 2, two) == 2*r
            one = [candidate(h, [(i, r-1-i)], 0) for i in range(r)]
            assert check(h, r, 1, one) == r
            tests += 2
        for s in range(3, h+1):
            for r in (1, 2, 3, h, 2*h, 5*h, 20*h, h*h):
                w = min(h, r, isqrt(r*s))
                t = max(1, w//8)
                pool = []
                for k in range(h-1, h+t-1):
                    row = [(i, k-i) for i in range(k-h+1, h)]
                    for p in range(0, len(row), s-2):
                        pool.append(candidate(h, row[p:p+s-2], 3))
                pool.sort(key=lambda c: -len(c[1]))
                for budget in (1, h, len(pool)):
                    actual = check(h, r, s, pool[:budget])
                    assert 100*actual >= min(budget*s, h*w)
                    tests += 1
    return tests


def selection():
    # All antichains on three ternary count coordinates.
    points = list(product(range(3), repeat=3))

    def le(p, q):
        return all(x <= y for x, y in zip(p, q))

    def visit(chosen, tail):
        yield chosen
        while tail:
            p, *tail = tail
            yield from visit(chosen+[p], [q for q in tail if not le(p, q)])

    count = 0
    for cells in visit([], points):
        count += 1
        for q in points:
            passed = [p for p in cells if le(p, q)]
            veto = any(p != q for p in passed)
            assert (bool(passed) and not veto) == (q in cells)
            if q in cells:
                assert passed == [q]
    return count


if __name__ == "__main__":
    print("small families and overlap budgets", small())
    print("grouped diagonal checks", grouped())
    print("ternary antichains", selection())
