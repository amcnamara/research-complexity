"""Small exact geometry checks for the simultaneous cut estimate."""
from itertools import combinations, product
from math import comb
from operator import or_
from functools import reduce


def pairs(vertices):
    if not vertices:
        yield ()
    else:
        i = vertices[0]
        for k, j in enumerate(vertices[1:], 1):
            for tail in pairs(vertices[1:k]+vertices[k+1:]):
                yield ((i, j),) + tail


def isotropy(n):
    # Each basis column has squared norm four. Accumulate four times the
    # projector in the fixed unordered physical pair coordinates.
    p = n // 2
    e = {edge: t for t, edge in enumerate(combinations(range(n), 2))}
    gram = [[0]*len(e) for _ in e]
    count = 0
    for blocks in pairs(tuple(range(n))):
        groups = [[(i, j, e[min(i, j), max(i, j)]) for i in x for j in y]
                  for x, y in combinations(blocks, 2)]
        for signs in product((-1, 1), repeat=n):
            count += 1
            for g in groups:
                row = [(t, signs[i]*signs[j]) for i, j, t in g]
                for i, a in row:
                    for j, b in row:
                        gram[i][j] += a*b
    for i, row in enumerate(gram):
        for j, x in enumerate(row):
            assert x*len(e) == (i == j)*4*count*comb(p, 2)
    return count


def families(union):
    # Partial set partitions, including the empty family.
    if not union:
        yield ()
        return
    i = union & -union
    yield from families(union ^ i)
    s = union
    while s:
        if s & i:
            for f in families(union ^ s):
                yield f + (s,)
        s = (s - 1) & union


def dim(subspace):
    return len(subspace).bit_length() - 1


def cuts(n):
    full = (1 << n) - 1
    masks = range(full + 1)
    spaces = {frozenset([0])}
    for _ in range(n):
        spaces = {s.union(x ^ t for x in s) for s in spaces for t in masks}
    fs = list(families(full))
    assert len(fs) == len(set(fs))
    clips, optima, pairs_checked = 0, 0, 0
    for M in spaces:
        part = [{x for x in M if not x & ~j} for j in masks]
        c = [dim(M)-dim(part[j])-dim(part[j ^ full]) for j in masks]
        for f in fs:
            for j in masks:
                assert sum(c[x & ~j] for x in f) <= sum(c[x] for x in f) + c[j]
                clips += 1
        for h, price in product(range(1, n+1), (1, 2, 3)):
            bounded = [f for f in fs if all(i.bit_count() <= h for i in f)]
            def cost(f):
                return 4*sum(c[i] for i in f) + price*(full ^ reduce(or_, f, 0)).bit_count()
            best = min(map(cost, bounded))
            for f in bounded:
                if cost(f) != best:
                    continue
                unseen = full ^ reduce(or_, f, 0)
                assert all(8*c[j] >= price*(unseen & j).bit_count()
                           for j in masks if j.bit_count() <= h)
                optima += 1
        for K in spaces:
            if not K <= M:
                continue
            # Here P is the quotient M -> M/K. B and O range independently.
            image = [{min(x ^ y for y in K) for x in z} for z in part]
            for b, o in product(masks, repeat=2):
                r, d = image[b], image[full ^ o]
                loss = dim(r) - dim(r & d)
                assert loss <= dim(r)-dim(image[b & ~o]) <= (b & o).bit_count()
                pairs_checked += 1
    return clips, optima, pairs_checked


if __name__ == "__main__":
    print("signed projections", {n: isotropy(n) for n in (4, 6, 8)})
    print("clipped families, minimizers, rank tests", cuts(4))
