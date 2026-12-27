"""Finite tests for the cut argument. Run with Python 3 and assertions enabled."""

from itertools import combinations_with_replacement, product


def loads():
    cases = 0
    for size in range(1, 7):
        for t in range(1, size + 1):
            for r in range(1, t + 1):
                d = t - r + 1
                for used in product(range(t + 1), repeat=4):
                    lost = [size if u >= d else u for u in used]
                    assert d * sum(lost) <= size * sum(used)
                    assert all(u + r <= t for u, z in zip(used, lost) if z < size)
                    cases += 1
    # Previously selected inputs in a partially filled block also count.
    size, t, r = 7, 5, 3
    used = (3, 1)
    assert size * sum(used) >= (t - r + 1) * (size + 1)
    return cases


def connected(n, edges):
    seen = {0}
    for _ in range(n):
        for x, y in edges:
            if x in seen or y in seen:
                seen.update((x, y))
    return len(seen) == n


def nonreturning(n, edges, length):
    # A loop has two distinct orientations. Only the twin arc is forbidden.
    arcs = [a for x, y in edges for a in ((x, y), (y, x))]
    follow = [[j for j, (z, _) in enumerate(arcs) if z == y and j != (i ^ 1)]
              for i, (_, y) in enumerate(arcs)]
    # Counts by starting vertex and last arc, then by ordered endpoint pair.
    ways = [[int(x == u) for x, _ in arcs] for u in range(n)]
    for step in range(1, length + 1):
        pairs = [[0] * n for _ in range(n)]
        new = [[0] * len(arcs) for _ in range(n)]
        for u, row in enumerate(ways):
            for i, count in enumerate(row):
                pairs[u][arcs[i][1]] += count
                for j in follow[i]:
                    new[u][j] += count
        yield [value for row in pairs for value in row]
        ways = new


def graph_checks():
    sparse = dense = 0
    for v in range(1, 5):
        choices = list(combinations_with_replacement(range(v), 2))
        for e in range(max(0, v - 1), 6):
            for edges in combinations_with_replacement(choices, e):
                if not connected(v, edges):
                    continue
                if e <= v:
                    for counts in nonreturning(v, edges, 12):
                        assert max(counts) <= 2
                    sparse += 1
                else:
                    # Smallest power-of-two ambient size and first eligible length.
                    n = (e - 1).bit_length()
                    N = 2**n
                    ell = 2 + n * N // (e - v)
                    assert (e - v) * (ell - 1) > n * N
                    final = list(nonreturning(v, edges, ell))[-1]
                    assert sum(final) > 2 * v * v
                    assert max(final) >= 3
                    dense += 1
    return sparse, dense


def occupied_example():
    # First forks u and v represent x and y. An arc from u to v creates
    # an occupied endpoint whose representative has already been selected.
    graph = dict(x="u", y="v", u="vw", v="wz", w="z", z="T", T="")

    def targets(node):
        while len(graph[node]) == 1:
            node = graph[node]
        return node

    reps = {x: targets(x) for x in "xy"}
    selected = set(reps.values())
    ends = [targets(n) for r in selected for n in graph[r]]
    assert sorted(ends) == ["T", "T", "T", "v"]
    assert len(set(ends)) == len(selected)
    cut = set(ends) - selected
    assert cut == {"T"} and len(cut) < len(selected)



def boundary_checks():
    # K = 2. The first batch of R fresh inputs saturates R/d blocks exactly.
    # In both examples the entire numerator in (5) is spent at equality.
    for n, d, gates in [(16, 17, 122559), (18, 1, 391359)]:
        N, B, D, K = 2**n, 256, 400, 2
        ell = n + 1
        R = 9 * ell
        t = R + d - 1
        assert R <= t <= B and R % d == 0 and N % B == 0
        assert 3 * N - gates - 4 * D - 1 == N + 3 * B * R * (K - 1) // d
        hits = [d] * (R // d) + [0] * (N // B - R // d)
        assert sum(hits) == R
        excluded = sum(B if a >= d else a for a in hits)
        assert excluded * d == B * R
        assert 3 * (N - excluded) - gates - 4 * D - 1 == N

    # A warning against multiplying separate image bounds.
    def encode(x, y):
        return 1 + x if x == y else 0

    for x in range(4):
        assert len({encode(x, y) for y in range(4)}) == 2
        assert len({encode(y, x) for y in range(4)}) == 2
    assert len({encode(x, y) for x, y in product(range(4), repeat=2)}) == 5


if __name__ == "__main__":
    print("block profiles", loads())
    print("connected multigraphs (at most one cycle, positive excess)", graph_checks())
    occupied_example()
    boundary_checks()
    print("nested representatives, equality cases and image control verified")
