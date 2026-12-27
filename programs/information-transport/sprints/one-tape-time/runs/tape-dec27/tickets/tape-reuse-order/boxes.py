"""Exhaust the ordered partitions on three copies of at most three bits."""

from itertools import permutations
from order import changes, partitions


def masks(labels):
    parts = [0] * (max(labels) + 1)
    for i, label in enumerate(labels):
        parts[label] |= 1 << i
    return parts


def check(pi):
    m = len(pi)
    n = 3*m
    seq = (*range(m), *pi, *range(m))
    triples = masks(seq)
    words = {sum(t for j, t in enumerate(triples) if x & (1 << j))
             for x in range(1 << m)}
    # Use exact capacity and change count first, then take cumulative minima.
    best = [[m+1]*n for _ in range(n+1)]
    count = 0
    for labels in partitions(n):
        parts = masks(labels)
        cap = max(a.bit_count() for a in parts)
        runs = changes(labels)
        split = sum(not any(t & a == t for a in parts) for t in triples)
        # After translating one member to zero, each part in isolation must
        # itself give a legal word. All such disjoint projections combine.
        vary = sum(all(w & a in words for a in parts) for w in words)
        assert vary == 1 << (m-split)
        best[cap][runs] = min(best[cap][runs], split)
        count += 1

    tests = 0
    for h in range(1, n+1):
        if h >= 3:
            cost = min(changes([c[i] for i in seq]) for c in partitions(m)
                       if 3*max(a.bit_count() for a in masks(c)) <= h)
        for r in range(n):
            d = min(best[h][r], best[h-1][r], best[h][r-1] if r else m+1)
            best[h][r] = d
            assert (d <= m) == (h*(r+1) >= n)
            if d > m:
                continue
            tests += 1
            if h < 3:
                assert d == m
            else:
                assert cost <= r + 6*d
                assert (cost <= r) == (d == 0)
    return count, tests


if __name__ == "__main__":
    for m in range(1, 4):
        sizes = [check(pi) for pi in permutations(range(m))]
        print("length", m, "partitions", sum(a for a, _ in sizes),
              "feasible budgets", sum(b for _, b in sizes))
