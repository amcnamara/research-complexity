"""Ordinary two-pebble controls for a graph and its disjoint double."""
from collections import Counter
from random import Random


def lift(g, types, palette):
    # Vertices attainable by equality, by an edge and by distinct nonadjacency.
    # Neither the signature nor the game counts multiplicities.
    counts = Counter(types)
    out = []
    for a, adj in enumerate(g):
        forbidden = Counter(types[x] for x in adj)
        edges = frozenset(forbidden)
        forbidden[types[a]] += 1
        rest = frozenset(i for i in counts if counts[i] > forbidden[i])
        sig = (types[a], edges, rest)
        out.append(palette.setdefault(sig, len(palette)))
    return out


def agree(g, f, rounds):
    n = len(g)
    twice = g + [{w+n for w in row} for row in g]
    l = [int(i == f) for i in range(n)]
    r = l + [0]*n
    for k in range(rounds):
        if set(l) != set(r):
            return False
        if k+1 < rounds:
            codes = {}
            l, r = lift(g, l, codes), lift(twice, r, codes)
    return True


def link(g, u, v):
    g[u].add(v)
    g[v].add(u)


def sample(n, variant):
    g = [set() for _ in range(n)]
    for i in range(1, n):
        link(g, i-1, i)
    if variant:
        link(g, 0, n-1)
    if variant == 2:
        pool = list(range(n))
        Random(n).shuffle(pool)
        while len(pool) >= 2:
            link(g, pool.pop(), pool.pop())
    return g


def exception(m):
    # A tree with m degree-three vertices and m+2 leaves.
    g = [set() for _ in range(2*m+2)]
    spare = iter(range(m, 2*m+2))
    for i in range(1, m):
        link(g, i-1, i)
    for i in range(m):
        while len(g[i]) < 3:
            link(g, i, next(spare))
    # Subdivide one edge and append a single isolate.
    v = next(iter(g[0]))
    g[v].remove(0)
    g[0].remove(v)
    s = len(g)
    g.extend([set(), set()])
    link(g, 0, s)
    link(g, v, s)
    return g


def profiles():
    starts = 0
    for r in range(1, 8):
        for variant in range(3):
            degree = 3 if variant == 2 else 2
            ball = 1+sum(degree*(degree-1)**i for i in range(r-1))
            g = sample(ball+degree+2, variant)
            for f in range(len(g)):
                assert agree(g, f, r)
                starts += 1
    print("at the size bound, starts", starts)
    for r in range(2, 8):
        small = sample(2*r-1, 1)
        assert not agree(small, 0, r)
    # Unique isolate and a first point with just one neighbor.
    for m in range(1, 42):
        g = exception(m)
        assert 2*sum(len(a) == 1 for a in g) == len(g)
        assert sum(not a for a in g) == 1
        assert not agree(g, m, 3)
    print("small cycles distinguished", 6, "isolate exceptions", 41)


if __name__ == "__main__":
    profiles()
