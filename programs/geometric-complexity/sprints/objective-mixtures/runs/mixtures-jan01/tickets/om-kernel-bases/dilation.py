"""Exact direct r=1 checks, two different bases and two exceptional vertices."""

from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def check():
    words = [(s, t, *v) for s, t, *v in product((0, 1), repeat=5)]
    targets = [tuple(t-s*t+(s-t)*b for b in v) for s, t, *v in words]
    assert all(tuple(int(i == j) for i in range(3)) in targets for j in range(3))
    rows = [(F(i, 8), F(j, 8), F(8-i-j, 8)) for i in range(9) for j in range(9-i)]
    eps = F(1, 10**60)
    rows += [(F(1, 3)+z, F(1, 3)-z, F(1, 3)) for z in (eps, -eps, F(0))]
    mult = [1, 1, 2, 1]
    # Five shared row entries (p1,p2,p3,T0,T1) and four lift entries.
    first = [(0, 0, 0, 0, 1), (0, 0, 0, 1, 0),
             (0, 0, 0, 0, 2), (1, 1, 1, 0, 1)]
    count = ties = 0
    for p in rows:
        x = p[0]-p[1]
        values = (0, x, x/2, -1)
        loss = tuple(max(values)-v for v in values)
        assert (loss[2] == 0) == (x == 0)
        assert loss[3] >= 1
        ties += int(x == 0)
        if x > 0:
            assert -x+(2-eps)*loss[2] < 0
        a = (*p, loss[0], loss[1])
        for q in range(4):
            h = int(q == 1)
            coeff = (p[1-h]-p[h], 2*p[h], p[2])
            second = (2*(1-h), 2*h, 0, 0, 0)
            fixed = [first[q], second, (0, 0, 1, 0, 0)]
            shifted = (coeff[0]+mult[q]*loss[q], *coeff[1:])
            assert tuple(dot(a, j) for j in fixed) == shifted
            assert min(shifted) >= 0
            for g in targets:
                f = (g[1-h], F(g[0]+g[1], 2), g[2])
                assert dot(coeff, f) == dot(g, p)
                col = [dot(j, f) for j in zip(*fixed)]
                col += [(2-mult[q]*f[0])*int(i == q) for i in range(4)]
                assert min(col) >= 0
                assert dot((*a, *loss), col) == dot(g, p) + 2*loss[q]
                count += 1
    return len(rows), ties, count


if __name__ == "__main__":
    print("rows, ties, entries", *check())
