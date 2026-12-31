"""Exact face incidences of a lifted interval and all menus on three faces."""
from fractions import Fraction as Q
from itertools import product

# The hidden coordinate can be positive exactly in the open interval.
# In order the maximizing-support dual rows are for x, 1-x and zero.
point = [(Q(0), Q(0)), (Q(1), Q(0)), (Q(1, 2), Q(1, 4))]
left = [(1, 1, 0), (1, 0, 1), (0, 0, 0)]


def slack(x, z):
    assert 0 <= z <= min(x, 1-x)
    return z, x-z, 1-x-z


right = [slack(*p) for p in point]
for i, j in product(range(3), repeat=2):
    x, _ = point[j]
    assert sum(a*b for a, b in zip(left[i], right[j])) == (x, 1-x, 0)[i]
    if i == j:
        assert all((a > 0) != (b > 0) for a, b in zip(left[i], right[j]))
assert right[0][0] == right[1][0] == 0 < right[2][0]

# All 3-by-3 binary incidence arrays and all loopless edge lists.
pairs = [(i, j) for i in range(3) for j in range(3) if i != j]
checked = 0
for code in range(1 << len(pairs)):
    menu = {(i, j) for k, (i, j) in enumerate(pairs) if code >> k & 1}
    reach = menu | {(i, i) for i in range(3)}
    for mid in range(3):
        reach |= {(i, j) for i, j in pairs if (i, mid) in reach and (mid, j) in reach}
    for tight in product(range(8), repeat=3):
        used = 0
        for i, j in menu:
            used |= tight[i] & ~tight[j]
        for i, j in reach:
            assert tight[i] & ~tight[j] & ~used == 0
        checked += 1
print("interval gap entries", 9, "menus with incidence arrays", checked)
