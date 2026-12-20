"""Independent finite checks for the projection lottery review."""
from fractions import Fraction as F
from itertools import product
from math import log2


def trim():
    # A rank-one symmetric positive kernel with dominated marginal.
    # Limit one oversized projected cell to its independent mass.
    t = F(9, 10)
    p = (F(11, 20), F(9, 20))
    x, y, z = t*p[0]**2, t*p[0]*p[1], t*p[1]**2
    assert x*z == y*y and x+y <= F(1, 2) and y+z <= F(1, 2)
    assert x > F(1, 4) >= max(y, z)
    assert F(1, 4)*z < y*y
    return x-F(1, 4)


def records():
    # Condition on one of the 255 nonempty subsets of three fair bits.
    # J maximizes prediction. Keep W_J exactly, including the failures.
    words = list(product(range(2), repeat=3))
    checks = 0
    failures = 0
    for mask in range(1, 256):
        row = [x for i, x in enumerate(words) if mask & (1 << i)]
        size = len(row)
        cnt, j, w = max((sum(x[j] == w for x in row), j, w)
                        for j in range(3) for w in range(2))
        failures += cnt < size
        new = {x: F(sum(y[j] == x[j] for y in row), 4*size) for x in words}
        assert sum(new.values()) == 1
        cost = sum(log2(F(1, size)/new[x]) for x in row)/size
        h = sum(a/size * log2(size/a) for a in (cnt, size-cnt) if a)
        assert abs(cost - (2 - log2(size) + h)) < 1e-12
        for side in range(3):
            if side == j:
                continue
            for v in range(2):
                assert sum(p for x, p in new.items() if x[side] == v) == F(1, 2)
                checks += 1
    return checks, failures


def flow(height):
    # Geometric weights give one test, even when a level is highly uneven.
    root = F(5, 7)
    total = F(0)
    square = F(0)
    d = [root]
    for level in range(1, height+1):
        e = [F((17*j*j + 13*j + level) % 31 - 15, 16)
             for j in range(1 << level)]
        weight = F(1, 1 << level)
        total += weight * sum(d[j//2]-z for j, z in enumerate(e))
        square += len(e) * weight**2
        d = e
    assert total == root - sum(d)/len(d)
    assert square == 1-F(1, 1 << height)
    return len(d)


def omitted():
    # Worst-case total supply discarded by the proposed upper.
    for d in (10000, 40000, 160000, 640000):
        eps = F(1, d**10)
        q = {i: eps*F(d)**(-i) for i in (-3, -2, -1, 1, 2, 3)}
        suspect = sum(x*y for i,x in q.items() for j,y in q.items() if i+j > 0)
        qi = F(1, d**15)
        suspect += qi*qi + 2*qi*(sum(q.values()) + eps)
        assert suspect <= 36*eps**2/d + 15*eps**2/d**2
        assert d * suspect**2 < eps**4


if __name__ == "__main__":
    print("Mass trimmed to break positive semidefiniteness", trim())
    print("Nonselected marginal tests, imperfect selected records", records())
    print("Leaf counts", [flow(h) for h in (1, 5, 10, 15)])
    omitted()
