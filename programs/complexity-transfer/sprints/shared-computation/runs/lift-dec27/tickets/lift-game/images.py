"""Count distinct column words and their multiplicities. No random sampling."""

from collections import Counter
from itertools import combinations, product


def count(m, n, groups):
    tables = list(product((0, 1), repeat=m))
    # Pack all zero indicators. A bit records one specific falsifier and tuple.
    packed = []
    for edges, forbidden in groups:
        choices = list(product(range(m), repeat=len(edges)))
        order = {word: j for j, word in enumerate(forbidden)}
        lookup = {}
        for local in product(range(len(tables)), repeat=len(edges)):
            bits = 0
            for k, t in enumerate(choices):
                pattern = tuple(tables[i][j] for i, j in zip(local, t))
                if pattern in order:
                    bits |= 1 << (len(choices) * order[pattern] + k)
            lookup[local] = bits
        packed.append((edges, lookup))
    words = Counter(tuple(lookup[tuple(b[i] for i in edges)] for edges, lookup in packed)
                    for b in product(range(len(tables)), repeat=n))
    return len(words), dict(Counter(words.values()))


def test_signed_square(m):
    groups = [((0, 1), list(product((0, 1), repeat=2))), ((2, 3), [(0, 0)])]
    size, profile = count(m, 4, groups)
    assert size == 4**m * (1 + (2**m - 1)**2)
    assert profile == {1: 4**m * (2**m - 1)**2, 2**(m+1) - 1: 4**m}
    print("signed square", m, size, profile)


def test_tetrahedron(m):
    edges = list(combinations(range(4), 2))
    groups = []
    for v in range(4):
        star = tuple(i for i, endpoints in enumerate(edges) if v in endpoints)
        wrong = [z for z in product((0, 1), repeat=3) if sum(z) % 2 != int(v == 0)]
        groups.append((star, wrong))
    size, profile = count(m, 6, groups)
    assert size == 2**(6*m) - 16
    assert profile == {1: 2**(6*m) - 32, 2: 16}
    print("tetrahedron", m, size, profile)


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    for addresses in (2, 3):
        test_signed_square(addresses)
        test_tetrahedron(addresses)
