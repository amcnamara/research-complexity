"""Bounded checks for the conditional mass constraint and the rank assembly."""
from itertools import product

if not __debug__:
    raise RuntimeError("Use Python without -O")

Y, Z = range(3), range(3, 6)
V = list(Y) + list(Z)
EDGES = list(product(Y, Z))
INCIDENT = [sum(1 << j for j, e in enumerate(EDGES) if v in e) for v in V]


def peel(edges, q):
    outgoing = [0] * 6
    remaining = edges
    while remaining:
        for u, star in enumerate(INCIDENT):
            to_drop = remaining & star
            if 0 < to_drop.bit_count() < q:
                assert not outgoing[u]
                outgoing[u] = to_drop
                remaining ^= to_drop
                break
        else:
            return False
    assert all(mask.bit_count() < q for mask in outgoing)
    assert sum(outgoing) == edges
    return True


def subgraphs(mask):
    edges = mask
    while edges:
        yield edges
        edges = (edges - 1) & mask


def check_graphs():
    no_core = {}
    for graph in range(512):
        # Uniform laws on all nonempty edge subsets.
        max_min_degree = max((min((s & i).bit_count() for i in INCIDENT if s & i)
                              for s in subgraphs(graph)), default=0)
        for q in range(1, 5):
            no_core[graph, q] = ok = peel(graph, q)
            assert ok == (max_min_degree < q)

    counts = [0] * 4
    for rank in product(range(3), repeat=6):
        bad = sum(1 << j for j, (y, z) in enumerate(EDGES) if rank[y] <= rank[z])
        at_levels = []
        for j in range(3):
            yy = [y for y in Y if rank[y] == j]
            zz = [z for z in Z if rank[z] >= j]
            at_levels.append(sum(1 << k for k, (y, z) in enumerate(EDGES)
                                 if y in yy and z in zz))
        assert sum(at_levels) == bad
        # Extremal behaviors on inputs outside each query's specification.
        for free in (False, True):
            def query(j, x):
                if x in Y and rank[x] == j:
                    return True
                if x in Z and rank[x] >= j:
                    return False
                return free

            for x in V:
                result = any(rank[x] >= j and query(j, x) for j in range(3))
                assert result == (x in Y)
        for graph in range(512):
            for q in range(1, 5):
                if no_core[graph & bad, q]:
                    counts[q-1] += 1
                    assert all(no_core[graph & pairs, q] for pairs in at_levels)
    assert counts[-1] == 512 * 3**6
    print("Usable graph and rank pairs by q", counts)


def check_carries():
    n = 0
    for weights in product((0, 1, 2, 4), repeat=7):
        carry = []
        seen = 0
        for u in (1, 2, 4):
            column = sorted(carry + [1] * weights.count(u), reverse=True)
            seen += len(column)
            carry = column[1::2]
        assert seen + len(carry) <= 2 * len(weights)
        for j in range(1, len(weights) + 1):
            assert (len(carry) >= j) == (sum(weights) >= 8*j)
        n += 1
    print("Dyadic sums checked", n)


if __name__ == "__main__":
    check_graphs()
    check_carries()
