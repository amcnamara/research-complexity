"""Reverse LFP checks and a small two-variable sentence on one moving flag."""
from itertools import combinations

from blocks import cubic, edge, parts, union


def odd(g):
    # P(x,y) is an edge or extends an existing pair by two edges.
    for x, row in enumerate(g):
        old = set()
        while True:
            new = row | union(g, union(g, old))
            assert old <= new
            if new == old:
                break
            old = new
        if x in old:
            return True
    return False


def twins(g):
    # Unary marked-point construction. No simultaneous comparison of rows.
    yes = set()
    for x, first in enumerate(g):
        second = union(g, first)-first-{x}
        if any(not (g[y]-first) for y in second):
            yes.add(x)
    assert yes == {x for x in range(len(g)) if any(
        y != x and g[x] == row for y, row in enumerate(g))}
    return yes


def ranks(u, v):
    if not u or not v:
        return False
    a = dict(zip(u, u[1:]))
    b = dict(zip(v, v[1:]))
    old = set()
    while True:
        new = {(u[0], v[0])} | {(a[i], b[j]) for i, j in old if i in a and j in b}
        assert old <= new
        if old == new:
            break
        old = new
    assert old == set(zip(u, v))
    return (u[-1], v[-1]) in old


def check(g, exhaustive=True):
    assert cubic(g)
    hits = twins(g)
    guard = bool(g) and not odd(g)
    assert guard == (bool(g) and parts(g) is not None)
    values = set()
    for x in range(len(g)) if exhaustive else range(min(1, len(g))):
        seq = [(x+i) % len(g) for i in range(len(g))]
        for order in [seq, seq[:1]+seq[:0:-1]]:
            u = [y for y in order if y in hits]
            v = [y for y in order if y not in hits]
            same = ranks(u, v)
            assert same == (len(u) == len(v) > 0)
            values.add(guard and same and order[0] in hits)
    if exhaustive:
        assert (len(values) == 2) == (guard and 2*len(hits) == len(g))
    return guard, len(hits), sorted(values)


def table(rows):
    n = len(rows)
    g = [set() for _ in range(2*n)]
    for x, row in enumerate(rows):
        for j in row:
            edge(g, x, j+n)
    return g


def prism(n):
    g = [set() for _ in range(2*n)]
    for i in range(n):
        for b in (0, n):
            edge(g, b+i, b+(i+1) % n)
        edge(g, i, n+i)
    return g


def small():
    g = table([(0, 1, 2), (0, 1, 2), (0, 1, 3), (2, 3, 4),
               (3, 4, 5), (4, 6, 7), (5, 6, 7), (5, 6, 7)])
    assert twins(g) == {0, 1, 6, 7, 8, 9, 14, 15}
    assert check(g) == (True, 8, [False, True])
    assert check(prism(8)) == (True, 0, [False])
    bad = table([(0, 1, 2)]*3)+[{y+6 for y in row} for row in prism(3)]
    assert check(bad) == (False, 6, [False])
    assert check([]) == (False, 0, [])
    print("16 balanced and unbalanced, 12 nonbipartite, zero")


def cubic_graphs(n):
    g = [set() for _ in range(n)]

    def fill(i):
        if i == n:
            yield g
            return
        for row in combinations([j for j in range(i+1, n) if len(g[j]) < 3],
                                3-len(g[i])):
            for j in row:
                edge(g, i, j)
            yield from fill(i+1)
            for j in row:
                g[i].remove(j)
                g[j].remove(i)
    yield from fill(0)


def smaller_parts():
    # Unordered left rows, exhaustively grouped under permutations of
    # the left part. Columns stay labeled. No canonical labeling needed.
    for n in range(3, 8):
        rows = list(combinations(range(n), 3))
        word, cnt = [], [0]*n
        sizes = set()

        def fill(start):
            if len(word) == n:
                assert cnt == [3]*n
                sizes.add(len(twins(table(word))))
                return 1
            total = 0
            for i in range(start, len(rows)):
                row = rows[i]
                if any(cnt[j] >= 3 for j in row):
                    continue
                if any(cnt[j]+n-len(word)-1 < 3 and j not in row for j in range(n)):
                    continue
                word.append(row)
                for j in row:
                    cnt[j] += 1
                total += fill(i)
                word.pop()
                for j in row:
                    cnt[j] -= 1
            return total

        count = fill(0)
        assert n not in sizes
        print("part", n, "tables", count, "possible true counts", sorted(sizes))


if __name__ == "__main__":
    small()
    for n in (4, 6, 8):
        count = bip = 0
        for graph in cubic_graphs(n):
            guard, z, _ = check(graph, exhaustive=(n <= 6))
            assert not (guard and 2*z == n)
            count += 1
            bip += guard
        print("cubic", n, "tables", count, "bipartite", bip)
    smaller_parts()
