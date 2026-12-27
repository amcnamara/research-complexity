"""Independent rotation and straight-line drawing checks. Python 3, no packages."""
from collections import Counter, defaultdict
from functools import cmp_to_key
from itertools import product


def faces(g, turns):
    """Count face walks of one rotation system on a connected simple graph."""
    n = len(g)
    assert n > 0 and len(turns) == n
    successor = {}
    for v, nbrs in enumerate(turns):
        assert len(nbrs) == len(set(nbrs)) == len(g[v]) <= 3
        assert set(nbrs) == set(g[v]) and v not in nbrs
        for i, u in enumerate(nbrs):
            assert 0 <= u < n and v in g[u]
            successor[u, v] = v, nbrs[(i+1) % len(nbrs)]
    seen, stack = {0}, [0]
    while stack:
        for u in g[stack.pop()]:
            if u not in seen:
                seen.add(u)
                stack.append(u)
    assert len(seen) == n
    count = int(n == 1)
    for start in tuple(successor):
        if start not in successor:
            continue
        edge = start
        while True:
            edge = successor.pop(edge)
            if edge == start:
                break
        count += 1
    return count


def euler(g, turns):
    f = faces(g, turns)
    assert 2*len(g) - sum(map(len, g)) + 2*f == 4
    return f


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (c[0]-a[0])*(b[1]-a[1])


def overlap(a, b, c, d):
    return max(min(a, b), min(c, d)) <= min(max(a, b), max(c, d))


def disjoint(a, b, c, d):
    return (any(not overlap(a[i], b[i], c[i], d[i]) for i in (0, 1)) or
            cross(a, b, c)*cross(a, b, d) > 0 or
            cross(c, d, a)*cross(c, d, b) > 0)


def straight(g, xy):
    """Test all potentially meeting segments with integer determinants."""
    assert len(g) == len(xy) == len(set(xy)) and None not in xy
    bins = defaultdict(list)
    turns = []
    for u, nbrs in enumerate(g):
        a = xy[u]

        def second(v):
            x, y = xy[v]
            return y < a[1] or (y == a[1] and x < a[0])

        def compare(v, w):
            if second(v) != second(w):
                return second(v) - second(w)
            return cross(a, xy[w], xy[v])

        turns.append(sorted(nbrs, key=cmp_to_key(compare)))
        for v in nbrs:
            if u >= v:
                continue
            b = xy[v]
            spans = [range(min(i, j)//10, max(i, j)//10+1) for i, j in zip(a, b)]
            for box in product(*spans):
                for r, s in bins[box]:
                    c, d = xy[r], xy[s]
                    common = {u, v} & {r, s}
                    if common:
                        h, = common
                        p = xy[h]
                        q = xy[u+v-h]
                        t = xy[r+s-h]
                        assert (cross(p, q, t) or
                                sum((q[i]-p[i])*(t[i]-p[i]) for i in (0, 1)) < 0)
                    else:
                        assert disjoint(a, b, c, d), (a, b, c, d)
                bins[box].append((u, v))
    return euler(g, turns)


def all_rotations(g):
    orders = []
    for neighbors in g:
        row = sorted(neighbors)
        orders.append([row, row[::-1]] if len(row) == 3 else [row])
    return Counter(faces(g, order) for order in product(*orders))


def split(pair):
    """A contracted 3 by 3 neighborhood. Rim in E, N, W, S order."""
    g = [set() for _ in range(6)]

    def join(a, b):
        g[a].add(b)
        g[b].add(a)

    for i in range(4):
        join(i, (i+1) % 4)
        join(i, 4 if i in pair else 5)
    join(4, 5)
    return g


def adverse():
    assert euler([set()], [[]]) == 1
    for i in (1, 2, 3):
        g = split((0, i))
        counts = all_rotations(g)
        assert sum(counts.values()) == 64
        assert counts[5] == (0 if i == 2 else 2)
        if i == 2:
            assert all(g[v] == {1, 3, 4} for v in (0, 2, 5))
        print("E paired with", "ENWS"[i], "face counts", sorted(counts.items()))
    # Crossing diagonals, an overlap, and a T contact.
    assert not disjoint((0, 0), (2, 2), (2, 0), (0, 2))
    assert not disjoint((0, 0), (2, 0), (1, 0), (3, 0))
    assert not disjoint((0, 0), (2, 0), (1, 0), (1, 1))


if __name__ == "__main__":
    adverse()
