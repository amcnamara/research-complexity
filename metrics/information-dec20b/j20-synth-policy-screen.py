"""Fixed two-dimensional screen versus exact feedback recursion, integer arithmetic.

Matrices are numerators at a common denominator D, so at level t we
compare integers with D**t suppressed on both sides.
"""
from itertools import product
from random import Random


def dot(x, y):
    return x[0]*y[0] + x[1]*y[1]


def apply(a, x):
    return tuple(dot(row, x) for row in a)


def exact(maps, x, t):
    if not t:
        return abs(x[0])+abs(x[1])
    return max(sum(exact(maps, apply(a, x), t-1) for a in act)
               for act in maps)


def det(x, y):
    return x[0]*y[1] - x[1]*y[0]


def screen(maps, h, n):
    cols = [[sorted({apply(tuple(zip(*a)), u) for u in h}) for a in act]
            for act in maps]
    s = sorted({v for act in cols for choices in act for v in choices})
    u, v = max(product(s, repeat=2), key=lambda p: det(*p))
    if det(u, v):
        m = 8*n*len(maps[0])
        # Dual grid lifted by inverse transpose times positive determinant.
        grid = [(i*v[1]-j*u[1], j*u[0]-i*v[0])
                for i in range(-m, m+1) for j in range(-m, m+1)
                if max(abs(i), abs(j)) == m]
    else:
        if s == [(0, 0)]:
            return {(0, 0)}
        # In rank one either sign of a nonannihilating test suffices.
        grid = [max(s, key=lambda x: dot(x, x))]
    out = set()
    for x in grid:
        def best(points):
            return max(points, key=lambda y: dot(x, y))

        y = best(tuple(map(sum, zip(*(best(c) for c in act)))) for act in cols)
        out.update([y, (-y[0], -y[1])])
    return out


if __name__ == "__main__":
    z = ((0, 0), (0, 0))
    a = ((1, 0), (0, 0))
    b = ((0, 0), (0, 1))
    f = ((0, 0), (1, 0))
    c = ((1, 0), (0, 2**150))
    feedback = [[a, f], [b, b]]
    # At x=e1 feedback can obtain 4, a fixed action sequence at most 2.
    assert exact(feedback, (1, 0), 2) == 4
    assert max(sum(abs(t) for u in s for v in r
                   for t in apply(v, apply(u, (1, 0))))
               for s, r in product(feedback, repeat=2)) == 2
    tests = [feedback, [[z, z]], [[a, z]], [[f, z]], [[c, z]],
             [[a, b], [f, c]]]
    rng = Random(487)
    for _ in range(10):
        tests.append([[tuple(tuple(rng.randint(-3, 3) for _ in range(2))
                             for _ in range(2)) for _ in range(2)]
                      for _ in range(2)])
    count = zero = 0
    n = 4
    for maps in tests:
        h = set(product((-1, 1), repeat=2))
        for t in range(1, n+1):
            h = screen(maps, h, n)
            for x in product(range(-2, 3), repeat=2):
                target = exact(maps, x, t)
                val = max(dot(x, y) for y in h)
                assert val <= target and val*(2*n)**t >= target*(2*n-1)**t
                count += 1
                zero += int(target == 0)
    print(count, "exact feedback checks,", zero, "zero values")
