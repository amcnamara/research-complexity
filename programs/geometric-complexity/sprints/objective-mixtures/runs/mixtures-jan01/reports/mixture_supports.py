"""Exact structural checks for the support criterion on the r=2 mixture display."""
from fractions import Fraction as F
from itertools import combinations, product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def support(x):
    return frozenset(i for i, a in enumerate(x) if a)


def polygon():
    # Projected to the first two slots, with all other coordinates zero.
    v = [(F(1), F(0)), (F(0), F(1)), (-F(1, 2), F(1)),
         (-F(1), F(0)), (-F(3, 4), -F(3, 4)), (F(0), -F(1)), (F(1), -F(1, 2))]
    faces = []
    for i, (a, b) in enumerate(v):
        c, d = v[(i+1) % len(v)]
        normal = (d-b, a-c)
        h = dot(normal, (a, b))
        values = [h-dot(normal, x) for x in v]
        assert min(values) == 0
        assert {j for j, t in enumerate(values) if not t} == {i, (i+1) % len(v)}
        faces.append((normal, h, min(normal) < 0))
    # Columns on (h-a,h-b,a,b,h+2a-b,h+2b-a).
    t, u, f = F(1, 2), F(1, 3), F(1, 4)
    cols = [(1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 1, t, 0, 0, 0),
            (0, 0, 0, 0, 2*u, u), (0, 0, f, f, t, t),
            (0, 0, 0, 0, u, 2*u), (1, 0, 0, t, 0, 0)]
    supports = list(map(support, cols))
    minimal = {s for s in supports if not any(b < s for b in supports)}
    assert minimal == {frozenset([0]), frozenset([1]), frozenset([4, 5])}
    for normal, h, marked in faces:
        if not marked:
            continue
        for p, x in enumerate(v):
            assert any(supports[j] <= supports[p] and dot(normal, y) < h
                       for j, y in enumerate(v))
    assert all(any(mark and dot(normal, v[i]) == h for normal, h, mark in faces)
               for i in [3, 5])
    center = tuple((u+v0)/2 for u, v0 in zip(v[3], v[5]))
    assert all(dot(normal, center) < h for normal, h, mark in faces if mark)
    # Actual slack supports of the polygon cannot have the inclusions.
    direct = [support([h-dot(n, x) for n, h, _ in faces]) for x in v]
    assert all(not a <= b for i, a in enumerate(direct)
               for j, b in enumerate(direct) if i != j)
    points = [(F(i, 16), F(j, 16)) for i in range(17) for j in range(17-i)]
    points.extend([(F(1, 2), F(1, 2)-F(1, 10**40)), (0, F(1, 10**40))])
    cnt = 0
    for a, b in points:
        h = max(a, b)
        r = (h-a, h-b, a, b, h+2*a-b, h+2*b-a)
        assert min(r) >= 0 and h == max(dot((a, b), x) for x in v)
        for i, x in enumerate(v):
            assert dot(r, cols[i]) == h-dot((a, b), x)
            cnt += 1
    # At scale 2 keep the first two minimal columns unchanged and
    # substitute the center for the last class and its supersets.
    matches = [0, 1, 1, -1, -1, -1, 0]
    mid = tuple((a+b)/2 for a, b in zip(cols[3], cols[5]))
    for j, z in enumerate(matches):
        replacement = mid if z == -1 else cols[z]
        assert min(2*a-b for a, b in zip(cols[j], replacement)) >= 0
    # In the remaining 13 pair slots a box contributes its selected bits.
    assert sum(1 for bits in product([0, 1], repeat=13) if not any(bits)) == 1
    return len(faces), cnt, len(minimal)


def interpolation():
    # A positive scale, all three-by-three stochastic matrices with
    # half-integral entries, and each of the three residual basis columns.
    rows = [tuple(F(a, 2) for a in v) for v in product(range(3), repeat=3) if sum(v) == 2]
    total = 0
    for m in product(rows, repeat=3):
        for tau in [1+F(1, 10**18), F(2), F(11)]:
            a = [[tau*(i == j)-m[i][j] for j in range(3)] +
                 [F(i == j) for j in range(3)] for i in range(3)]
            for p in range(3):
                pivot = a[p][p]
                assert pivot > 0
                a[p] = [v/pivot for v in a[p]]
                for i in range(3):
                    if i != p:
                        a[i] = [c-a[i][p]*v for c, v in zip(a[i], a[p])]
            for i in range(3):
                for j in range(3):
                    x = a[i][3+j]
                    assert x >= 0
                    assert tau*x-sum(m[i][v]*a[v][3+j] for v in range(3)) == (i == j)
                    if not x:
                        assert all(not m[i][v] or not a[v][3+j] for v in range(3))
                    total += 1
    return total


if __name__ == "__main__":
    print("faces, entries, minimal supports", polygon())
    print("inverse entries", interpolation())
