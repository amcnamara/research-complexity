"""Finite controls for names.md. These do not verify any asymptotic premise."""

from itertools import combinations, permutations, product
from math import comb, isqrt


def triangles(r):
    # Small enumerations of the short-gap block, without assuming tightness.
    triples = [range(3 * i, 3 * i + 3) for i in range(r)]
    columns = range(3 * r, 4 * r)
    free = [(a[0], b) for a in triples for b in columns]
    fixed = [e for a in triples for e in combinations(a, 2)]
    edges = free + fixed
    independent = [sum(1 << i for i, (a, b) in enumerate(edges) if a in z and b in z)
                   for z in map(set, combinations(range(4 * r), 2 * r + 1))]
    top = (1 << len(edges)) - 1
    total = 0
    for p in range(1 << len(free)):
        graph = top ^ p
        assert all(graph & m for m in independent)
        minimum = len(edges)
        mask = graph
        while True:
            total += 1
            if all(mask & m for m in independent):
                minimum = min(minimum, mask.bit_count())
            if not mask:
                break
            mask = (mask - 1) & graph
        pm = any(all(graph & (1 << (r * i + j)) for i, j in enumerate(perm))
                 for perm in permutations(range(r)))
        assert minimum >= 2 * r and (minimum == 2 * r) == pm
        assert graph.bit_count() - 2 * r <= 4 * r
    return total


def join():
    """Tabulate every extension of two tiny joined blocks via subset tables."""
    def table(v):
        edges = list(combinations(range(v), 2))
        sizes = [0] * (1 << len(edges))
        for i in range(v + 1):
            for group in map(set, combinations(range(v), i)):
                need = sum(1 << bit for bit, (a, b) in enumerate(edges)
                           if a in group and b in group)
                for graph in range(len(sizes)):
                    if graph & need == need:
                        sizes[graph] = i
        return sizes

    # k=2 on three vertices and a six-vertex independent block.
    # Reach a target adding at least one edge beyond the full data graph.
    data, extra = table(3), table(6)
    target = 4
    count = 0
    for g, d in enumerate(data):
        if d > 2:
            continue
        assert d + extra[0] <= 3 and g.bit_count() < target
        hits = set()
        for bigger, e in enumerate(data):
            if g & bigger != g:
                continue
            for y, fresh in enumerate(extra):
                count += 1
                if e + fresh <= 3:
                    hits.add(bigger.bit_count() + y.bit_count())
        assert (target not in hits) == (d == 2)
        assert hits == set(range(g.bit_count(), max(hits) + 1))
    return count


def pivots():
    # Monotone endpoint checks for outside deficits 0..v (native uses zero).
    count = 0
    for v in range(1024, 65537):
        u = v // 32
        k = (u + 1) // 2
        h = (v + 1) // 2 - 1
        assert h - k - 1 >= 0
        size = v - u - h + k + 1
        for n, d, bmax in ((comb(v, 2), 2, 0), (8 * v * v, 6, v),
                           (8 * (v + 1) ** 2 - 1, 6, v)):
            deficit = (n + 1) >> (d + 1)
            prev = (n + 1) >> d
            low = comb(size, 2)
            high = bmax + low + comb(u, 2)
            assert high - size * size // 4 < deficit < low <= high < prev
            count += 1
    return count


def gaps():
    # Check the counts and the slack against simultaneous rounding changes.
    count = 0
    for v in [2048, 2049, 3073, 8191, 8192, 16384, 65535, 65536, 1000000]:
        h = (v + 1) // 2 - 1
        left, right = v * v // 512, v * v // 256
        w = right - left + 1
        for p in set(range(1, 400)) | {1 << i for i in range(w.bit_length())}:
            length = (w + p - 1) // p
            if length <= v // 64:
                continue
            u = isqrt(length) // 8
            k = (u + 1) // 2
            c = v - u - h + k
            assert u * 128 <= v and 1 + comb(u, 2) < length
            for delta, shift in product((left, left + 1, (left + right) // 2,
                                         right - 1, right), (0, 1, v // 2, v)):
                f = delta - shift + 1
                s = (1 + isqrt(1 + 8 * (f - c))) // 2
                z = f - c - comb(s, 2)
                assert 0 <= z < s and 32 * s >= v >= 8 * s
                parts = [(s + 1, 1), (3, z), (2, c - s - 2 * z), (1, h - k - c + s + z - 1)]
                assert all(number >= 0 for _, number in parts)
                assert sum(number for _, number in parts) == h - k
                assert sum(size * number for size, number in parts) == v - u
                assert sum(comb(size, 2) * number for size, number in parts) == f
                assert (s + 1) ** 2 // 4 > 1 + comb(u, 2)
                count += 1
    return count


if __name__ == "__main__":
    print("triangle deletions:", sum(map(triangles, (1, 2))))
    print("joined extensions:", join())
    print("dyadic inequalities:", pivots())
    print("long gap placements:", gaps())
