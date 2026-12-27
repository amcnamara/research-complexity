"""Verify the geometry and signed terms by literal pentagons, with no dependencies."""
from collections import Counter, defaultdict
from itertools import combinations, product


def edge(a, b):
    return tuple(sorted((a, b)))


def sites(p, parallel, a):
    if parallel:
        classes = [[edge(i, p+(i+s) % p) for i in range(p)] for s in (0, 1, a)]
    else:
        classes = [[edge(i, (i+1) % p) for i in range(p)],
                   [edge(i, i+p) for i in range(p)],
                   [edge(p+i, p+(i+a) % p) for i in range(p)]]
    return classes


def assemble(h, twist):
    """Use a sorted order of the two remaining incidences at an edge end."""
    adj = defaultdict(set)
    n = len(h)*2//3
    arms = [dict() for _ in range(n)]

    def join(x, y):
        assert x != y and y not in adj[x]
        adj[x].add(y)
        adj[y].add(x)

    for v in range(n):
        incident = sorted(e for e in h if v in e)
        assert len(incident) == 3
        for i, e in enumerate(incident):
            arms[v][e] = n+3*v+i
            join(v, arms[v][e])
    pent = {}
    for j, e in enumerate(h):
        side = [4*n+2*j, 4*n+2*j+1]
        join(*side)
        for pos, v in enumerate(e):
            ab = [x for k, x in arms[v].items() if k != e]
            if pos and twist[j]:
                ab.reverse()
            for x, y in zip(side, ab):
                join(x, y)
            pent[v, e] = frozenset([v]+side+ab)
    assert set(adj) == set(range(7*n))
    assert all(len(neighbors) == 3 for neighbors in adj.values())
    return adj, pent


def short(g):
    def extend(path):
        if len(path) >= 3 and path[0] in g[path[-1]] and path[1] < path[-1]:
            yield frozenset(path)
        if len(path) < 5:
            for u in g[path[-1]]:
                if u > path[0] and u not in path:
                    yield from extend(path+[u])
    for v in g:
        yield from extend([v])


def verify(h, twist):
    g, pent = assemble(h, twist)
    cycles = list(short(g))
    assert Counter(cycles) == Counter(pent.values())
    mult = Counter(x for c in cycles for x in c)
    n = len(g)//7
    centers = {x for x in g if mult[x] == 3}
    assert centers == set(range(n))
    owner = {a: v for v in centers for a in g[v]}
    seams = set(g)-centers-set(owner)
    rebuilt = {}
    for a in seams:
        b, = seams & g[a]
        if a < b:
            ends = edge(*(owner[u] for u in g[a]-{b}))
            assert ends not in rebuilt
            rebuilt[ends] = (a, b)
    assert set(rebuilt) == set(h)
    # Recover the local names of arms from the two other incident seams.
    missing = {}
    for x, v in owner.items():
        used = {e for e, pair in rebuilt.items() if set(pair) & g[x]}
        missing[x], = {e for e in h if v in e}-used
    for k, e in enumerate(h):
        a, b = rebuilt[e]
        bits = []
        for v in e:
            x, = (g[a]-{b}) & g[v]
            bits.append(sorted(d for d in h if v in d and d != e).index(missing[x]))
        assert bits[0] ^ bits[1] == twist[k]
    return pent


def signed(orbits):
    """A bit per orbit of faces. Each orbit has odd length."""
    counts = Counter()
    for flags in product((0, 1), repeat=len(orbits)):
        hit = set()
        for omit, vertices in zip(flags, orbits):
            if not omit:
                hit.update(vertices)
        counts[len(hit)] += (-1)**sum(flags)
    return {k: v for k, v in sorted(counts.items()) if v}


def fixed(p, parallel, a):
    classes = sites(p, parallel, a)
    h = sum(classes, [])
    # A literal check of the six incidence orbits, independent of the
    # bijections. Changing a twist leaves every pentagon vertex set fixed.
    pent = verify(h, [0]*len(h))
    def shift(v):
        return p*(v//p)+(v+1) % p
    groups = []
    unseen = set(pent)
    while unseen:
        v, e = min(unseen)
        group = set()
        while (v, e) in unseen:
            unseen.remove((v, e))
            group.update(pent[v, e])
            v, e = shift(v), edge(*map(shift, e))
        groups.append(group)
    assert len(groups) == 6
    vals = signed(groups)
    assert all(k % p == 0 for k in vals)
    return {k//p: v for k, v in vals.items()}


if __name__ == "__main__":
    cases = 0
    for h in (list(combinations(range(4), 2)), list(product(range(3), range(3, 6)))):
        for twists in product((0, 1), repeat=len(h)):
            pent = verify(h, twists)
            cases += 1
    print("all twists at K4 and K3,3", cases)
    for parallel in (False, True):
        expected = fixed(5, parallel, 2)
        assert expected[8] == (9 if parallel else 3)
        print("three matchings" if parallel else "one matching", expected)
        checked = 0
        for p in (5, 7, 11, 17, 29):
            for a in range(2 if parallel else 1, p):
                assert fixed(p, parallel, a) == expected
                checked += 1
        print("normalized cases", checked)
