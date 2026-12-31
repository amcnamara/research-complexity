"""Finite checks of the scaled padding and second-difference rank in pairs.md."""
from fractions import Fraction as F
from itertools import combinations, product

from deletion import rank


def all_subsets(k):
    return [frozenset(i for i in range(k) if (m >> i) & 1) for m in range(2**k)]


def check_end(d, end):
    # A final data bit lies outside the shattered set. Its singleton is
    # the actual disjoint witness at the end and a hit at every start.
    pairs = list(map(frozenset, combinations(range(d), 2)))
    points = [frozenset()] + [frozenset([i]) for i in range(d+1)] \
        + list(map(frozenset, combinations(range(d+1), 2)))
    n0, r = len(points), len(pairs)
    starts = [(end ^ p) | {d} for p in pairs]
    # A box coordinate for each orientation and a twice-split simplex
    # coordinate for each small word. Include entries far below one.
    a = 2*(d+1) + 2*n0
    scale = 2*r*n0*a
    tiny = F(1, scale**3)
    rows, small, readings = [], [], []
    for z, A in enumerate(starts):
        c = 2**(z % 3 + 1) - 1
        assert len(A & {d}) == 1 and not end & {d}
        # On the box, each mismatching bit costs c before scaling.
        row = [F((1+scale)*c) * (int(i in A) == v) * ((i in end) != (i in A))
               for i in range(d+1) for v in (0, 1)]
        values = []
        for x in points:
            t = len(A & x) - len(end & x)
            h = c*t*(t+1)//2
            assert h >= 0
            values.append(h)
            row.extend(F(scale*h, n0)*s for s in (tiny, 1-tiny))
        assert sum(row) == (1+scale)*c*len(A ^ end) + F(scale*sum(values), n0)
        assert sum(row) >= 1
        rows.append(row)
        small.append([v if v >= 1 else 0 for v in row])
        readings.append([v/sum(row) for v in row])
    assert rank(rows) == rank(small) == rank(readings) == r
    assert any(0 < v < 1 for row in rows for v in row)
    for p, pair in enumerate(pairs):
        i, j = pair
        read = [0]*(2*(d+1))
        for x in points:
            value = n0*(int(x == pair) + int(not x)
                        - int(x == {i}) - int(x == {j}))
            read.extend([value, value])
        for z in range(r):
            sign = (-1)**len(pair & end)
            wanted = (z == p)*sign*scale*(2**(z % 3 + 1) - 1)
            assert sum(v*u for v, u in zip(read, rows[z])) == wanted
            assert abs(sum(v*u for v, u in zip(read, small[z])) - wanted) <= a*n0
    return r*r


def batches(r, a, count):
    # Each of count*r blocks has at least r eligible distinct recipients.
    paid = [0]*a
    for j in range(count):
        seen = set()
        for b in range(r):
            possible = {(j*j+2*b+l) % a for l in range(r)}
            chosen = min(possible-seen)
            seen.add(chosen)
            paid[chosen] += 1
        assert len(seen) == r
    assert a*sorted(paid, reverse=True)[r-1] >= count


if __name__ == "__main__":
    tests = sum(check_end(d, end) for d in range(2, 6) for end in all_subsets(d))
    print(tests, "exact paired readings before and after removing tiny terms")
    for r, extra in product(range(1, 25), range(8)):
        batches(r, r+extra, 43)
    print("192 batch checks")
