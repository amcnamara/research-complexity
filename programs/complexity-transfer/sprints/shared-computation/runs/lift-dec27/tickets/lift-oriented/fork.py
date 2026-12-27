"""Upward tables and independent one-coordinate AND/OR restrictions."""
from itertools import combinations, product
from generation import evaluate, layout

# Table bits in the order empty, left, right, both.
UP = (0, 8, 10, 12, 14, 15)
PROJ = (10, 12)


def domination(n):
    sites, labels = layout(n)
    full = (1 << sites)-1
    count = 0
    for rules in product(*([UP]*(sites-n) + [(0, 1)]*n)):
        word = sum(q << (4*v if v < sites-n else 3*(sites-n)+v)
                   for v, q in enumerate(rules))
        gen = evaluate(n, labels, word)[0]
        for p, q in ((0, 0), (0, 1), (1, 1)):
            if p or (q and gen & 1):
                a = 0 if p else gen
                assert (1-(a & 1)) <= p and q == 1
                assert all(not (a >> v & 1) or a & other or word >> j & 1
                           for j, (v, _, other) in enumerate(labels))
            else:
                b = full ^ gen if q else 0
                assert p == 0 and q <= b & 1
                assert all(not (word >> j & 1) or not (b >> v & 1) or b & group
                           for j, (v, group, _) in enumerate(labels))
            count += 1
    print("side", n, "upward inputs", count)


def path(a, b):
    """Left steps followed by right steps, including endpoints."""
    t, i = a
    s, j = b
    assert 0 <= j-i <= s-t
    return [(r, max(i, j-(s-r))) for r in range(t, s+1)]


def instance(n, first, second, is_or):
    t, i = first
    s, j = second
    h = s-t
    table = {}

    def put(site, rule):
        assert table.setdefault(site, rule) == rule

    def copy(points):
        for a, b in zip(points, points[1:]):
            put(a, PROJ[b[1]-a[1]])

    def reserve(site):
        r, k = site
        if r != n-1:
            for u in (k, k+1):
                put((r+1, u), 0 if u % 2 else 15)

    def combine(other):
        left = path((0, 0), first)
        right = path((0, 0), other)
        b = next(k for k in range(t) if left[k+1] != right[k+1])
        copy(left[:b+1])
        put(left[b], 14 if is_or else 8)
        copy(left[b+1:])
        copy(right[b+1:])

    reserve(second)
    if h == 0:
        reserve(first)
        combine(second)
    elif i < j < i+h:
        copy(path((0, 0), first))
        step = (i % 2) ^ is_or
        copy(path((t+1, i+step), second))
        put((t+1, i+1-step), 15 if is_or else 0)
    else:
        reserve(first)
        p = min(j, i-1) if j <= i else max(i+1, j-h)
        k = p if j <= i else p+1
        combine((t, p))
        copy([(t, p)] + path((t+1, k), second))

    assert first not in table and second not in table
    outcomes = {}
    for x, y in product((0, 1), repeat=2):
        assignment = dict(table)
        for (r, u), value in ((first, x), (second, y)):
            assignment[r, u] = value if r == n-1 else 8 | (value << (1+(u % 2)))
        levels = [assignment.get((n-1, u), 0) & 1 for u in range(n)]
        for r in reversed(range(n-1)):
            levels = [(assignment.get((r, u), 0) >> (levels[u]+2*levels[u+1])) & 1
                      for u in range(r+1)]
        assert levels[0] == (x | y if is_or else x & y)
        outcomes[x, y] = assignment
    for v in (first, second):
        assert (outcomes[0, 0][v] ^ outcomes[1, 1][v]).bit_count() == 1


def restrictions(n):
    free = [(n-1, 0), (n-1, n-1)]
    free += [(t, i) for t in range(n-1, 1, -2) for i in range(1, t)]
    assert len(free) == 2 + (n-1)**2//4
    count = 0
    for pair in combinations(sorted(free), 2):
        for gate in (0, 1):
            instance(n, *pair, gate)
            count += 1
    return count


if __name__ == "__main__":
    for side in range(1, 4):
        domination(side)
    print("two-coordinate restrictions", sum(restrictions(s) for s in range(2, 15)))
