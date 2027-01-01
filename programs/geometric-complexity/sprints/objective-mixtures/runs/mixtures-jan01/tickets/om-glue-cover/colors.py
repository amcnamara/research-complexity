"""Exact checks on binary label incidences for colors.md."""
from collections import Counter
from itertools import product, combinations
from math import comb


def masks(f):
    i, j, k = f
    return 1 << i | 1 << (2+j) | 1 << (4+k), (
        1 << (2*i+j) | 1 << (4+2*i+k) | 1 << (8+2*j+k))


def dimension(values):
    basis = {}
    for x in values:
        while x:
            b = x.bit_length()
            if b not in basis:
                basis[b] = x
                break
            x ^= basis[b]
    return len(basis)


def cube(q):
    triples = tuple(product(range(2), repeat=3))
    sides = tuple(sum(1 << i for i, f in enumerate(triples) if sum(f) % 2 == t)
                  for t in (0, 1))
    rows = tuple(masks(f) for f in triples)
    actual = Counter()
    for u in product(range(q), repeat=6):
        keep = sum(1 << i for i, (a, b, c) in enumerate(triples)
                   if u[a] ^ u[2+b] ^ u[4+c] == 0)
        actual[keep] += 1
        for t in sides:
            for i, (x, y, z) in enumerate(triples):
                if not ((t >> i) & 1 and (keep >> i) & 1):
                    continue
                dx, dy, dz = (u[j] ^ u[j+1] for j in (0, 2, 4))
                assert (keep & t == t) == (dx == dy == dz)
    independent = 0
    for support in range(256):
        S = [row for i, row in enumerate(rows) if (support >> i) & 1]
        r = dimension(x for x, _ in S)
        assert sum(v for k, v in actual.items() if k & support == support) == q**(6-r)
        if support in sides:
            assert r == 3
        if len(S) == 2:
            assert r == 2
        if dimension(x for _, x in S) == len(S):
            independent += 1
            assert len(S) <= 1 + comb(r, 2)
    print(f"q={q}, colorings={q**6}, supports=256, edge independent={independent}")


def deletion(m, q):
    triples = tuple(product(range(m), repeat=3))
    comparisons = [(x,) + tuple(tuple(a if i == j else b
                                    for j, (a, b) in enumerate(zip(x, y))) for i in range(3))
                   for x, y in product(triples, repeat=2)
                   if all(a != b for a, b in zip(x, y))]
    tested = 0
    for colors in product(range(q), repeat=3*m):
        counts = [Counter(colors[i:i+m]) for i in range(0, 3*m, m)]
        d = max(max(t.values()) for t in counts)
        selected = {x for x in triples
                    if colors[x[0]] ^ colors[m+x[1]] ^ colors[2*m+x[2]] == 0}
        kept = [l for l in comparisons if set(l) <= selected]
        for j in range(4):
            use = Counter(l[j] for l in kept)
            assert max(use.values(), default=0) <= q*d**3
        t = Counter(f for l in kept for f in l)
        for f, n in t.items():
            assert len(kept) - sum(f not in l for l in kept) == n <= 4*q*d**3
        tested += 1
    print(f"m={m}, q={q}, deletion checks on {tested} colorings")


def extensions():
    # Every new value is joined to only one old color class in either bank.
    # Test the possible unintended triangles on two old matched triples.
    labels = tuple(product(range(3), repeat=3))
    old = list(combinations(range(3), 2))
    count = 0
    for c in product(range(2), repeat=9):
        blocks = [[c[3*i+j] for j in range(3)] for i in range(3)]
        d = max(max(Counter(b).values()) for b in blocks)
        old_edges = Counter()
        danger = 0
        for x in labels:
            if 2 not in x or x == (2, 2, 2):
                continue
            if any(x[i] != x[j] and blocks[i][x[i]] != blocks[j][x[j]] for i, j in old):
                continue
            danger += 1
            if x.count(2) == 1:
                i, j = (k for k in range(3) if x[k] != 2)
                if x[i] != x[j]:
                    old_edges[i, j, blocks[i][x[i]]] += 1
        assert danger <= 3*max(old_edges.values(), default=0)+6*d
        count += 1
    print(f"old and new color compatibility checks={count}")


if __name__ == "__main__":
    for size in (2, 4, 8):
        cube(size)
    deletion(3, 2)
    extensions()
