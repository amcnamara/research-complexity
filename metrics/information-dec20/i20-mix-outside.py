"""Finite separation and spacing controls with an exact integer norm."""
from itertools import combinations, combinations_with_replacement, permutations
from decimal import Decimal as D, getcontext
from math import prod

getcontext().prec = 90
alpha = D(2) ** (D(1)/5)
t = [alpha**i for i in range(5)]
v = [1/prod(t[i]-t[j] for j in range(5) if j != i) for i in range(5)]
for i in range(5):
    assert abs(sum(x**i*w for x, w in zip(t, v))-int(i == 4)) < D("1e-78")


def norm(c):
    # Columns of multiplication on the power basis, reducing a^5=2.
    m = [[c[(i-j) % 5] * (2 if i < j else 1) for j in range(5)]
         for i in range(5)]
    return sum(sign*prod(m[i][j] for i, j in enumerate(order)) for sign, order in perms)


perms = [((-1)**sum(x > y for x, y in combinations(order, 2)), order)
         for order in permutations(range(5))]
n = 5
a = (4*n)**8*(20*n+n*n)
rows = list(combinations_with_replacement(range(5), n))
sums = [sum(t[i] for i in row) for row in rows]
for i, j in combinations(range(len(rows)), 2):
    c = [rows[i].count(k)-rows[j].count(k) for k in range(5)]
    assert norm(c) != 0
    assert abs(sums[i]-sums[j]) >= D(1)/(4*n)**4
for row, s in zip(rows, sums):
    diag = sum(t[i]**2 for i in row)
    off = sum(t[i]*t[j] for i, j in combinations(row, 2))
    for target in sums:
        left = -a*(s-target)**2
        right = a*(2*s*target-diag-2*off-target**2)
        assert abs(left-right) < D("1e-70")
        assert s == target or left <= -20*n-n**2
print(len(rows), "types", len(rows)*(len(rows)-1)//2, "norms", len(rows)**2, "scores")
