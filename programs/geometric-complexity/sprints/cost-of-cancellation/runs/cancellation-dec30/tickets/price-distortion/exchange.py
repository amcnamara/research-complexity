"""Exact local certificates for the two-assignment exchange in box.md."""
from itertools import combinations, product
from math import comb


def test_swap(n):
    h = (n-2)//2
    # Central row zero, neighbors 1 through n-1 in increasing order.
    rows = range(n)
    sites = [(i, k) for i in rows for k in range(2*n-1)]
    slots = {(i, j): (i, 2*t+1) for i in rows
             for t, j in enumerate(x for x in rows if x != i)}
    local = [(a, b) for a, b in combinations(sites, 2)
             if a[0] == b[0] and b[1] - a[1] <= 2]
    cross = [(slots[i, j], slots[j, i]) for i, j in combinations(rows, 2)]
    pairs = local + cross
    assert len(sites) + len(pairs) == 13*comb(n, 2)

    def read(bits):
        return {**{v: int(v in bits) for v in sites},
                **{(a, b): int((a in bits) ^ (b in bits)) for a, b in pairs}}

    def aligned(labels):
        return {v for (i, _), v in slots.items() if i in labels}

    left = set(range(1, h+1))
    right = set(range(h+2, n))
    p = aligned(left | right)
    q = aligned({0})
    move = {slots[0, i] for i in left}
    a, b, c, d = map(read, (p, q, p ^ move, q ^ move))
    delta = {i: c[i]+d[i]-a[i]-b[i] for i in a}
    debt = {(slots[0, i], slots[i, 0]): -2 for i in left}
    expected = {(slots[0, h], slots[0, h+1]): 2, **debt}
    assert {k: v for k, v in delta.items() if v} == expected

    # A single mixed difference also recovers the full reciprocal sum.
    r, s, t, u = map(lambda w: read(aligned(w)),
                     ({0} | left, set(), {0}, left))
    mixed = {i: r[i]+s[i]-t[i]-u[i] for i in r}
    assert {k: v for k, v in mixed.items() if v} == debt
    return len(a)


def test_middle(n):
    h = (n-2)//2
    # Assign at most h summands to each of three coincident marks.
    assert 2*h + 3 <= 3*h
    counts = 0
    for row in product((0, 1), repeat=n-1):
        changes = sum(a != row[h] for a in row)
        breaks = sum(a != b for a, b in zip(row, row[1:]))
        assert changes <= h*breaks
        counts += 1
    return counts


if __name__ == "__main__":
    assert [x*a-x*b-a+a*b for x, a, b in product((0, 1), repeat=3)] == [
        0, 0, -1, 0, 0, -1, 0, 0]
    print("coordinates per difference over six hosts", sum(test_swap(n) for n in range(4, 16, 2)))
    print("middle corrections", sum(test_middle(n) for n in range(8, 16, 2)))
