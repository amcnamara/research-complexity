"""Exact small tests of the two-sided construction and terminal bank."""
from fractions import Fraction as F
from itertools import combinations, product


def vertex(rows):
    m = [list(map(F, row)) for row in rows]
    for j in range(len(m)):
        k = next((k for k in range(j, len(m)) if m[k][j]), None)
        if k is None:
            return None
        m[j], m[k] = m[k], m[j]
        m[j] = [v / m[j][j] for v in m[j]]
        for k in range(len(m)):
            if k != j:
                m[k] = [a - m[k][j] * b for a, b in zip(m[k], m[j])]
    return tuple(row[-1] for row in m)


def slacks(rows, p):
    return tuple(row[-1] - sum(a*b for a, b in zip(row, p)) for row in rows)


def square():
    # P=[-1,1]^2. W is the right support. E is the full top edge.
    # K={(1,0)}, L={(0,1)}. The touching matrix is [2,0] of rank one.
    # Coordinates t,a,b,x,y with x0=(a,b), x1=(x,y).
    c, d, eps = F(31, 32), F(1, 4), F(1, 4)
    assert 2*(1-c) < eps*c
    rows = [(-1, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 1),
            (-1, 1, 0, 0, 0, 0), (-1, -1, 0, 0, 0, 0),
            (-1, 0, -1, 0, 0, 0), (d-1, 0, 1, 0, 0, 0),
            (1, 0, 0, 1, 0, 1)]  # right facet, z=1-t-x
    k = eps / (1-eps)
    for u, v, h in [(-1, 0, 1), (0, 1, 1), (0, -1, 1),
                    (1, 0, 1+eps), (1, k, 1+k), (1, -k, 1+k)]:
        rows.append(((1-c)*h, c*u, c*v, u, v, h))
    verts = {p for eq in combinations(rows, 5)
             if (p := vertex(eq)) and min(slacks(rows, p)) >= 0}
    # Bounded by the two arm bounds. Check the projection and face supports.
    out = {(a+x, b+y) for _, a, b, x, y in verts}
    assert all(max(abs(u), abs(v)) <= 1 for u, v in out)
    assert set(product((-1, 1), repeat=2)) <= out
    start = [p for p in verts if p[1]+p[3] == 1]
    end = [p for p in verts if p[2]+p[4] == 1]
    assert start and end and all(t == a == b == 0 for t, a, b, _, _ in end)
    active = {i for i in range(len(rows)) if all(slacks(rows, p)[i] == 0 for p in start)}
    visible = {i for i in active if any(slacks(rows, p)[i] > 0 for p in end)}
    assert visible == {6}
    # Equal parts from bottom-right and top-right, realizing K.
    assert min(slacks(rows, (F(1, 2),)*2 + (F(-1, 2), F(1, 2), F(1, 2)))[7:]) > 0
    return len(verts), len(start), len(end)


def terminals(d, t):
    r = d.bit_length()
    bank = [(h, j) for h in range(t-1) for j in range(2, r-1)]
    q = len(bank)-1
    assert q >= 1
    disjoint = hits = 0
    for subset in range(1 << q):
        pattern = 1 + 2*subset
        counts = [sum(1 << j for k, (h, j) in enumerate(bank)
                      if h == g and (pattern >> k) & 1) for g in range(t-1)]
        # All data one, mask g is an initial segment, final mask empty.
        assert all(0 <= x <= d for x in counts)
        bits = [counts[h] >> j & 1 for h, j in bank]
        assert bits[0] == 1
        for mask in range(1 << q):
            picked = [x for i, x in enumerate(bits[1:]) if mask >> i & 1]
            value = bits[0] + (1-2*bits[0])*sum(picked)
            value += 2*sum(x*y for x, y in combinations(picked, 2))
            size = (subset & mask).bit_count()
            assert value == (1-size)**2
            disjoint += size == 0
            hits += value == 0
    assert disjoint == 3**q and hits == q*3**(q-1)
    return 4**q


if __name__ == "__main__":
    print("square vertices, starts and ends", square())
    print("terminal evaluations", sum(terminals(d, t) for d, t in ((30, 3), (62, 3), (30, 5))))
