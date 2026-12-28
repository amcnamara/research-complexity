"""Finite witnesses used in the homogeneous replacement. Python 3, no packages."""

from collections import Counter


def edge(g, x, y):
    assert x != y and y not in g[x] and x not in g[y]
    g[x].add(y)
    g[y].add(x)


def disjoint(*parts):
    g = []
    for part in parts:
        off = len(g)
        g.extend({y + off for y in v} for v in part)
    return g


def cycle(n):
    return [{(i - 1) % n, (i + 1) % n} for i in range(n)]


def chorded(n):
    """Hamiltonian cycles with a matching between odd and even sites."""
    perm, shifts = {
        30: ((0, 2, 1), (1, 1, 3)),
        36: ((0, 1), (2, 5)),
        40: ((0, 1), (4, 7)),
        -40: ((0, 1), (2, 4)),
        -54: ((0, 2, 1), (1, 2, 4)),
    }[n]
    n = abs(n)
    g = cycle(n)
    p = len(perm)
    for i in range(n // 2):
        block, a = divmod(i, p)
        j = (block + shifts[a]) * p + perm[a]
        edge(g, 2 * i, (2 * j + 1) % n)
    return g


def once():
    g = chorded(36)
    for x, y in ((2, 23), (34, 33)):
        g[x].remove(y)
        g[y].remove(x)
    edge(g, 2, 33)
    edge(g, 34, 23)
    return g


def mixed(success):
    # Upper triangles. Only vertex 30 has degree two.
    yes = [
        (1, 7, 29), (24, 26), (3, 11, 25), (5, 28), (5, 20, 30), (15,),
        (7, 8, 13), (9,), (17, 22), (10, 21), (11, 27), (12,), (17, 19),
        (14, 18), (23, 26), (16, 24), (17, 27), (), (19, 25), (20,),
        (29,), (22, 30), (23,), (28,), (25,), (), (27,), (), (29,), (), (),
    ]
    no = [
        (1, 7, 29), (2, 24), (3, 11), (4, 16), (5, 19), (6, 26), (7, 13),
        (8,), (15, 17), (10, 12, 30), (11, 27), (22,), (13, 19), (14,),
        (15, 23), (22,), (17, 30), (18,), (21, 25), (20,), (21, 29),
        (22,), (), (24, 28), (25,), (26,), (27,), (28,), (29,), (), (),
    ]
    g = [set() for _ in range(31)]
    for i, row in enumerate(yes if success else no):
        for j in row:
            edge(g, i, j)
    return g


def cap():
    """Single exposed port at 54. All votes for saturation are false."""
    g = chorded(-54)
    g[0].remove(1)
    g[1].remove(0)
    g.append({0, 1})
    g[0].add(54)
    g[1].add(54)
    return g


def attach(g, x):
    off = len(g)
    g.extend({i+off for i in v} for v in cap())
    edge(g, x, off+54)


def path(g, x, y, length):
    for _ in range(length-1):
        g.append(set())
        edge(g, x, len(g)-1)
        x = len(g)-1
    edge(g, x, y)


def twos(n):
    if n == 2:
        g = cycle(8)
        keep = {0, 4}
    else:
        assert n == 3
        g = [set() for _ in range(5)]
        keep = {0, 1, 2}
        for x, length in enumerate([1, 3, 3]):
            for y in (3, 4):
                path(g, x, y, length)
    for x in range(len(g)):
        if x not in keep and len(g[x]) == 2:
            attach(g, x)
    return g


def layers(g, r, depth=4):
    result = [{r}]
    seen = {r}
    for _ in range(depth):
        layer = set().union(*(g[x] for x in result[-1])) - seen
        seen.update(layer)
        result.append(layer)
    return result


def witnesses(g, r, distance=4):
    *_, previous, last = layers(g, r, distance)
    return {x for x in last if g[x] <= previous}


def population(g):
    c = Counter((len(ns), bool(witnesses(g, r))) for r, ns in enumerate(g))
    return c[3, True], c[3, False], c[2, True], c[2, False]


def check(g, girth=6):
    for r, ns in enumerate(g):
        assert len(ns) in (2, 3) and r not in ns
        assert all(r in g[v] for v in ns)
        # Forbid cycles shorter than the claimed girth by removing one edge.
        for v in ns:
            reached = {r}
            for _ in range(girth-2):
                reached |= {y for x in reached for y in g[x] if (x, y) != (r, v)}
            assert v not in reached
        assert not witnesses(g, r, 3)

def theory(g, root, books):
    """Full rank-four ordinary singleton invariant."""
    t = [int(x == root) for x in range(len(g))]
    for book in books:
        pop = Counter(t)
        nt = []
        for x, ns in enumerate(g):
            nb = Counter(t[v] for v in ns)
            other = frozenset(j for j in pop if nb[j] + (t[x] == j) < pop[j])
            key = (t[x], frozenset(nb), other)
            nt.append(book.setdefault(key, len(book)))
        t = nt
    return frozenset(t)


def main():
    proofs = [(str(n), chorded(n), 8,
               (max(0, n), max(0, -n), 0, 0)) for n in (30, 36, 40, -40, -54)]
    proofs.extend([
        ("one failure", once(), 6, (35, 1, 0, 0)),
        ("P", mixed(True), 6, (30, 0, 1, 0)),
        ("Q", mixed(False), 6, (30, 0, 0, 1)),
        ("cap", cap(), 8, (0, 54, 0, 1)),
        ("pair", twos(2), 6, (0, 336, 2, 0)),
        ("triple", twos(3), 6, (0, 450, 3, 0)),
    ])
    books = [{}, {}, {}]
    types = set()
    tested = 0
    for name, graph, girth, expected in proofs:
        check(graph, girth)
        assert population(graph) == expected
        test = Counter(len(witnesses(graph, x)) for x in range(len(graph)))
        print(name, expected, "witness counts", sorted(test.items()))
        for x in range(len(graph)):
            types.add(theory(graph, x, books))
            tested += 1
    assert len(types) == 1
    assert len(mixed(True)[30]) == len(mixed(False)[30]) == 2
    # Residue ranges used in the proof.
    assert len({(36*i + 40*j) % 30 for i in range(5) for j in range(3)}) == 15
    assert len({(54*i) % 40 for i in range(20)}) == 20
    print(tested, "ordinary rank-four comparisons, one common support")


if __name__ == "__main__":
    main()
