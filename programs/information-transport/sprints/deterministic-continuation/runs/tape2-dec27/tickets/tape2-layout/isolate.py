"""Affine tag sets. The enumerations are independent of MCSP circuit synthesis."""
from itertools import combinations, product
from math import comb
from random import Random


def vectors(width):
    return list(product((0, 1), repeat=width))


def checks(x, diagonals, offset):
    return tuple(z ^ (sum(b * diagonals[len(x)-1-i+j] for i, b in enumerate(x)) % 2)
                 for j, z in enumerate(offset))


def scan(b, p, diagonals, offset):
    # The diagonal track shifts right under a stationary answer interval.
    pivot = p - 1
    d, v = list(diagonals), list(offset)
    for bit in b[:p]:
        for j in range(len(v)):
            if bit:
                v[j] ^= d[pivot+j]
        d = [0] + d[:-1]
    return b[p:] == tuple(v)


def exposure(p, r):
    words = vectors(p+r)
    graphs = []
    for d, z in product(vectors(p+r-1), vectors(r)):
        vertices = {x + checks(x, d, z) for x in vectors(p)}
        assert all(scan(b, p, d, z) == (b in vertices) for b in words)
        graphs.append(vertices)
    pairs = list(combinations(words, 2))
    for a, b in pairs:
        hits = sum(a in c and b in c for c in graphs)
        assert (hits << (2*r)) == (0 if a[:p] == b[:p] else len(graphs))
    return graphs, pairs


def isolated(c, edges):
    return c - {v for a, b in edges if a in c and b in c for v in (a, b)}


def test_graph(codes, pairs, p, r, edges):
    clean = [isolated(c, edges) for c in codes]
    missing = sum((1 << p) - len(d) for d in clean)
    assert (missing << (2*r)) <= len(codes)*2*len(edges)
    i = max(range(len(codes)), key=lambda j: len(clean[j]))
    c, d = codes[i], clean[i]
    if 4 * len(edges) <= 1 << (p+2*r):
        assert 2 * len(d) >= 1 << p
    if len(edges) < 1 << (2*r):
        assert c == d
    # A rejected ordered pair cannot be an edge in either direction.
    assert all((a not in d or b not in c) and (b not in d or a not in c)
               for a, b in edges)
    return int(bool(d) and c != d), sum(1 for a, b in pairs if a in d and b in d)


def main():
    counts = [0]*6
    rng = Random(4250)
    for p, r in ((1, 1), (2, 1), (1, 2), (3, 2), (2, 3), (4, 2), (3, 3)):
        codes, pairs = exposure(p, r)
        counts[0] += len(codes)
        counts[1] += len(pairs)
        counts[2] += len(codes) * (1 << (p+r))
        if p+r == 2:
            samples = (e for k in range(len(pairs)+1) for e in combinations(pairs, k))
        else:
            sizes = {0, 1, (1 << (2*r))-1, 1 << (2*r),
                     1 << (p+2*r-2), comb(1 << (p+r), 2)//2}
            samples = (rng.sample(pairs, size) for size in sorted(sizes) for _ in range(8))
        for edges in samples:
            proper, internal = test_graph(codes, pairs, p, r, edges)
            counts[3] += 1
            counts[4] += proper
            counts[5] += internal
    print('codes, distinct vector pairs, scan outcomes, graphs, proper clean sets, clean pairs', *counts)
    assert counts[4] and counts[5]


if __name__ == '__main__':
    main()
