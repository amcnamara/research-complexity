"""Exact finite costs for competing clocks and binary eight-position tests."""
from fractions import Fraction as F
from itertools import product
from math import comb


def grid(den):
    for i in range(den+1):
        for j in range(den-i+1):
            yield tuple(F(k, den) for k in (i, j, den-i-j))


rows = list(grid(5))
rows.append((F(1, 2**500), 1-F(1, 2**500), F(0)))
cells = absent = 0
for p, q, labels in product(rows, rows, (1, 2, 8)):
    if any(x and not y for x, y in zip(p, q)):
        continue
    for wi, (x, y) in enumerate(zip(p, q)):
        if not x:
            continue
        # Integrate directly at the unscaled clock, before conditioning
        # on the target winner. Each other label pays its target rate.
        cost = 1 + (labels-1)/x
        cost += sum(max(a/x, b/y) for i, (a, b) in enumerate(zip(p, q)) if i != wi)
        conditional = labels / cost / x
        ratio = x/y
        hazard = sum(max(0, ratio*b-a) for a, b in zip(p, q))
        assert conditional == F(labels, labels+hazard)
        assert 0 <= 1-conditional <= min(1, ratio/labels)
        cells += 1
        absent += any(a == 0 < b for a, b in zip(p, q))
print(cells, "conditional clock checks including", absent, "with proposal-only words")

assert 10**10 < 2**5 * 9**9 and 2*9**8 < 10**8
for n in (100, 200, 400, 800, 1600):
    ball = sum(comb(n, j) for j in range(n//10+1))
    near = F((1 << (n//2))*ball, 1 << n)
    far = F(comb(9*n//10, 8), comb(n, 8))
    assert far <= F(9, 10)**8 and near+far < F(1, 2)
print("5 finite half-rate bounds, all below success 1/2")
