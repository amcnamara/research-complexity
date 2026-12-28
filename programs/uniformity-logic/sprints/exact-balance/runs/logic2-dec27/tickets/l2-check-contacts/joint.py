"""Independent finite controls for ordinary marked supports and joint counts.

Enumerate labelled graphs directly at small sizes. No canonical-labelling,
contraction, or selector code is imported. The finite checks are exponential.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb, prod


def labelled(n):
    edges = list(combinations(range(n), 2))
    g = [set() for _ in range(n)]

    def grow(i):
        if i == len(edges):
            yield tuple(map(frozenset, g))
            return
        yield from grow(i+1)
        x, y = edges[i]
        if len(g[x]) < 3 and len(g[y]) < 3:
            g[x].add(y)
            g[y].add(x)
            yield from grow(i+1)
            g[x].remove(y)
            g[y].remove(x)

    yield from grow(0)


def cycles(*sizes):
    g = []
    for m in sizes:
        a = len(g)
        g.extend(frozenset((a+(i-1) % m, a+(i+1) % m)) for i in range(m))
    return tuple(g)


def union(g, h):
    return g+tuple(frozenset(len(g)+y for y in row) for row in h)


def components(g):
    todo = set(range(len(g)))
    while todo:
        part = {todo.pop()}
        while True:
            new = part | set().union(*(g[x] for x in part))
            if part == new:
                break
            part = new
        todo -= part
        yield sorted(part)


def record(g, r):
    a = g[r]
    b = set().union(*(g[x] for x in a))-a-{r}
    k = a | b | {r}
    c = set().union(*(g[x] for x in b))-k
    active = {x for x in a if len(g[x]) > 1}
    usable = {x for x in b if g[x]-a}
    u = {x for x in usable if active <= g[x]}
    classes = (u, usable-u)
    rows = set()
    for x in c:
        rows.add((tuple((bool(g[x] & z), bool(z-g[x])) for z in classes),
                  bool(g[x]-k)))
    degree = {x: len(g[x]) for x in k}
    inside = {x: g[x] & k for x in k}
    return degree, inside, classes, rows


# Give each exact recursive type an integer name. The round is part of
# the key. Both computations use the same dictionary, without hashing away
# differences in the sets of adjacent and distinct nonadjacent colors.
names = {}


def refine(stage, colors, x, neighbors):
    m = {colors[y] for y in neighbors}
    d = {t for y, t in colors.items() if y != x and y not in neighbors}
    key = (stage, colors[x], frozenset(m), frozenset(d))
    return names.setdefault(key, len(names)+2)


def direct(g, r):
    colors = {x: int(x == r) for x in range(len(g))}
    for i in range(1, 4):
        colors = {x: refine(i, colors, x, g[x]) for x in colors}
    return set(colors.values())


def rebuilt(r, rec, isolates):
    # Representatives are local tests, not a proposed undirected graph.
    # No outside names are in the record. Labels in K only identify slots.
    degree, inside, classes, rows = rec
    outside = list(range(-5, 0))
    ghosts = list(range(-7, -7+min(2, isolates-(degree[r] == 0))))
    adj = {x: row | set(outside[:degree[x]-len(row)]) for x, row in inside.items()}
    adj.update({x: set() for x in ghosts})
    adj.update({x: {outside[(i+1) % 5]} for i, x in enumerate(outside)})
    colors = {x: int(x == r) for x in adj}
    for i in (1, 2):
        colors = {x: refine(i, colors, x, adj[x]) for x in colors}
    assert len({colors[x] for x in outside}) == 1
    # Includes the automatic outside row, obtained from the five proxies.
    result = {refine(3, colors, x, adj[x]) for x in colors}
    for bits, spare in rows:
        seen = {outside[1]} if spare else set()
        for (touch, miss), group in zip(bits, classes):
            assert len({colors[y] for y in group}) <= 1
            if touch:
                seen |= {min(group)} if miss else group
        result.add(refine(3, colors, outside[0], seen))
    return result


def letter(g, r):
    degree, inside, _, rows = record(g, r)
    tri = any(g[r] & inside[y] for y in g[r])
    sat = any(not spare for _, spare in rows)
    return (degree[r], sat, tri)


def votes(hist):
    b = sum(d == 0 or sat for d, sat, _ in hist)
    return (b, sum(tri for _, _, tri in hist), len(hist)-b, b,
            sum(d < len(hist)-1 for d, _, _ in hist))


def literal(g):
    # Test by successive distance layers. A nonneighbor must be distinct.
    a = b = c = 0
    for r, row in enumerate(g):
        second = {y for x in row for y in g[x]}-row-{r}
        third = {y for x in second for y in g[x]}-second-row-{r}
        a += not row or any(g[x] <= second for x in third)
        b += any(y in g[x] for x, y in combinations(row, 2))
        c += any(x != r and x not in row for x in range(len(g)))
    return a, b, len(g)-a, a, c


@cache
def merge(x, y):
    return tuple(sorted(x+y))


def multiply(left, right, scalar, out):
    for x, a in left.items():
        for y, b in right.items():
            out[merge(x, y)] += scalar*a*b


def compare(nmax):
    empty = Counter({(): 1})
    A, C, T = [empty], [Counter()], [empty]
    for n in range(1, nmax+1):
        wrong, single, connected, total, joint = [Counter() for _ in range(5)]
        for g in labelled(n):
            parts = list(components(g))
            true = [tuple(sorted(letter(g, r) for r in p)) for p in parts]
            full = tuple(sorted(sum(true, ())))
            total[full] += 1
            if len(parts) == 1:
                connected[full] += 1
            observed = literal(g)
            assert votes(full) == observed
            joint[observed] += 1
            # Wrong exponents and signed rational mass on every component
            # outside the anchor. The two-vertex connected mass vanishes.
            bogus = [tuple(sorted((d, not s, not t) for d, s, t in h)) for h in true]
            weight = [Fraction(len(p)-2, 3) for p in parts]
            wrong[tuple(sorted(sum(bogus, ())))] += prod(weight)
            for i, p in enumerate(parts):
                vector = tuple(sorted(sum(bogus[:i]+[true[i]]+bogus[i+1:], ())))
                single[vector] += len(p)*prod(weight[:i]+weight[i+1:])
        A.append(wrong)
        for s in range(1, n):
            multiply(C[s], A[n-s], -s*comb(n, s), single)
        C.append(Counter({h: Fraction(a, n) for h, a in single.items() if a}))
        assert C[n] == connected
        T.append(Counter())
        for s in range(1, n+1):
            multiply(C[s], T[n-s], comb(n-1, s-1), T[n])
        assert T[n] == total
        collected = Counter()
        for h, a in T[n].items():
            collected[votes(h)] += a
        assert collected == joint
        middle = sum(m for v, m in joint.items() if 2*v[0] == n)
        print(n, sum(joint.values()), len(total), len(joint), middle)


def supports():
    tested = 0
    # Padded components force the large-population branch. Check all original
    # marks on every labelled graph through five, with varied isolate counts.
    for n in range(1, 6):
        for g in labelled(n):
            padded = union(g, cycles(3, 4, 6, 11))
            for r in range(n):
                rec = record(padded, r)
                assert direct(padded, r) == rebuilt(r, rec, sum(not s for s in g))
                tested += 1
    samples = [cycles(6, 6, 12), cycles(8, 8, 8)]
    # Identical rooted degree-labelled two-balls, different distance-three rows.
    assert [literal(g)[0] for g in samples] == [12, 0]
    for n in (7, 8, 13, 14):
        # Three strands between successive stars, twisted at the seam.
        g = [set() for _ in range(4*n)]
        for i in range(n):
            for j in range(1, 4):
                y = 4*(i+1)+j if i+1 < n else 1+j % 3
                for x in (4*i, y):
                    g[4*i+j].add(x)
                    g[x].add(4*i+j)
        samples.append(tuple(map(frozenset, g)))
    for g in samples:
        for count in (0, 1, 2, 3, 6):
            h = g+(frozenset(),)*count
            for r in range(len(h)):
                assert direct(h, r) == rebuilt(r, record(h, r), min(count, 3))
                tested += 1
            assert literal(h) == votes(tuple(letter(h, r) for r in range(len(h))))
    small = cycles(6)
    assert direct(small, 0) != rebuilt(0, record(small, 0), 0)
    print("Large-population support comparisons", tested)


if __name__ == "__main__":
    print("Order, graphs, record projections, joint vectors, middle")
    compare(6)
    supports()
