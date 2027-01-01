"""Exact checks of the clipped layer inequality's inputs on mask sets."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def coordinate():
    for a, b in product(range(32), repeat=2):
        m = 2*a**3+b**3
        gap = 4*m*m-3*(a*a+b*b)**3-12*a**6
        assert gap == (a-b)**4*(a*a+4*a*b+b*b) >= 0


def rectangles():
    # Every row/column family on the three-bit cube under the iid law.
    n = 3
    pairs = [(sum((j == 1) << i for i, j in enumerate(t)),
              sum((j == 2) << i for i, j in enumerate(t)))
             for t in product(range(3), repeat=n)]
    families = [set(i for i in range(1 << n) if m >> i & 1)
                for m in range(1 << (1 << n))]
    N = len(pairs)
    sizes = [sum(x in f for x, y in pairs) for f in families]
    for f, a in zip(families, sizes):
        selected = [y for x, y in pairs if x in f]
        for g, b in zip(families, sizes):
            joint = sum(y in g for y in selected)
            assert joint**3 * N <= (a*b)**2


def exercise(rows, cols, m):
    n = len(rows)
    rank = sorted(range(n), key=rows.__getitem__)
    groups = [rank[i*n//m:(i+1)*n//m] for i in range(m)]
    assert max(map(len, groups))*m <= 2*n
    crossings = 0
    for y in cols:
        miss = 0
        for g in groups:
            small = y*rows[g[-1]] <= 1
            full = not small and y*rows[g[0]] >= 1
            if not (small or full):
                miss += 1
            for i in g:
                raw = rows[i]*y
                retained = raw if small else int(full)
                assert 0 <= retained <= min(1, raw)
                if small or full:
                    assert retained == min(1, raw)
        assert miss <= 1
        crossings += miss
    return crossings


def clipping():
    out = 0
    for r in (2, 3):
        masks = list(combinations(range(3*r), r))
        n = len(masks)
        vals = [Q(0), Q(1, 3), Q(1), Q(1), Q(3),
                Q(1, 10**120), Q(10**120), Q(2), Q(1, 2)]
        for offset in range(len(vals)):
            rows = [vals[(i+offset) % len(vals)] for i in range(n)]
            for m in (1, 2, 3, 5, 11, n):
                out += exercise(rows, vals, m)
        rows = [Q(2)**(i-n//2) for i in range(n)]
        out += exercise(rows, [Q(3, 2)/v for v in rows], 5)
    assert out


def margins(r):
    d = comb(3*r, 2)
    C = 32*d*(12*r+2)**2+2
    eta = Q(1, 2000*d)
    assert Q(26, C) <= eta
    assert Q(1, 86*d)-Q(6, C)-Q(9, 2)*eta >= Q(1, 200*d)
    prob = Q(comb(3*r, r)*comb(2*r, r), 3**(3*r))
    assert prob >= Q(1, (3*r+1)**2)


if __name__ == "__main__":
    coordinate()
    rectangles()
    clipping()
    for r in range(4, 1028):
        margins(r)
    print("1024 coordinate pairs, 65536 rectangles, 110 bucket controls, 1024 margins")
