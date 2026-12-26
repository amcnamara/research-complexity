"""Finite controls for unrestricted opposed centers and common rank regions."""
from itertools import product
from math import comb


def common():
    tests = 0
    for m in range(1, 5):
        for y, r, t, ans in product((0, 1), range(m+1), range(m+1), (0, 1)):
            c, v = min(r, t) > 0, max(r, t) == m
            h, j = c or y, v and y
            if c and not v and ans != y:
                continue
            addr = 0 if not c else 1+int(v)
            bits = (c or h, c, c and (v or ans), c and v, c and v and j)
            assert bits == tuple(2*addr+y >= i for i in range(1, 6))
            if ans >= y:
                upper = (v or (h and ans), v, v and j)
                assert upper == tuple(2*v+y >= i for i in range(1, 4))
            if ans <= y:
                lower = (c or h, c, c and (j or ans))
                assert lower == tuple(2*c+y >= i for i in range(1, 4))
            tests += 1
    return tests


def maj(x, y, z):
    return int(x+y+z >= 2)


def individual():
    checks = failures = 0
    for n in range(7, 18):
        k = (n+1)//2
        Q, W = comb(n, 2), comb(k, 2)
        T = Q-(2*n-3*k+3)
        for d in range(2, min(Q-T, W)+1):
            rows = set()
            for x, y, g, w, t in product((0, 1), (0, 1), (0, 1), range(Q+1), range(d)):
                if w < W and g or w > T and not g:
                    continue
                f = maj(x, y, g)
                h = maj(x, y, w >= W)
                j = maj(x, y, w > T)
                assert j <= f <= h
                a = d-1 if j else t if h else 0
                if x != y and W <= w <= T:
                    assert a == t
                    rows.add((a, f))
                    failures += int((f == 0 and a > 0) or (f == 1 and a < d-1))
                else:
                    assert a == (d-1)*f
                checks += 1
            assert sorted(rows) == list(product(range(d), (0, 1)))
    return checks, failures


if __name__ == "__main__":
    print("common", common())
    print("individual and incompatible", individual())
