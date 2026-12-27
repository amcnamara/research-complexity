"""Finite checks of the rank argument and the replacement of edges by products."""

from collections import Counter, deque
from itertools import combinations, product


def rank(words):
    basis = {}
    for w in words:
        while w:
            i = w.bit_length()
            if i not in basis:
                basis[i] = w
                break
            w ^= basis[i]
    return len(basis)


def submatrix(a, rows, cols):
    return [sum(((a[i] >> j) & 1) << k for k, j in enumerate(cols)) for i in rows]


def transpose(a):
    return [sum(((w >> j) & 1) << i for i, w in enumerate(a)) for j in range(len(a))]


def kernel_reads(a):
    # Redundant coordinates, one per kernel word. The functionals are unchanged.
    kern = [x for x in range(1 << len(a)) if all((x & w).bit_count() % 2 == 0 for w in a)]
    assert len(kern) == 1 << (len(a) - rank(a))
    return [sum(((w >> i) & 1) << j for j, w in enumerate(kern)) for i in range(len(a))]


def tensors(p, q):
    return sum(q << (i * 8) for i in range(p.bit_length()) if p >> i & 1)


def split(a, stats):
    n, r = len(a), rank(a)
    p, q = kernel_reads(transpose(a)), kernel_reads(a)
    idx = range(n)
    for chosen in combinations(idx, n - r):
        if rank(p[i] for i in chosen) == rank(q[i] for i in chosen) == n - r:
            for factors, words in ((p, transpose(a)), (q, a)):
                for row in words:
                    total = 0
                    for j in idx:
                        if row >> j & 1:
                            total ^= factors[j]
                    assert total == 0
            stats["direct"] += 1
            return n - r
    stats["split"] += 1
    for mask in range(1, (1 << n) - 1):
        s = [i for i in idx if mask >> i & 1]
        t = [i for i in idx if not (mask >> i & 1)]
        left, right = rank(p[i] for i in s), rank(q[i] for i in t)
        assert left == len(s) + rank(submatrix(a, t, idx)) - r
        assert right == len(t) + rank(submatrix(a, idx, s)) - r
        if left + right < n - r:
            block, other = submatrix(a, s, s), submatrix(a, t, t)
            assert rank(block) + rank(other) < r
            return split(block, stats) + split(other, stats)
    raise AssertionError("missing partition")


def diagonal():
    stats = Counter()
    for n in range(1, 6):
        # All diagonal-one subcubic matrices through order five.
        rows = [[w for w in range(1 << n) if w & (1 << i) and w.bit_count() <= 3]
                for i in range(n)]
        for a in product(*rows):
            if max(w.bit_count() for w in transpose(a)) > 3:
                continue
            stats["tested"] += 1
            assert split(a, stats) >= n - rank(a)
    assert stats["split"] > 0
    print("diagonal", dict(stats))


def ball(adj, start, depth):
    seen = {start}
    queue = deque([(start, 0)])
    while queue:
        v, d = queue.popleft()
        if d < depth:
            for w in adj[v]:
                if w not in seen:
                    seen.add(w)
                    queue.append((w, d + 1))
    return seen


def plug():
    # Fano incidence, with a cyclic difference set giving a diagonal matching.
    a = [sum(1 << ((i + d) % 7) for d in (0, 1, 3)) for i in range(7)]
    assert rank(a) == 4
    p, q = kernel_reads(transpose(a)), kernel_reads(a)
    marks = next(s for s in combinations(range(7), 3)
                 if rank(p[i] for i in s) == rank(q[i] for i in s) == 3)

    def coords(reads):
        basis = {}
        for mask in range(8):
            w = 0
            for b, k in enumerate(marks):
                if mask >> b & 1:
                    w ^= reads[k]
            basis[w] = mask
        return [basis[w] for w in reads]

    p, q = coords(p), coords(q)
    copies, g = 7, 6
    adj = [dict() for _ in range(4 + copies * 14)]

    def add(u, v, t):
        assert u != v and v not in adj[u] and u not in adj[v]
        adj[u][v] = adj[v][u] = t

    free = []
    for c in range(copies):
        base = 4 + c * 14
        for i, row in enumerate(a):
            for j in range(7):
                if row >> j & 1:
                    add(base + i, base + 7 + j, tensors(p[i], q[j]) << (24*c))
            if i in marks:
                free.append((base + i, base + 7 + i))
    # Interleave copies so that more than one independent mark per copy is used.
    free.sort(key=lambda e: (e[0] - 4) % 14)

    def incident(v):
        word = 0
        for t in adj[v].values():
            word ^= t
        return word

    assert not any(incident(v) for v in range(len(adj)))
    expected = [0] * len(adj)
    used = []
    for u, v in combinations(range(4), 2):
        far = ball(adj, u, g) | ball(adj, v, g)
        # Prefer a second mark in a used copy whenever both ports are far enough.
        candidates = [(i, j) for i, j in free if i not in far and j not in far]
        x, y = min(candidates, key=lambda e: e[0])
        free.remove((x, y))
        used.append((x - 4) // 14)
        z = adj[x].pop(y)
        assert z == adj[y].pop(x) and z.bit_count() == 1
        add(u, x, z)
        add(v, y, z)
        expected[u] ^= z
        expected[v] ^= z
    assert len(set(used)) < len(used)
    assert [incident(i) for i in range(len(adj))] == expected
    assert all(len(a) == 3 for a in adj)
    for i, entries in enumerate(adj):
        for j in list(entries):
            if i < j:
                t = adj[i].pop(j)
                assert adj[j].pop(i) == t
                assert j not in ball(adj, i, g - 2)
                add(i, j, t)
    print("Fano splice", len(adj), "vertices, copies used in order", used)


if __name__ == "__main__":
    diagonal()
    plug()
