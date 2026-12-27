"""A fixed subcubic minor with extra edges and an unused, charged pendant path."""
from fractions import Fraction
from itertools import pairwise, product

# Source triangle with one leaf. Minor branches are {0,1,2,3}, {4,7,8}, {5}, {6}.
H = [(0, 1), (1, 2), (0, 2), (0, 3)]
G = [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (3, 7), (4, 7),
     (7, 8), (1, 5), (5, 8), (2, 6), (8, 9), (9, 10)]
centres = (1, 7, 5, 6)
n = 11


def incident(edges, bits):
    mask = 0
    for (x, y), bit in zip(edges, bits, strict=True):
        mask ^= bit << x
        mask ^= bit << y
    return mask


def embed(mask):
    return sum(((mask >> i) & 1) << v for i, v in enumerate(centres))


def edge(x, y):
    return G.index(tuple(sorted((x, y))))


def paths(via):
    # The path 1-0-3 continues via either 4 or 7. The unused connector
    # and the chord 0-2 are not deleted from the host input.
    route = [None] * len(G)
    for i, path in enumerate([via, [7, 8, 5], [1, 5], [1, 2, 6]]):
        for x, y in pairwise(path):
            j = edge(x, y)
            assert route[j] is None
            route[j] = i
    return route


def correction(target):
    # Root an independent spanning tree at 0. Its fundamental cuts fix each
    # correction edge, including corrections on the selected data paths.
    parent = [None, 0, 1, 0, 3, 1, 2, 4, 7, 8, 9]
    cuts = [1 << i for i in range(n)]
    bits = [0] * len(G)
    for v in reversed(range(1, n)):
        cuts[parent[v]] |= cuts[v]
        bits[edge(v, parent[v])] = (cuts[v] & target).bit_count() % 2
    assert incident(G, bits) == target
    return bits


def check(route):
    # Evaluate the two local maps separately. XORing a public correction
    # complements both table cells, verified below for every input cell.
    images = set()
    for a in product(range(2), repeat=len(H)):
        row = tuple(0 if e is None else a[e] for e in route)
        unit = tuple(1 << i for i in row)
        for b in product(range(4), repeat=len(H)):
            col = tuple(0 if e is None else b[e] for e in route)
            source = tuple((t >> i) & 1 for i, t in zip(a, b))
            lifted = tuple((t >> i) & 1 for i, t in zip(row, col))
            ip = tuple((t & x).bit_count() % 2 for x, t in zip(unit, col))
            assert ip == lifted
            assert incident(G, lifted) == embed(incident(H, source))
            images.add((source, lifted))
    assert len(images) == 16
    # Each public shift acts on the raw edge bits, so identical images
    # can be checked just once across all pairs of odd charge vectors.
    tests = 0
    for tau in range(16):
        if tau.bit_count() % 2 == 0:
            continue
        for sigma in range(1 << n):
            if sigma.bit_count() % 2 == 0:
                continue
            mask = correction(sigma ^ embed(tau))
            for source, lifted in images:
                corrected = [x ^ t for x, t in zip(lifted, mask)]
                actual = sigma ^ incident(G, corrected)
                expected = embed(tau ^ incident(H, source))
                assert actual == expected
                if sigma == 1 << 10:
                    corrected[edge(9, 10)] = 0
                    assert ((sigma ^ incident(G, corrected)) >> 10) & 1
                    assert not (expected >> 10) & 1
                tests += 1
    return tests


if __name__ == '__main__':
    for i, b, c in product(range(2), range(4), range(2)):
        shifted = b ^ (3 * c)
        z = ((b >> i) & 1) ^ c
        assert ((shifted >> i) & 1) == ((shifted & (1 << i)).bit_count() % 2) == z
    assert max(sum(i in e for e in G) for i in range(n)) == 3
    expansion = min(Fraction(sum(((s >> i) ^ (s >> j)) & 1 for i, j in G), s.bit_count())
                    for s in range(1, 1 << n) if s.bit_count() <= n // 2)
    print("edge expansion", expansion)
    print("4096 input pairs per route, both gadgets")
    for via in ([1, 0, 3, 4, 7], [1, 0, 3, 7]):
        print(via, check(paths(via)), "charge and word checks")
