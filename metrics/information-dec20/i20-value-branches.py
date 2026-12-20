"""Exact rational checks. The anchor is implicit through the square of d."""
from fractions import Fraction as F
from itertools import product

B = F(81, 100)
TV = F(2, 5)


def dot(x, y):
    return sum((s*t for s, t in zip(x, y)), F(0))


def null(rows):
    rows = [list(map(F, r)) for r in rows]
    free, pivot = [], []
    width = len(rows[0])
    for i in range(width):
        j = len(pivot)
        k = next((k for k in range(j, len(rows)) if rows[k][i]), None)
        if k is None:
            free.append(i)
            continue
        rows[k], rows[j] = rows[j], rows[k]
        rows[j] = [v/rows[j][i] for v in rows[j]]
        for k in range(len(rows)):
            if k != j:
                rows[k] = [x-rows[k][i]*y for x, y in zip(rows[k], rows[j])]
        pivot.append(i)
    out = []
    for i in free:
        x = [F(0)]*width
        x[i] = F(1)
        for j, k in enumerate(pivot):
            x[k] = -rows[j][i]
        out.append(x)
    return out


def trial(m):
    size = 18*m
    base = [F(1, 4*size)]*size
    levels = []
    for i in range(m):
        grid = [F(4, 5)+F(18*i+j+1, 20*(size+1)) for j in range(18)]
        levels += grid[::2]+[B/t for t in grid[1::2]]
    gaps = [[B-x*y for y in levels] for x in levels]
    K = [[max(F(0), g) for g in row] for row in gaps]
    D = [[int(g > 0) for g in row] for row in gaps]
    margin = min(abs(g) for row in gaps for g in row)
    assert margin > 0
    vectors = [[1]*size, levels, [dot(row, base) for row in K],
               [dot(row, base) for row in D]]
    modes = []
    for i in range(m):
        r = 18*i
        lo, hi = [null([row[j:j+9] for row in vectors]) for j in (r, r+9)]
        assert min(len(lo), len(hi)) >= 5
        for x, y in product(lo, hi):
            value = dot(x, [dot(row[r+9:r+18], y) for row in K[r:r+9]])
            if value:
                v = [F(0)]*size
                v[r:r+18] = x+[-t/(2*value) for t in y]
                assert all(dot(row, v) == 0 for row in vectors)
                modes.append(v)
                break
        else:
            raise AssertionError("missing bilinear pairing")

    def form(matrix, x, y):
        return sum((w*dot(row, y) for w, row in zip(x, matrix) if w), F(0))

    for i, j in product(range(m), repeat=2):
        assert form(K, modes[i], modes[j]) == -int(i == j)
        if i != j:
            assert form(D, modes[i], modes[j]) == 0

    # Anchor mass 3/4. Its product with every tag is below B.
    slope = 1-F(1, 16)+form(D, base, base)
    delta = 1/(1000*m*max(F(1), max(abs(a) for v in modes for a in v)))
    rho = delta**2/slope
    assert rho < min(margin, F(1, 20000*m))
    tail = [[max(-z, F(0)) for z in row] for row in gaps]
    d2 = B-TV + form(tail, base, base)-delta**2
    mu = dot(levels, base)
    assert F(63, 100)**2 < d2 < F(66, 100)**2
    assert (mu+F(3, 4)*F(1, 2))**2 < d2 < (mu+F(3, 4)*F(63, 100))**2

    tags = [[q+delta*v for q, v in zip(base, vec)] for vec in modes]
    amin = F(1, 144*m)
    assert min(min(t) for t in tags) >= amin
    assert all(sum(t) == F(1, 4) and dot(t, levels) == mu for t in tags)
    for i, j in product(range(m), repeat=2):
        x, y = tags[i], tags[j]
        h = B-rho*int(i != j)
        # Exact mass from the active cut, adding all pairs touching the anchor.
        pos = [[max(F(0), h-s*t) for t in levels] for s in levels]
        excess = h*F(15, 16) - (d2-mu**2) + form(pos, x, y)
        assert excess == TV
        assert F(91, 100)-h < F(1, 2)*(1-F(66, 100))
        assert 1-2*F(88, 100)+h < (1-F(66, 100))**2

    L = int(m**3*(7+18*m*(size+1)/amin)/rho)+1
    assert m**3*(4+2*(1+6*m*(size+1)/amin))/L < rho
    print("classes", m, "tag pairs", (size+1)**2,
          "rho", rho, "primary bits", L)


if __name__ == "__main__":
    for k in (2, 3, 5):
        trial(k)
