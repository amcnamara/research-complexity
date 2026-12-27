"""Finite controls for the exact-weight disjoint flip assertion.

A position is a labelled edge. Each edge tuple lists its left endpoint first.
All examples are auxiliary graphs, with no extrapolation to large circuits.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


def counts(edges, x):
    out = [0] * (max(max(edge) for edge in edges) + 1)
    for i, (u, v) in enumerate(edges):
        out[u] += (x >> i) & 1
        out[v] += (x >> i) & 1
    return tuple(out)


def directed(edges, x):
    return [edge if (x >> i) & 1 else edge[::-1] for i, edge in enumerate(edges)]


def circuits(arcs):
    """Directed simple cycles, with distinct identities for parallel edges."""
    adj = defaultdict(list)
    for i, (u, v) in enumerate(arcs):
        adj[u].append((i, v))
    found = set()

    def walk(start, u, seen, used):
        for i, v in adj[u]:
            if v == start:
                found.add(used | (1 << i))
            elif v > start and v not in seen:
                walk(start, v, seen | {v}, used | (1 << i))

    for root in list(adj):
        walk(root, root, {root}, 0)
    return found


def unions(masks):
    """For each obtainable union, track the most disjoint pieces forming it."""
    best = {0: 0}
    for piece in masks:
        assert piece
        for used, amount in list(best.items()):
            if not used & piece:
                both = used | piece
                best[both] = max(best.get(both, 0), amount + 1)
    return best


def all_words(name, edges):
    fibers = defaultdict(list)
    for x in range(1 << len(edges)):
        fibers[counts(edges, x)].append(x)
    dims = Counter()
    for words in fibers.values():
        for x in words:
            changes = {x ^ y for y in words}
            by_cycles = unions(circuits(directed(edges, x)))
            by_counts = unions(changes - {0})
            assert by_counts.keys() == changes
            assert by_cycles == by_counts
            dims[max(by_counts.values())] += 1
    print(name, "fibers", len(fibers), "dimension counts", sorted(dims.items()))
    assert sum(dims.values()) == 1 << len(edges)


def layers(length, closed):
    """Two parallel positions between consecutive vertices, always forward."""
    assert length % 2 == 0
    n_vertices = length if closed else length + 1
    arcs = [(i, (i + 1) % n_vertices) for i in range(length) for _ in range(2)]
    edges = [(u, v) if u % 2 == 0 else (v, u) for u, v in arcs]
    x = sum((u % 2 == 0) << i for i, (u, _) in enumerate(arcs))
    assert directed(edges, x) == arcs
    changes = {x ^ y for y in range(1 << len(edges))
               if counts(edges, y) == counts(edges, x)}
    cycles = circuits(arcs)
    best = unions(cycles)
    assert best.keys() == changes
    assert max(best.values()) == (2 if closed else 0)
    assert {mask.bit_count() for mask in cycles} == ({length} if closed else set())
    print("ring" if closed else "path", "fiber", len(changes),
          "cycles", len(cycles), "packing", max(best.values()))


def fourth_trace(x):
    """Signed adjacency of doubled K2,2 in edge order given below."""
    a, b, c, d = (2 * ((x >> i) & 3).bit_count() - 2 for i in range(0, 8, 2))
    return 2 * ((a*a + b*b)**2 + (c*c + d*d)**2 + 2 * (a*c + b*d)**2)


def small_labels():
    # Uniform linear images of three bits into two and all four-entry lookups.
    trial = Counter()
    for a, b in product(range(8), repeat=2):
        keys = [((a & i).bit_count() % 2) + 2 * ((b & i).bit_count() % 2)
                for i in range(8)]
        for table in range(16):
            x = sum(((table >> key) & 1) << i for i, key in enumerate(keys))
            trial[x] += 1
    twice = Counter()
    for x, cx in trial.items():
        for y, cy in trial.items():
            twice[x ^ y] += cx * cy

    def mean(dist, f):
        return Fraction(sum(times * f(x) for x, times in dist.items()), dist.total())

    peak = Fraction(0)
    for support in range(1, 256):
        if support.bit_count() > 4:
            continue

        def sign(x):
            return (-1) ** ((x & support).bit_count() % 2)

        bias = mean(trial, sign)
        assert abs(bias) <= Fraction(support.bit_count() - 1, 4)
        assert mean(twice, sign) == bias**2
        peak = max(peak, abs(bias))
    # Differences in expected trace come only from nonempty odd supports.
    uniform = mean(Counter(range(256)), fourth_trace)
    first, second = [mean(dist, fourth_trace) for dist in (trial, twice)]
    walks = fourth_trace(255)
    assert abs(first - uniform) <= peak * (walks - uniform)
    assert abs(second - uniform) <= peak**2 * (walks - uniform)
    print("max bias", peak, "mean fourth trace (uniform, once, twice)",
          uniform, first, second)


if __name__ == "__main__":
    all_words("parallel", [(0, 1)] * 6)
    all_words("doubled K2,2", [(u, v) for u in (0, 1) for v in (2, 3)
                               for _ in range(2)])
    all_words("K3,3", list(product(range(3), range(3, 6))))
    all_words("cycle 10", [(i, (i + j) % 10)
                           for i in range(0, 10, 2) for j in (-1, 1)])
    layers(6, False)
    layers(6, True)
    small_labels()
