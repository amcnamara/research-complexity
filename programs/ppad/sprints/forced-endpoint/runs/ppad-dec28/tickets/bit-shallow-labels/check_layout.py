"""Finite comparisons with the pinned bit-simplex grid at synthetic points."""
from itertools import product

from layout import Layout, description, tiles


def row(names, fun, local=2):
    assert len(names) <= local
    table = [int(fun(*[(k >> j) & 1 for j in range(len(names))]))
             for k in range(1 << local)]
    return (tuple(names) + (0,)*(local-len(names)), tuple(table))


def value(rows, m, x):
    result = 0
    for names, table in rows:
        k = sum(((x >> (m-1-j)) & 1) << t for t, j in enumerate(names))
        result = 2*result + table[k]
    return result


def explicit(m, edges):
    # Canonical m-input tables for the small complete-grid tests.
    size = 1 << m
    s = list(range(size))
    p = s.copy()
    for u, v in edges:
        s[u], p[v] = v, u
    return [(tuple(reversed(range(m))), tuple((v >> i) & 1 for v in mapping))
            for mapping in (s, p) for i in reversed(range(m))]


def compare(m, k, net, rows, points, expected):
    data = description(m, k, rows)
    direct = Layout(m, k, direct=rows)
    for test, params in [(net, data), (direct, [])]:
        observed = test.batch(points, params)
        assert observed == expected, next((m, x, a, b) for x, a, b in
                                          zip(points, observed, expected) if a != b)
    return direct.costs()


def small():
    visits = 0
    for m, examples in (
            (1, [[(0, 1)]]),
            (2, [[(0, 2), (3, 1)], [(0, 1), (2, 3), (3, 2)]]),
            (3, [[(0, 4), (5, 6)], [(0, 6), (1, 5), (4, 7)]])):
        size = 1 << m
        side = 64*size
        net = Layout(m, m)
        net.costs()
        points = [(x, y) for x in range(side+1) for y in range(side+1-x)]
        for edges in examples:
            rows = explicit(m, edges)
            s = [value(rows[:m], m, x) for x in range(size)]
            p = [value(rows[m:], m, x) for x in range(size)]
            grid = tiles.check_mesh(s, p)
            compare(m, m, net, rows, points, [grid.get(pt, 0) for pt in points])
            visits += len(points)
    print(f"5 complete meshes, {visits} vertex checks per wiring mode")


def routed(m, shift):
    # Lanes across the middle, a rotation of suffix positions, and self or
    # two-sided padding in the tag-one sector. Both name fields are binary.
    def mapping(back):
        rows = [
            row((1, 0), (lambda tag, v: tag & v) if back else
                (lambda tag, v: tag ^ v ^ 1)),
            row((1,), lambda x: x)]
        for i in range(2, m):
            j = 2 + (i-2 + (-shift if back else shift)) % (m-2)
            rows.append(row((j,), lambda x: x))
        return rows
    return mapping(False) + mapping(True)


class Oracle:
    def __init__(self, rows, m):
        self.rows, self.m = rows, m

    def __getitem__(self, x):
        return value(self.rows, self.m, x)


def sparse():
    count = 0
    for m in (3, 4, 5, 8, 9, 17, 33, 65):
        M = 1 << m
        a, side = 24*M, 64*M
        net = Layout(m, 2)
        joint = net.costs()
        # Include all points of a two-lane crossing and both of its seams.
        i, j = M//2, M//4-1
        points = {(a+16*i+b, 1+16*j+c) for b, c in product(range(17), repeat=2)}
        # Borrow runs, far edges, an unused incoming column, a turn, collar.
        for u in (0, 1, j, M//4, i-1, i, M-1, M):
            for v in (0, 1, j, M//4, i-1, i, M-1, M):
                for b, c in ((0, 0), (7, 0), (8, 0), (0, 7), (0, 8),
                             (1, 15), (-1, 7), (7, -1), (8, 8), (11, 12)):
                    points.add((a+16*u+b, 1+16*v+c))
        for k in range(m+7):
            for d in (-1, 0, 1):
                w = (1 << k) + d
                points.update([(w, 0), (0, w), (w, side-w), (a+7, w), (w, 1)])
        points.update((a+k, 0) for k in range(5, 11))
        points = sorted((x, y) for x, y in points if min(x, y) >= 0 and x+y <= side)
        for shift in (0, 1, m-3):
            rows = routed(m, shift)
            s, p = Oracle(rows[:m], m), Oracle(rows[m:], m)
            assert p[0] == 0 and s[0] and p[s[0]] == 0
            assert all(tiles.ports(s, p, i, j))
            assert s[p[0]] != 0

            def expected(x, y):
                if y == 0:
                    return 1 + (x > a+7)
                if not (a <= x <= a+16*M and 1 <= y <= 1+16*M):
                    return 0
                # Deliberately take the opposite incident tile on internal seams.
                u = max(0, (x-a-1)//16)
                v = max(0, (y-2)//16)
                word = tiles.ports(s, p, u, v)
                return tiles.tile(word)[x-a-16*u, y-1-16*v]

            direct = compare(m, 2, net, rows, points, [expected(*pt) for pt in points])
            count += len(points)
        print(m, joint, "direct depth", direct["coord"], "direct bits", direct["bits"])
    print(count, "sparse tests per wiring mode")


if __name__ == "__main__":
    small()
    sparse()
