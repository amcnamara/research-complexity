"""Finite check for the two-isolate example in components.md."""
from itertools import combinations


def check():
    sizes = set()
    hits = 0
    checked = 0
    for m in range(1, 7):
        edges = list(combinations(range(m), 2))
        for mask in range(1 << len(edges)):
            graph = [set() for _ in range(m)]
            for j, (v, w) in enumerate(edges):
                if mask >> j & 1:
                    graph[v].add(w)
                    graph[w].add(v)
            if not all(1 <= len(N) <= 3 for N in graph):
                continue
            checked += 1
            centers = {
                v for v, N in enumerate(graph)
                if len(N) >= 2 and all(graph[u] == {v} for u in N)
            }
            assert 3 * len(centers) <= m
            parts = []
            unseen = set(range(m))
            while unseen:
                v = unseen.pop()
                part = {v}
                stack = [v]
                while stack:
                    new = graph[stack.pop()] & unseen
                    unseen -= new
                    part.update(new)
                    stack.extend(new)
                parts.append((len(part), len(part) - 2 * len(part & centers)))
            assert all(score > 0 for _, score in parts)
            balanced = 2 * (len(centers) + 2) == m + 2
            assert balanced == (sum(score for _, score in parts) == 2)
            if balanced:
                hits += 1
                sizes.add(m + 2)
                if m == 6:
                    assert sorted(parts) == [(3, 1), (3, 1)]
    assert sizes == {4, 6, 8}
    print(checked, "labelled nonisolated parts,", hits, "hits, sizes", sorted(sizes))


if __name__ == "__main__":
    check()
