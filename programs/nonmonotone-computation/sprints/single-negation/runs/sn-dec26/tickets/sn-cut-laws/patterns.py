"""Exact checks of the cap, support count and dyadic lower bound."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil

from build import law, independent, length


def constants(m):
    n = 4*m
    scale = Q((n-1)*(n+4), n)
    same = Q(n-2, 4*(n-1))
    other = Q(n, 4*(n-1))
    target = scale * same
    assert target == m + Q(1, 2) - Q(1, 2*m)
    assert scale * other == m + 1
    assert ceil(target) == m + 1
    assert ceil(Q((n-1)*(m+1), 2*m-1)) == 2*m+3
    assert (2*m+3)*(2*m-1) - (n-1)*(m+1) == m-2
    a = 2*m+3 - scale/2
    assert a == Q(3, 2) + Q(1, 2*m)
    assert (m+1-target, m+2-target) == (a-1, a)
    assert a-1 < 1
    if m >= 4 and m & (m-1) == 0:
        assert n % (m-1) != 0
    return scale, a


def small_control():
    # At N=8, N+7 is possible by splitting one draw of the 14-row solution.
    n, m = 8, 2
    scale, a = constants(m)
    rows = list(law(n))
    w, y = rows.pop()
    rows += [(w/2, y), (w/2, y)]
    assert len(rows) == n+7
    deficits = [1 - scale*p for p, _ in rows]
    assert all(x >= 0 for x in deficits)

    def measure(s):
        return sum(deficits[j] for j in s)

    universe = set(range(len(rows)))
    classes = {}
    for i in range(n):
        plus = {j for j, (_, z) in enumerate(rows) if z[i] > 0}
        low = len(plus) == 2*m+3
        small = plus if low else universe - plus
        assert len(small) == 2*m+3 and measure(small) == a
        key = (low, frozenset(j for j in small if deficits[j]))
        classes[key] = classes.get(key, 0) + 1
    for (s, x), (t, y) in combinations(classes, 2):
        overlap = measure(x & y)
        assert overlap in ({a-1} if s == t else {0, 1})
    for (s, x), c in classes.items():
        neighbors = [d for (t, y), d in classes.items() if s != t and not (x & y)]
        assert len(neighbors) <= 1 and c + sum(neighbors) == m-1
    assert n % (m-1) == 0
    print("Small control:", n, len(rows), len(classes), "classes")


def local():
    for u, v, a, b in product((0, 1), repeat=4):
        assert v*a + v*b + v*u <= v + a*b + u*a + u*b
    for m in range(2, 500):
        constants(m)
        for z in range(-4*m, 4*m+1, 4):
            assert z*(z+4) >= 0
    for q in range(2, 65):
        constants(1 << q)
    print("Cap and count coefficients checked for m=2..499 and powers 2^2..2^64")


def scales():
    for j in range(11):
        m = 1 << j
        if m >= 4:
            assert 4 * ceil(Q(m+2, 4)) == length(m)
        rows = independent(m)
        assert len(rows) == length(m)
        columns = [sum((b == 1) << i for i, b in enumerate(x))
                   for x in zip(*rows)]
        assert all(2*x.bit_count() == len(rows) for x in columns)
        assert all(4*(x & y).bit_count() == len(rows) for x, y in combinations(columns, 2))
    print("Dyadic sign moments checked for m=1..1024 at powers of two")


if __name__ == "__main__":
    small_control()
    local()
    scales()
