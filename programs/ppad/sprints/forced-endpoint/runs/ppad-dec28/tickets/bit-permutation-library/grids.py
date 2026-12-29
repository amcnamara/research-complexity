"""Finite checks for the two grids used in endpoints.md."""
from itertools import combinations, permutations, product
from random import Random


def is_acyclic(pairs):
    # Disjoint banks even when the numerical cell labels coincide.
    groups = {}
    for a, b in pairs:
        i, j = (0, a), (1, b)
        left, right = groups.get(i, {i}), groups.get(j, {j})
        if left == right:
            return False
        both = left | right
        for x in both:
            groups[x] = both
    return True


def tiny(n):
    choices = list(product(range(n), repeat=2))
    total = bad = 0
    for edges in product(choices, repeat=3):
        bad += not is_acyclic(edges)
        total += 1
    # Through three edges every cycle is a repeated edge.
    assert total-bad == n*n * (n*n-1) * (n*n-2)
    assert 15*bad <= total
    print("cells per bank, draws, cyclic:", n, total, bad)


def potentials(edges, x):
    adj = {}
    for i, (a, b) in enumerate(edges):
        v, w = (0, a), (1, b)
        for u, t in ((v, w), (w, v)):
            adj.setdefault(u, []).append((t, int(i in x)))
    labels = {}
    for v in adj:
        if v in labels:
            continue
        labels[v] = 0
        stack = [v]
        while stack:
            a = stack.pop()
            for b, c in adj[a]:
                if b not in labels:
                    labels[b] = labels[a] ^ c
                    stack.append(b)
                assert labels[a] ^ labels[b] == c
    return labels


def projection(k, height, width):
    rng = Random(29)
    indices = range(k)
    seeds = []
    for _ in range(16):
        seeds.append(tuple(([rng.randrange(height) for _ in indices],
                            [rng.randrange(width) for _ in indices]) for _ in (0, 1)))
    count = largest = checked_pairs = 0
    for p in permutations(indices):
        for seed, functions in enumerate(seeds):
            pairs = [tuple((r[i], c[p[i]]) for r, c in functions) for i in indices]
            if is_acyclic(pairs):
                break
        else:
            raise AssertionError("finite sample of grid pairs did not cover all wirings")
        largest = max(largest, seed+1)
        (r1, c1), (r2, c2) = functions
        for x in combinations(indices, k//2):
            z = {p[i] for i in x}
            cells = potentials(pairs, x)
            # Extract genuinely local row and column messages.
            rows = [([cells.get((0, (r1[i], j)), 0) for j in range(width)],
                     [cells.get((1, (r2[i], j)), 0) for j in range(width)]) for i in indices]
            cols = [([cells.get((0, (i, c1[j])), 0) for i in range(height)],
                     [cells.get((1, (i, c2[j])), 0) for i in range(height)]) for j in indices]
            for i, j in product(indices, repeat=2):
                a = rows[i][0][c1[j]] ^ rows[i][1][c2[j]]
                b = cols[j][0][r1[i]] ^ cols[j][1][r2[i]]
                assert a == b
                allowed = a == int(i in x) and b == int(j in z)
                assert p[i] != j or allowed
                assert not allowed or (i in x) == (j in z)
                checked_pairs += 1
            count += 1
    print("k, height, width, seeds needed, instances, local pairs:",
          k, height, width, largest, count, checked_pairs)


def spliced():
    identity = (0, 1, 2, 3)
    swap = (2, 1, 0, 3)
    x = z = {0, 1}
    tables = [{(i, j): int(i in x) for i, j in product(identity, repeat=2)},
              {(i, j): 0 for i, j in product(identity, repeat=2)}]

    def valid(p, source, target, banks):
        return len(source) == 2 and {p[i] for i in source} == target and all(
            banks[0][i, j] ^ banks[1][i, j] == int(i in source)
            for i, j in enumerate(p))

    assert valid(identity, x, z, tables)
    assert not valid(swap, x, z, tables)
    assert valid(swap, x, {swap[i] for i in x}, tables)
    for keep, source_fixed in product(range(2), repeat=2):
        source = x if source_fixed else {i for i, j in enumerate(swap) if j in z}
        target = {swap[i] for i in source}
        banks = [t.copy() for t in tables]
        for i, j in enumerate(swap):
            banks[1-keep][i, j] = int(i in source) ^ banks[keep][i, j]
        assert valid(swap, source, target, banks)
        assert banks[keep] == tables[keep]
        assert source == x if source_fixed else target == z
    print("spliced negative extends all five projections")


if __name__ == "__main__":
    spliced()
    tiny(12)
    projection(4, 4, 4)
    projection(6, 5, 5)
    projection(6, 3, 8)
