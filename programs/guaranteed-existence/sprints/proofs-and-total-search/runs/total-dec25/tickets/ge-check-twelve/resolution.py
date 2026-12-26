"""Fixed Resolution derivations for the regular interval component.

Ordinary clause polarity. Every pivot and every parent is prescribed by
the construction. The checks use no weakening or input identifications.
"""

from collections import Counter
from itertools import product

from inventory import regular


def interval_trace(n):
    intervals = [(i, i+d) for d in range(n) for i in range(n-d)]
    h = 2*len(intervals)
    coords = {v: (2*i+1, 2*i+2) for i, v in enumerate(intervals)}
    last = h
    steps = width = leaves = 0
    degree = Counter()
    inputs = set()
    known = set()
    tail = {i: i for i in range(1, h+1)}

    def fresh():
        nonlocal last
        last += 1
        return last

    def given(*lits):
        c = frozenset(lits)
        assert len(c) == len({abs(x) for x in c}) == 3 and c not in inputs
        degree.update(abs(x) for x in c)
        inputs.add(c)
        known.add(c)
        return c

    def derive(c, d, p):
        nonlocal steps, width
        assert c in known and d in known and p in c and -p in d
        r = (c - {p}) | (d - {-p})
        assert len(r) == len({abs(x) for x in r}) <= 6
        known.add(r)
        steps += 1
        width = max(width, len(r))
        return r

    def wire(u, v):
        t, a, b, c, d = [fresh() for _ in range(5)]
        edge = given(-u, v, -t)
        bc = derive(given(b, c, d), given(b, c, -d), d)
        ab = derive(bc, given(a, b, -c), c)
        pos = derive(ab, given(t, a, -b), b)
        neg = derive(given(t, -a, d), given(t, -a, -d), d)
        unit = derive(pos, neg, a)
        assert derive(unit, edge, t) == frozenset((-u, v))

    def arrow(x, y):
        return frozenset((-x, y))

    def join(x, y, z):
        assert derive(arrow(x, y), arrow(y, z), y) == arrow(x, z)

    def copy(x):
        nonlocal leaves
        leaves += 1
        r, leaf, s = tail[x], fresh(), fresh()
        tail[x] = s
        wire(r, leaf)
        wire(leaf, s)
        wire(s, r)
        if x != r:
            join(x, r, leaf)
            join(s, r, x)
        join(x, leaf, s)
        join(leaf, s, x)
        return leaf

    def restore(group, extra):
        renamings = []
        for lit in group:
            leaf = copy(abs(lit))
            renamings.append((leaf if lit > 0 else -leaf, lit))
        c = given(*[p for p, _ in renamings], *extra)
        for p, lit in renamings:
            c = derive(c, frozenset((-p, lit)), p)
        assert c == frozenset(group + extra)
        return c

    def lift(word):
        if len(word) == 2:
            pad = fresh()
            assert derive(restore(word, (pad,)), restore(word, (-pad,)), pad) == frozenset(word)
            return
        assert len(word) == 6
        u, v, w = [fresh() for _ in range(3)]
        c = restore(word[:2], (u,))
        c = derive(c, restore(word[2:3], (-u, v)), u)
        c = derive(c, restore(word[3:4], (-v, w)), v)
        c = derive(c, restore(word[4:], (-w,)), w)
        assert c == frozenset(word)

    def collapse(pair, rest):
        a, b = pair
        left = derive(frozenset((a, b)), frozenset((a, -b) + rest), b)
        right = derive(frozenset((-a, b) + rest), frozenset((-a, -b)), b)
        assert derive(left, right, a) == frozenset(rest)

    def odd(pair):
        a, b = pair
        return (a, -b), (-a, b)

    for i, j in intervals:
        x, y = coords[i, j]
        for forbidden in ((x, y), (-x, -y)):
            if i == j:
                lift(forbidden)
            else:
                a, b = coords[i, j-1], coords[i+1, j]
                for g in odd(b):
                    for f in odd(a):
                        lift(f + g + forbidden)
                    collapse(a, g + forbidden)
                collapse(b, forbidden)
    apex = coords[0, n-1]
    for forbidden in odd(apex):
        lift(forbidden)
    collapse(apex, ())
    assert frozenset() in known

    # Include the unused positive padding clauses in the same input.
    for x in range(1, last+1):
        assert 1 <= degree[x] <= 4
        for _ in range(4 - degree[x]):
            a, b, c, d, e = [fresh() for _ in range(5)]
            given(x, a, b)
            for i, j in product((a, b), (c, d, e)):
                given(*(t for t in (a, b, c, d, e) if t != i and t != j))
    assert len(degree) == last and set(degree.values()) == {4}
    unit_rules, inner = n+1, n*(n-1)//2
    assert (last, len(inputs)) == regular(h//2, {1: unit_rules, 3: inner})
    assert leaves == 8*unit_rules + 48*inner
    assert steps == 23*leaves - 2*h + 2*unit_rules + 42*inner + 3
    print("side", n, "variables", last, "clauses", len(inputs), "steps", steps, "width", width)


if __name__ == "__main__":
    for side in (2, 3, 4, 8):
        interval_trace(side)
