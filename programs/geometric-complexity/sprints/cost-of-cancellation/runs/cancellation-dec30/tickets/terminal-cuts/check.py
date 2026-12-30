"""Finite checks for the paired-terminal digraph. Standard library only."""

from itertools import combinations, product
from random import Random


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def network(m):
    """Split every vertex, including terminals, for unit vertex capacities."""
    k = 2 * m
    cells = [(i, j) for i in range(m) for j in range(m) if i != j]
    n = k + len(cells)
    # Source 2*n, sink 2*n+1. Use a bit row per vertex of the split graph.
    graph = [0] * (2 * n + 2)
    for v in range(n):
        graph[2 * v] = 1 << (2 * v + 1)
    for c, (i, j) in enumerate(cells, start=k):
        for r in range(2):
            graph[2 * (2 * i + r) + 1] |= 1 << (2 * c)
            graph[2 * c + 1] |= 1 << (2 * (2 * j + r))
    return graph


def value(graph, a, b):
    """Unit flow by augmenting paths. Each arc carries at most one path."""
    rows = graph.copy()
    src, dst = len(rows) - 2, len(rows) - 1
    rows[src] = sum(1 << (2 * i) for i in bits(a))
    for j in bits(b):
        rows[2 * j + 1] |= 1 << dst
    count = 0
    while True:
        prev = [-1] * len(rows)
        seen = 1 << src
        queue = [src]
        for u in queue:
            fresh = rows[u] & ~seen
            seen |= fresh
            for v in bits(fresh):
                prev[v] = u
                queue.append(v)
            if prev[dst] >= 0:
                break
        if prev[dst] < 0:
            return count
        v = dst
        while v != src:
            u = prev[v]
            rows[u] ^= 1 << v
            rows[v] |= 1 << u
            v = u
        count += 1


def holes(m):
    # Low k bits encode A. High k bits encode Y minus B.
    k = 2 * m
    full = (1 << k) - 1
    for a in range(k):
        yield (full ^ (1 << (a ^ 1))) | (1 << (k + a))
    for i, j in product(range(m), repeat=2):
        if i != j:
            yield (full ^ (3 << (2 * j))) | (3 << (k + 2 * i))


def hole_support(w):
    k = len(w) // 2
    first = sum(w[:k])
    best = max(w[k + i] - w[i ^ 1] for i in range(k))
    old_gain = old_loss = None
    for i in range(0, k, 2):
        gain = w[k + i] + w[k + i + 1]
        loss = -w[i] - w[i + 1]
        if i:
            best = max(best, gain + old_loss, loss + old_gain)
            gain, loss = max(gain, old_gain), max(loss, old_loss)
        old_gain, old_loss = gain, loss
    return first + best


def supports(w, t):
    """Middle unblocked slice and the entire request hull with rank height."""
    k = len(w) // 2
    s = sorted(w, reverse=True)
    u = sum(s[:k])
    h = hole_support(w)
    good = u - max(0, h + s[k - 1] - s[k] - u)
    low = sum(max(0, a + t) for a in s[:k - 1])
    high = sum(s[:k + 1]) + sum(max(0, a) for a in s[k + 1:]) + k * t
    return good, max(low, high, good + k * t, h + (k - 1) * t)


def check(m):
    k = 2 * m
    full = (1 << k) - 1
    graph = network(m)
    banned = set(holes(m))
    assert len(banned) == m * (m + 1)
    assert all((a ^ b).bit_count() >= 4 for a, b in combinations(banned, 2))
    heights = []
    for x in range(1 << (2 * k)):
        a, c = x & full, x >> k
        r = value(graph, a, full ^ c) + c.bit_count()
        assert r == min(k, x.bit_count()) - (x in banned), (m, x, r)
        heights.append(r)
    bases = [x for x, r in enumerate(heights) if x.bit_count() == r == k]
    rng = Random(20261230 + m)
    prices = [([0] * (2 * k), t) for t in (-1, 0, 1)]
    prices += [([int(x >> i & 1) for i in range(2 * k)], 0) for x in banned]
    prices += [([rng.randrange(-2, 3) for _ in range(2 * k)], t)
               for t in range(-3, 4) for _ in range(5)]
    ties = 0
    for w, t in prices:
        scores = [0]
        for cost in w:
            scores.extend([a + cost for a in scores])
        assert hole_support(w) == max(scores[x] for x in banned)
        best, total = supports(w, t)
        assert best == max(scores[x] for x in bases)
        full_scores = [a + t * b for a, b in zip(scores, heights)]
        assert total == max(full_scores)
        ties += full_scores.count(total) > 1
    print(f"m={m}: {len(heights)} requests, {len(banned)} holes, "
          f"{len(prices)} prices, {ties} with tied requests")


if __name__ == "__main__":
    for groups in range(1, 5):
        check(groups)
