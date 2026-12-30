"""Exact checks on the alternating path and quotient rank in individual.md."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random
from fractions import Fraction


def rank(rows):
    basis = {}
    for v in rows:
        v = list(map(Fraction, v))
        for j, row in basis.items():
            if v[j]:
                v = [a - v[j]*b for a, b in zip(v, row, strict=True)]
        j = next((j for j, x in enumerate(v) if x), None)
        if j is not None:
            basis[j] = [a/v[j] for a in v]
    return len(basis)


def alternating(vs):
    edges = zip(vs[:-1], vs[1:], strict=True)
    return {tuple(sorted(edge)): (-1)**i for i, edge in enumerate(edges)}


def diff(v, u):
    return tuple(x-y for x, y in zip(v, u, strict=True))


def quadrangles(n):
    edges = tuple(combinations(range(n), 2))
    rows = []
    for a, x, y, b in permutations(range(n), 4):
        pos = alternating((a, x, y, b))
        neg = alternating((a, y, x, b))
        vec = tuple(pos.get(e, 0) - neg.get(e, 0) for e in edges)
        assert sum(abs(x) for x in vec) == 4
        assert all(sum(t for t, e in zip(vec, edges, strict=True) if i in e) == 0
                   for i in range(n))
        rows.append(vec)
    rows = set(rows)
    assert rank(rows) == len(edges)-n
    return len(rows)


def swap_test():
    # A path with four independent fair switches. A linear map represents
    # quotient coordinates. Offset zero is not needed for the multiplicity test.
    rng = Random(31)
    labels = list(range(18))
    swaps = list(product((0, 1), repeat=4))
    results = Counter()
    for _ in range(120):
        rng.shuffle(labels)
        k = rng.randrange(1, 6)
        maps = [{e: rng.choice((-1, 0, 1)) for e in combinations(range(18), 2)}
                for _ in range(k)]
        def image(mask):
            v = labels[:]
            for i, bit in enumerate(mask):
                j = 2+4*i
                if bit:
                    v[j], v[j+1] = v[j+1], v[j]
            path = alternating(v)
            return tuple(sum(m[e]*s for e, s in path.items()) for m in maps)
        base = image((0,)*4)
        moves = [diff(image([j == i for j in range(4)]), base) for i in range(4)]
        images = Counter()
        for mask in swaps:
            actual = image(mask)
            assert actual == tuple(base[h]+sum(bit*moves[i][h] for i, bit in enumerate(mask))
                                   for h in range(k))
            images[actual] += 1
        r = rank(moves)
        assert max(images.values()) <= 2**(4-r)
        results[r] += 1
    return sorted(results.items())


if __name__ == "__main__":
    print("Signed quadrangles", [(k, quadrangles(k)) for k in range(4, 9)])
    print("Rank and number of four-switch tests", swap_test())
