"""Check the split report on small disk chains, using only elementary collapses.

Run with Python 3.12+.  A bit mask represents an F2 sum, not a real span.
We merge readings by their complete Boolean truth tables.  The rank check
uses the real inner products of centered tables, computed with integers.
"""

from functools import cache
from math import comb


def balanced(s, k):
    q, r = divmod(s, k)
    return k * comb(q, 2) + q * r


def optimum(m, g):
    return max(m - g - 2, 0) + balanced(max(m - 2, 0), 2 * (g + 1))


def check(m):
    # Edges numbered 0..m are crossings. The remaining m edges are sides.
    edges = [(i, i + d) for d in (1, 2) for i in range(m + 2 - d)]
    triangles = tuple(
        (1 << i) | (1 << (i + 1)) | (1 << (m + 1 + i)) for i in range(m)
    )
    crossings = (1 << (m + 1)) - 1
    size = 1 << (m + 2)
    vertices = [sum(((x >> i) & 1) << x for x in range(size)) for i in range(m + 2)]
    raw = [vertices[a] ^ vertices[b] for a, b in edges]

    @cache
    def table(mask):
        if mask == 0:
            return 0
        bit = mask & -mask
        return raw[bit.bit_length() - 1] ^ table(mask ^ bit)

    free = set(vertices + raw + [0])
    audit = set(free)
    best = [None] * (m + 1)
    totals = [0] * (m + 1)

    def visit(remaining, words, reports, gaps):
        if not remaining:
            n = len(reports)
            totals[gaps] += 1
            if best[gaps] is None or n < best[gaps]:
                best[gaps] = n
            return
        for face in remaining:
            rest = tuple(t for t in remaining if t != face)
            free_edges = face
            for other in rest:
                free_edges &= ~other
            while free_edges:
                pivot = free_edges & -free_edges
                free_edges ^= pivot
                # Replace the pivot in every old mark by the other two edges.
                new = tuple(w ^ face if w & pivot else w for w in words)
                extra = set()
                for original, word in zip(raw, new, strict=True):
                    left = table(word & crossings)
                    right = table(word & ~crossings)
                    assert left ^ right == original and word & pivot == 0
                    extra.update((left, right))
                audit.update(extra)
                visit(rest, new, reports | (extra - free), gaps + int(pivot > crossings))

    visit(triangles, tuple(1 << i for i in range(len(raw))), set(), 0)
    # For different truth tables f,h, the signed character product equals
    # +1 exactly where f == h. Include the zero table (constant character).
    for t in audit:
        for u in audit:
            if t != u:
                assert (t ^ u).bit_count() * 2 == size
    assert best == [optimum(m, g) for g in range(m + 1)], best
    print(f"triangles={m} orders={sum(totals)} minimum by side pivots={best}")


if __name__ == "__main__":
    for length in range(1, 7):
        check(length)
