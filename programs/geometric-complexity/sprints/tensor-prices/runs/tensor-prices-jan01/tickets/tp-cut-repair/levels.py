"""Finite common-threshold partitions and order classes for levels.md."""

from itertools import combinations_with_replacement, product
from fractions import Fraction as F


def check_levels():
    # With h = 1, the three positive-side expressions before taking
    # both signs are 1/2, 5p-7/2, 5p-9/2. Include all wall values.
    orders = set()
    for h, p in [(1, F(j, 20)) for j in range(31)]+[(0, F(1)), (-1, F(100))]:
        a, b, c = F(h, 2), 5*p-F(7*h, 2), 5*p-F(9*h, 2)
        raw = (a, -a, b, -b, c, -c)
        levels = sorted(set(raw))
        orders.add((p == 0, tuple(levels.index(x) for x in raw)))
        assert 2 <= len(levels) <= 6
        assert levels == [-x for x in reversed(levels)]
        for s in levels:
            t = s-F(h, 2)
            assert t == s-a
            assert 4*h+t-5*p == s-b
            assert 4*h-t-5*p == -s-c
            for u in levels:
                assert -h-t-(u-F(h, 2)) == -s-u
    print("Observed order classes", len(orders))


def conflicts(r):
    # Enumerate all affine comparison walls at unit mass, exact endpoints
    # and interval representatives, including all coincident terminals.
    p0 = F(r*(r-1), 3*r*(3*r-1))

    def terminals(p):
        h = 1-p/p0
        xs = [h/2, 5*p-7*h/2, 5*p-9*h/2, h/2-5]
        return xs+[-x for x in xs]

    a, b = terminals(F(0)), terminals(F(1))
    assert len(set(b)) == 8
    walls = {F(0), F(1)}
    for i, j in product(range(8), repeat=2):
        first, last = a[i]-a[j], b[i]-b[j]
        if first*last < 0:
            walls.add(first/(first-last))
    levels = sorted(walls)
    reps = list(walls)+[(x+y)/2 for x, y in zip(levels, levels[1:])]
    def code(p):
        values = terminals(p)
        return p == 0, tuple(sorted(set(values)).index(x) for x in values)
    assert code(F(1)) in {code(p) for p in reps if p < 1}
    for p in reps:
        ts = sorted(set(terminals(p)))
        assert ts == [-x for x in reversed(ts)] and len(ts) <= 8
        assert all(s-terminals(p)[3] == 5+s-(1-p/p0)/2 for s in ts)
    print("r, conflict classes, internal walls", r, len(set(map(code, reps))), len(walls)-2)


def common():
    # Integer tenths. A grid vector is a nonincreasing sequence of
    # threshold probabilities, omitting the certain bottom level.
    n = 10
    half = (0, 1, 2, 3, 4, 5)
    vectors = [tuple(reversed(v)) for v in combinations_with_replacement(half, 5)]
    scores = (-9, -7, -1, 1, 7, 9)  # twice the levels at h=1, p=0
    rounded = {}
    for v in vectors:
        opp = [n-a for a in reversed(v)]
        def value(x, i):
            return scores[sum(a > i for a in x)]
        rounded[v] = [value(v, i)-value(opp, i) for i in range(n)]
    largest = F(0)
    for x, y in product(vectors, repeat=2):
        slack = max([0]+[a-b for a, b in zip(x, y)])
        hit = sum(a > b for a, b in zip(rounded[x], rounded[y]))
        assert hit <= 10*slack
        if slack:
            largest = max(largest, F(hit, slack))
    x, y = (5, 4, 3, 2, 1), (4, 3, 2, 1, 0)
    assert all(a > b for a, b in zip(rounded[x], rounded[y]))
    assert largest == 10
    print("Comparison pairs", len(vectors)**2, "maximum charge in this rounding", largest)


if __name__ == "__main__":
    check_levels()
    common()
    for r in (6, 7, 9, 12, 50):
        conflicts(r)
