"""Exact checks on a pyramid over a cross-polytope, with a point negative body.
This file only tests the fixed control and the scalar polygon identities.
"""
from itertools import product
from fractions import Fraction


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def mul(t, x):
    return tuple(t * a for a in x)


def total(rows, zero):
    for row in rows:
        zero = add(zero, row)
    return zero


def score(u, x):
    return sum(a * b for a, b in zip(u, x, strict=True))


def rank(rows):
    pivots = {}
    for x in rows:
        y = tuple(map(Fraction, x))
        for i, a in enumerate(y):
            if not a:
                continue
            if i not in pivots:
                pivots[i] = mul(1 / a, y)
                break
            y = add(y, mul(-a, pivots[i]))
    return len(pivots)


def scalar():
    count = 0
    for bits in range(1, 8):
        top = 2**bits - 1
        # Lower half of the preceding parabola doubles by reflection.
        out = {(t, j*j + top*(t-j))
               for j in range((top+1)//2) for t in (j, top-j)}
        assert out == {(j, j*j) for j in range(top+1)}
        for b in (-2, 0, 3):
            for c in range(b-top+1, b+1):
                values = [(b-c)*j - j*(j-1)//2 for j in range(top+1)]
                assert [j for j, a in enumerate(values) if a == max(values)] == [b-c, b-c+1]
                count += 1
    return count


def control(h):
    # Vertices 0, v, w, and h opposite pairs along a common central section.
    n = h + 2
    zero = (0,) * n
    v, w, *unit = [tuple(int(j == i) for j in range(n)) for i in range(n)]
    dirs = unit + [add(add(v, w), mul(-1, x)) for x in unit]
    cols = [zero, v, w] + dirs
    assert rank(cols) == n
    ell = (0, -2) + (-1,) * h
    polygons = [[add(mul(j, x), mul(j*(j-1)//2-j, v)) for j in range(4)]
                for x in dirs]
    pieces = polygons + [[zero, w], [zero, mul(2, v)]]
    selected, checked = set(), 0
    for f in product((0, 1), repeat=h):
        u = (-1, 0) + tuple(-a for a in f)
        gaps = [-score(u, x) for x in cols]
        assert min(gaps) == 0 and max(gaps) == 1
        assert rank([x for x, g in zip(cols, gaps, strict=True) if g == 0]) == n - 1
        # Unique lexicographic winner in each summand certifies a vertex.
        def key(x):
            return score(u, x), score(ell, x)
        start = [max(p, key=key) for p in pieces]
        assert all(sum(key(x) == key(y) for x in p) == 1
                   for p, y in zip(pieces, start, strict=True))
        z = total(start, zero)
        assert z not in selected
        selected.add(z)
        for i, (x, g) in enumerate(zip(cols, gaps, strict=True)):
            end = list(start)
            if i == 2:
                end[-2] = w
            if i >= 3:
                end[i-3] = polygons[i-3][2-g]
            assert all(score(u, a) == score(u, b)
                       for a, b in zip(start, end, strict=True))
            end[-1] = mul(g, v)
            # Old positive component stays at zero. Only the interval pays.
            image = total(end, zero)
            assert image == add(x, z) and score(u, z) - score(u, image) == g
            checked += 1
    assert len(selected) == 2**h
    return len(selected), checked


if __name__ == "__main__":
    cases = [control(h) for h in range(1, 8)]
    print("integer slope tests", scalar())
    print("facets and vertices", sum(a for a, _ in cases),
          "columns", sum(b for _, b in cases))
