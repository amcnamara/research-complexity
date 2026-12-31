"""Finite checks of the adjacency proof and the two families of minors."""
from itertools import combinations, product


def configurations(n):
    return tuple(product((0, 1), repeat=n))


def moment(s, v):
    n = len(s)
    rows = [list(s)] + [[0]*n for _ in s]
    for i in range(n):
        rows[i+1][i] = s[i]
    for (i, j), t in zip(combinations(range(n), 2), v, strict=True):
        rows[i+1][j] = rows[j+1][i] = t
    return rows


def vanishes(rows, a):
    return all(sum(t*u for t, u in zip(row, a, strict=True)) == 0 for row in rows)


def minors(n):
    pairs = list(combinations(range(n), 2))
    alphabet = (-1, 0, 1)
    count = low = 0
    for s in product(alphabet, repeat=n):
        for v in product(alphabet, repeat=len(pairs)):
            rows = moment(s, v)
            small = all(rows[i+1][j]**2 == s[i]*s[j] and
                        s[i]*rows[i+1][j] == s[i]*s[j]
                        for i, j in product(range(n), repeat=2))
            radial = all(rows[i+1][j] == (s[j] if s[i] else 0)
                         for i, j in product(range(n), repeat=2))
            assert small == radial
            if n == 3 and not small:
                for signs in product((-1, 1), repeat=n):
                    grid = product(*(range(t, 4*t, t) for t in signs))
                    assert sum(vanishes(rows, a) for a in grid) <= 3**(n-2)
            count += 1
            low += small
    return count, low


def slice_test(n, b):
    # Image of the second hypersimplex. Inside x, incident slopes are
    # indexed by a second word y. A tie y,z supplies an internal direction.
    words = configurations(n)
    pairs = tuple(combinations(range(n), 2))
    checks = 0
    for a in product(range(1, b+1), repeat=n):
        levels = {}
        for x in words:
            levels.setdefault(sum(i*j for i, j in zip(a, x)), []).append(x)
        assert len(levels) <= n*b+1
        for xs in levels.values():
            for x in xs:
                signed = tuple(t*(1-2*i) for i, t in zip(x, a))
                for y, z in combinations((t for t in xs if t != x), 2):
                    u = tuple(i ^ j for i, j in zip(x, y))
                    v = tuple(i ^ j for i, j in zip(x, z))
                    rows = moment(tuple(i-j for i, j in zip(u, v)),
                                  tuple(u[i]*u[j] - v[i]*v[j] for i, j in pairs))
                    assert vanishes(rows, signed)
                    checks += 1
    return checks


def clique(n):
    # Three copies of a simplex with one shared subtree, one copy
    # routed twice, and different binary partitions at the two roots.
    nodes = [('leaf', i) for i in range(n)]

    def attach(op, i, j):
        nodes.append((op, i, j))
        return len(nodes)-1

    common = attach('max', 0, 1)
    left = right = common
    for i in range(2, n):
        left = attach('max', left, i)
        right = attach('max', right, n+1-i)
    doubled = attach('sum', left, left)
    root = attach('sum', doubled, right)
    reach = [set() for _ in nodes]
    slopes = [{} for _ in nodes]
    choices = [{} for _ in nodes]

    # Fixed centers e_x and tie prices e_x+e_y, all in simplex coordinates.
    for x in range(n):
        for h, (op, *args) in enumerate(nodes):
            if op == 'leaf':
                v = tuple(int(args[0] == t) for t in range(n))
            elif op == 'sum':
                v = tuple(i+j for i, j in zip(*(slopes[k][x] for k in args)))
            else:
                l, r = args
                k = l if slopes[l][x][x] >= slopes[r][x][x] else r
                choices[h][x] = k
                v = slopes[k][x]
            slopes[h][x] = v
        assert slopes[root][x][x] == 3
        reach[root].add(x)
    for h in reversed(range(len(nodes))):
        op, *args = nodes[h]
        for x in reach[h]:
            if op == 'max':
                reach[choices[h][x]].add(x)
            if op == 'sum':
                for k in args:
                    reach[k].add(x)
        for x, y in combinations(reach[h], 2):
            d = tuple(i-j for i, j in zip(slopes[h][x], slopes[h][y]))
            assert d[x] == -d[y] and all(d[i] == 0 for i in range(n) if i not in (x, y))
    live = set()
    for h, xs in enumerate(reach):
        q = len({slopes[h][x] for x in xs})
        if q > 1:
            assert q == len(xs)
            live.add(h)
    kept, terminals = {root}, []
    for h in sorted(live, reverse=True):
        if h not in kept:
            continue
        op, *args = nodes[h]
        if op == 'sum':
            kept.add(next(k for k in args if k in live))
        else:
            for k in args:
                if k in live:
                    kept.add(k)
                else:
                    ends = {x for x in reach[h] if choices[h][x] == k}
                    assert len(ends) <= 1
                    terminals.extend(ends)
    assert set(terminals) == set(range(n))
    assert sum(nodes[i][0] == 'max' for i in kept) == n-1


if __name__ == "__main__":
    for size in range(3, 21):
        clique(size)
    print("shared simplex controls 3..20 passed")
    print("all matrices / vanishing minors", [minors(k) for k in (3, 4)])
    print("internal annihilations", [slice_test(k, 3) for k in (3, 4, 5)])
