"""Expand and check signed ORD identities. No optimization or LP dependencies."""
from collections import Counter
from functools import cache
from itertools import combinations


def star(s, i):
    return frozenset((i, j) for j in s if i != j)


def mixed(u, v, s):
    """Appendix C, two orientations for each local minimum in s."""
    for k in s:
        for i, j in [(u, v), (v, u)]:
            yield star(s, k) | {(k, i), (i, j), (j, k)}


def appendix(s):
    """Triangle terms only. Lists are expanded before any merging."""
    if len(s) < 3:
        return
    u, v, *rest = s
    for i, j in [(u, v), (v, u)]:
        for _, edges in appendix([i] + rest):
            yield 1, edges | {(i, j)}
    for edges in mixed(u, v, rest):
        yield 1, edges


def shared(s):
    """Every term touches s[0]. The first half is the block R."""
    n = len(s)
    if n <= 5:
        yield from appendix(s)
        return
    r, b = s[:n // 2], s[n // 2:]
    pivot, *tail = r
    yield from shared(r)
    for i in b:
        root = star(b, i)
        guard = root | {(i, pivot)}
        for c, edges in shared([i] + tail):
            yield c, guard | edges
        for c, edges in shared(r):
            yield -c, guard | edges
        for edges in mixed(i, pivot, tail):
            yield 1, root | edges
    for j in r:
        for c, edges in shared([j] + b):
            yield c, star(r, j) | edges


@cache
def signs(n):
    if n <= 5:
        return 2**n - 2*n, 0
    b = n // 2
    a = n - b
    p, q = signs(b)
    u, v = signs(a + 1)
    return p + a*(p + q + 2*(b-1)) + b*u, q + a*(p + q) + b*v


def check(s, expand, expected, exhaustive):
    n = len(s)
    coeffs = Counter()
    for c, edges in expand(s):
        assert any(s[0] in e for e in edges)
        assert len(edges) <= n
        assert all(i != j and (j, i) not in edges for i, j in edges)
        triangles = sum((j, k) in edges and (k, i) in edges
                        for i, j in edges for k in s)
        assert triangles == 3  # each cycle seen from three starts
        coeffs[edges] += c
    for i in s:
        coeffs[star(s, i)] += 1
    counts = Counter(c for c in coeffs.values() if c)
    p, q = expected
    assert counts == Counter({1: p+n, -1: q})
    assert max(len(e) for e, c in coeffs.items() if c) == (n if n >= 3 else n-1)
    if exhaustive:
        # Each row index is a tournament. Enumerate only free bits of each term.
        bits = {e: 1 << i for i, e in enumerate(combinations(s, 2))}
        size = 1 << len(bits)
        sums = [0] * size
        for edges, c in coeffs.items():
            base = sum(bits[i, j] for i, j in edges if i < j)
            free = size - 1 - base - sum(bits[j, i] for i, j in edges if j < i)
            mask = free
            while True:
                sums[base | mask] += c
                if not mask:
                    break
                mask = (mask - 1) & free
        assert sums.count(1) == size
    return p+n, q, p+n+q


if __name__ == "__main__":
    print("n positive negative mass appendix tournaments_per_identity")
    for n in range(1, 17):
        labels = list(range(n))
        exhaustive = n <= 7
        if exhaustive:
            check(labels, appendix, (2**n - 2*n, 0), True)
        counts = check(labels, shared, signs(n), exhaustive)
        print(n, *counts, 2**n-n, 2**(n*(n-1)//2) if exhaustive else "-")
