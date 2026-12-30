"""Conditional mean comparison with exact fractions and nonunique optima.

Use the three-vertex support in tables.py and a separately paid segment.
The lifted graph is |beta|, |beta-t/2| <= 1. Its projected parameter is t.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

H = F(1, 4)
SLOPES = (-1, 0, 1)


def val(t, beta, j):
    return j*(beta-t)-abs(j)*H


def support(t, beta):
    return max(val(t, beta, j) for j in SLOPES)


def minimum(t):
    return max(F(0), abs(t)-1-H)


def group(points, scale):
    def avg(fn):
        return sum((mass*fn(t, b) for mass, t, b in points), F(0)) / total

    total = sum(mass for mass, _, _ in points)
    u, a = avg(lambda t, b: t), avg(lambda t, b: b)
    assert abs(a) <= 1 and abs(a-u/2) <= 1
    # scale * max(t,0) is independent of the completion coordinate.
    excess = avg(lambda t, b: support(t, b) - minimum(t))
    bare_gap = avg(lambda t, b: minimum(t)) - minimum(u)
    projected = bare_gap + scale*(avg(lambda t, b: max(t, 0)) - max(u, 0))
    count = 0
    for j, k in product(SLOPES, (0, 1)):
        if val(u, a, j) != support(u, a) or k*u != max(u, 0):
            continue
        paid = avg(lambda t, b: scale*(max(t, 0) - k*t))
        actual = avg(lambda t, b: support(t, b) - val(t, b, j)
                     + scale*(max(t, 0) - k*t))
        assert 0 <= actual - paid <= excess + projected - paid
        assert actual - paid == avg(support) - support(u, a)
        assert projected - paid == bare_gap
        assert (excess + projected) - actual == support(u, a) - minimum(u)
        count += 1
    assert count
    return count, int(excess > 0), int(projected > bare_gap)


def check():
    cases = nonoptimal = stripped = 0
    for choice, label, scale in product(range(4), range(4), (0, 1, 10**6)):
        cells = defaultdict(list)
        for i in range(-8, 9):
            t = F(i, 4)
            left = max(F(-1), t/2-1)
            right = min(F(1), t/2+1)
            best_lo = min(right, max(left, t-H))
            best_hi = max(left, min(right, t+H))
            beta = (best_lo, best_hi, (best_lo+best_hi)/2, left)[choice]
            assert isinstance(beta, F)
            assert abs(beta) <= 1 and abs(beta-t/2) <= 1
            assert minimum(t) <= support(t, beta)
            if choice < 3:
                assert minimum(t) == support(t, beta)
            cells[(0, i % 4, abs(i), i//4)[label]].append((1+i*i, t, beta))
        for points in cells.values():
            a, b, c = group(points, scale)
            cases += a
            nonoptimal += b
            stripped += c
    assert nonoptimal and stripped
    print('mean maximizers, groups with positive excess, positive offsets',
          cases, nonoptimal, stripped)


if __name__ == '__main__':
    check()
