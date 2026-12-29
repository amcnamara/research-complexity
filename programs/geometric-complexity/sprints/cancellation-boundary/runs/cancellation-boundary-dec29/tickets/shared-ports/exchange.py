"""Finite checks for the exchange proof.  No third-party dependencies."""

from collections import Counter
from itertools import product
from math import comb


def partitions(items):
    """Involutions, including fixed points for paths with only one port."""
    if not items:
        yield ()
        return
    for tail in partitions(items[1:]):
        yield ((items[0],),) + tail
    for i in range(1, len(items)):
        for tail in partitions(items[1:i] + items[i + 1 :]):
            yield ((items[0], items[i]),) + tail


def can_split(paths, n):
    # A direct search, independent of the Euler tour proof. Simultaneously
    # complementing all colors lets us fix the first path's color to 0.
    indices = {x: i for i, path in enumerate(paths) for x in path}
    tests = []
    for x in range(0, 3 * n, 3):
        mask = sum(1 << j for j in {indices[x + i] for i in range(3)})
        tests.append(mask)
    return any(
        all(0 < (bits & mask) < mask for mask in tests)
        for bits in range(0, 1 << len(paths), 2)
    )


def switched_triples():
    for n, expected in enumerate((1, 4, 76, 2620, 140152)):
        if not n:
            continue
        counts = Counter()
        for paths in partitions(tuple(range(3 * n))):
            assert can_split(paths, n)
            crossing = any(p[0] // 3 != p[-1] // 3 for p in paths)
            counts[crossing] += 1
        assert sum(counts.values()) == expected and counts[False] == 4**n
        print(n, "triples:", expected, "partitions,", counts[True], "cross blocks")


def matching_table(n, edges, required=0):
    """Maximum by exact saturation of the first n vertices, counting ties."""
    best, ties = {}, Counter()
    for use in product((0, 1), repeat=len(edges)):
        occupied = score = 0
        for take, (i, j, value) in zip(use, edges):
            if take:
                ends = (1 << i) | (1 << j)
                if occupied & ends:
                    break
                occupied |= ends
                score += value
        else:
            if occupied & required != required:
                continue
            word = occupied & ((1 << n) - 1)
            if word not in best or score > best[word]:
                ties[word] = 0
                best[word] = score
            if best[word] == score:
                ties[word] += 1
    return best, ties


def prices():
    # Arbitrary joint price on two ports with both private and shared choices.
    for b, l, r, d in product(range(-2, 3), repeat=4):
        w = min(d, 0)
        graph = [(0, 2, l + w), (1, 3, r + w), (0, 4, l), (1, 4, r), (0, 1, l+r+d)]
        table, _ = matching_table(2, graph)
        for i, j in product((0, 1), repeat=2):
            assert b + table[i + 2*j] == b + l*i + r*j + d*i*j

    # A signed, nonbipartite graph. Vertex 6 is mandatory and shared by
    # both triples. Cross-edges and competing auxiliary choices can tie.
    graph = [(i, 6, i % 3 - 1) for i in range(6)]
    graph += [(6, 7, 0), (0, 1, 0), (3, 4, 0), (2, 5, -1), (0, 4, 0), (1, 3, 0)]
    table, ties = matching_table(6, graph, 1 << 6)
    codes = (0, 7, 56, 63)
    assert all(x in table for x in codes) and max(ties[x] for x in codes) > 1
    for x, y in product(codes, repeat=2):
        delta = x ^ y
        options = [
            table[x ^ z] + table[y ^ z]
            for z in range(64)
            if z & ~delta == 0 and (x ^ z) in table and (y ^ z) in table
            and all(not delta & m or 0 < z & m < m for m in (7, 56))
        ]
        assert max(options) >= table[x] + table[y]
    print("625 signed pairs and 16 ordered endpoint tests, maximum endpoint tie", max(ties[x] for x in codes))


def sharpness():
    graph = [(i, i + 3, -1) for i in range(3)]
    graph += [(0, 1, -1), (0, 2, -1), (1, 2, -1)]
    center, _ = matching_table(3, graph)
    for x in range(8):
        s = x.bit_count()
        target = max(0, 2*s - 3) - s
        assert center[x] == -((s+1)//2)
        assert center[x] == target - 2 * int(x == 7)
        assert max(center[x], center[7 ^ x]) == target
    # A Hamming ball of radius one around each of 000 and 111 covers
    # the binary 3-cube. Shifting the two graphs by 1 attains error 1.
    errors = set()
    for xyz in product(range(8), repeat=3):
        f = sum(-int(x not in (0, 7)) for x in xyz)
        approx = 1 + max(sum(center[x ^ c] for x in xyz) for c in (0, 7))
        errors.add(approx - f)
    assert errors == {-1, 1}
    assert 2 * sum(comb(3, i) for i in range(2)) == 2**3
    print("all 512 inputs meet the two-alternative radius-one bound")


if __name__ == "__main__":
    switched_triples()
    prices()
    sharpness()
