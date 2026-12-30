"""Exact fixed-polytope checks for simultaneous exposed ball approximations."""
from fractions import Fraction as Q
from itertools import product
from span import rank


def tangents():
    tests = 0
    for pivot in (4, -2, 6):
        h = abs(pivot)
        sign = 1 if pivot > 0 else -1
        def anchor(c):
            return 2*h*c, -sign*c*c
        def tip(c, t):
            x, y = anchor(c)
            return x+t*h, y-t*sign*c
        centers = {anchor(c) for c in range(-16, 17)}
        tips = {tip(c, t) for c in range(-16, 17) for t in (-1, 1)}
        for j in range(-16, 17):
            def exposed(vertices):
                reward = {(x, y): x*j+y*pivot for x, y in vertices}
                assert max(reward.values()) == h*j*j
                return {v for v, w in reward.items() if w == h*j*j}
            assert exposed(centers) == {anchor(j)}
            assert exposed(tips) == {tip(j, -1), tip(j, 1)}
            tests += 1
        for u in product((-14, -1, 0, 1, 14), repeat=4):
            columns = [[h*int(i == j) for j in range(4)]+[-sign*u[i]]
                       for i in range(4)]
            assert rank(columns) == 4
            assert all(sum(a*b for a, b in zip(row, (*u, pivot))) == 0
                       for row in columns)
    print("integer slopes", tests, "four-direction charts", 3*5**4)


def folds():
    points = {(Q(0), Q(0)), (Q(1), Q(1))}
    for p in range(1, 8):
        points = {(x/2+v, y/4+v)
                  for x, y in points for v in (0, 1-x)}
        m = 2**p
        assert points == {(Q(j, m), Q(j*j, m*m)) for j in range(m+1)}
        for j in range(m):
            t = Q(2*j+1, 2*m)
            chord = Q(j*j+(j+1)**2, 2*m*m)
            assert chord-t*t == Q(1, 4*m*m)
    print("folds and midpoint equalities through grid", m)


def boundary(n, m):
    # A grid cell clipped by a single halfspace has grid corners
    # and intersections on its edges. Use the positive orthant only.
    for j in product(range(m+1), repeat=n):
        slack = m*m-sum(x*x for x in j)
        if slack == 0:
            yield tuple(Q(x, m) for x in j)
        if slack > 0:
            for i, x in enumerate(j):
                if x < m and slack < 2*x+1:
                    p = [Q(a, m) for a in j]
                    p[i] += Q(slack, (2*x+1)*m)
                    yield tuple(p)


def shadows(y, z, m):
    n = len(y)
    dot = lambda u, v: sum(a*b for a, b in zip(u, v))
    norm = dot(z, z)
    assert norm == dot(y, y) and dot(z, y) == 0 and norm > 0
    table = set(boundary(n, m))
    assert all(1-Q(n, 4*m*m) <= dot(x, x) <= 1 for x in table)
    # Evaluate the exact support on a fixed rational mesh. A unique
    # affine winner witnesses a separate interval. Keep all exact ties.
    used = set()
    tie_count = 0
    for j in range(-8*m, 8*m+1):
        t = Q(j, 8*m)
        u = tuple(a+t*b for a, b in zip(y, z))
        price = tuple(map(abs, u))
        vals = {x: dot(x, price) for x in table}
        value = max(vals.values())
        assert (1-Q(n, 4*m*m))*norm*(1+t*t) <= value**2 <= norm*(1+t*t)
        winners = set()
        for x, val in vals.items():
            if val != value:
                continue
            choices = [(a,) if b > 0 else (-a,) if b < 0 else (a, -a)
                       for a, b in zip(x, u)]
            for signed in product(*choices):
                winners.add((dot(y, signed), dot(z, signed)))
        if len(winners) == 1:
            used.update(winners)
        else:
            tie_count += 1
    assert n*len(used)**2 >= m*m
    print("N M boundary forms ties", n, m, len(table), len(used), tie_count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    tangents()
    folds()
    shadows((1, 0), (0, 1), 16)
    shadows((3, -4), (4, 3), 32)
    shadows((1, 2, 2), (2, 1, -2), 8)
    shadows((1, 0, 0, 0), (0, 0, 1, 0), 4)
