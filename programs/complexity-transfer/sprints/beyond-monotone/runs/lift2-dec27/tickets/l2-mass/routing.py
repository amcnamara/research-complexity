"""Incidence and all-coset checks. No circuit search or random-law oracle."""
from collections import Counter
from itertools import combinations


def rank(vectors):
    basis = {}
    for x in vectors:
        while x:
            i = x.bit_length()
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def columns(edges, labels, stride):
    return [(a << (stride * i)) ^ (a << (stride * j)) for (i, j), a in zip(edges, labels)]


def evaluate(cols, x):
    s = 0
    while x:
        bit = x & -x
        s ^= cols[bit.bit_length() - 1]
        x ^= bit
    return s


def full_sharing():
    n = 10
    base = [(i, (i + 1) % n) for i in range(n)] + [(i, i + 5) for i in range(5)]
    u = len(base)
    layers = base + [(i+n, j+n) for i, j in base]
    match = [(i, n+i) for i in range(n)]
    paths = []
    for offset in (1, 3, 5, 7):
        # Successive rungs follow offsets offset and offset+1.
        order = [k for i in range(n) for k in ((-i) % n, n + (offset-i) % n)]
        assert len(set(order)) == 2 * n
        paths.append(list(zip(order, order[1:])))
    edges = layers + match + sum(paths, [])
    assert len({tuple(sorted(e)) for e in edges}) == len(edges)
    degree = [sum(i in e for e in edges) for i in range(2 * n)]
    assert max(degree) <= 12

    p, q = 1 << u, 2 << u
    order = (u+2) * (2*n)
    var = [1 << i for i in range(u)]
    coeff = [(p, p), (q, p), (p, q), (p, p ^ q)]
    labels = [(z, p) for z in var] + [(p, z) for z in var] + [(p, p)] * n
    labels += [c for path, c in zip(paths, coeff) for _ in path]
    assert all(a != 0 and b != 0 for a, b in labels)
    host = [columns(edges, [c[i] for c in labels], u+2) for i in (0, 1)]
    joint = [a ^ (b << order) for a, b in zip(*host)]
    source_labels = var + [p] * (u+n)
    source_labels += [c for path, c in zip(paths, (p, q, p, q)) for _ in path]
    source = columns(edges, source_labels, u+2)
    switched = columns([((i+n) % (2*n), (j+n) % (2*n)) for i, j in edges],
                       source_labels, u+2)
    dim = u + 2 * (2*n-1)
    assert rank(host[0]) == rank(host[1]) == rank(source) == rank(switched) == dim
    assert rank(joint) == rank(joint + source + [b << order for b in switched]) == 2*dim

    # An independent explicit realization for both sets of basis demands.
    lookup = {}
    for mask in range(16):
        a, b = 0, 0
        for j, (c, d) in enumerate(coeff):
            if mask >> j & 1:
                a ^= c
                b ^= d
        lookup[a ^ (b << order)] = mask
    assert len(lookup) == 16
    for side in (0, 1):
        for edge, target in enumerate((source, switched)[side]):
            goal = target << (order * side)
            x = (1 << (edge + side*u)) if edge < u else 0
            residual = goal ^ evaluate(joint, x)
            demands = []
            for i in range(2*n):
                a = (residual >> ((u+2)*i)) & ((1 << (u+2))-1)
                b = (residual >> ((u+2)*i + order)) & ((1 << (u+2))-1)
                demands.append(lookup[a ^ (b << order)])
            for j, path in enumerate(paths):
                state = 0
                for k, (a, b) in enumerate(path):
                    state ^= demands[a] >> j & 1
                    x |= state << (2*u+n+j*(2*n-1)+k)
                assert state == (demands[b] >> j & 1)
            assert evaluate(joint, x) == goal
    print("full sharing", len(degree), "vertices", len(edges), "edges",
          sum(1 << d for d in degree), "ports", 1 << u, "supports",
          "ranks", dim, dim, rank(joint), "paired basis cases", 2*len(edges))


def all_shifts():
    edges = list(combinations(range(4), 2))
    masks = range(64)
    # The first map uses the same labeled edges on source and host.
    # The second source is independently permuted, so its good inputs
    # are generally not host labels themselves.
    flip = [(3-i, 3-j) for i, j in edges]
    data = []
    for mask in masks:
        lab = [mask >> i & 1 for i in range(6)]
        b = columns(edges, lab, 1)
        a = columns(flip, [lab[edges.index(tuple(sorted(e)))] for e in flip], 1)
        y = [evaluate(b, v) for v in masks]
        x = [evaluate(a, v) for v in masks]
        assert set(x) == set(y)
        data.append((b, x, y))
    count = Counter()
    for b1, _, y1 in data:
        for b2, x2, y2 in data:
            h = rank(b1) + rank(b2) - rank([x ^ (y << 4) for x, y in zip(b1, b2)])
            allowed = {y2[z] for z in masks if y1[z] == 0}
            good = {x for x in masks if x2[x] in allowed}
            assert len(good) * 2**h == 64
            rest = set(masks)
            shifts = 0
            while rest:
                a = min(rest)
                group = {x ^ a for x in good}
                assert group <= rest
                rest -= group
                shifts += 1
            assert shifts == 2**h
            for saved in (0, 13, 42, 63):
                direct = {y2[y ^ saved] for y in masks if y1[y] == y1[saved]}
                assert direct == allowed
            count[h] += 1
    print("K4 pairs by loss", dict(sorted(count.items())))


if __name__ == "__main__":
    full_sharing()
    all_shifts()
