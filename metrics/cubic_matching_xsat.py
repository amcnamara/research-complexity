"""Finite checks for projected Tutte inequalities. Run with CPython 3.10+."""

from functools import lru_cache
from itertools import combinations


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def submasks(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & mask


def adjacency(n, edges):
    adj = [0] * n
    for a, b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    return adj


def components(adj, mask):
    while mask:
        part = 0
        todo = mask & -mask
        while todo:
            v = next(bits(todo))
            part |= 1 << v
            todo ^= 1 << v
            todo |= adj[v] & mask & ~part
        yield part
        mask ^= part


def deficiency(adj):
    # Direct optimization by leaving a vertex exposed or matching it.
    @lru_cache(None)
    def solve(mask):
        if not mask:
            return 0
        v = next(bits(mask))
        rest = mask ^ (1 << v)
        best = 1 + solve(rest)
        for w in bits(rest & adj[v]):
            best = min(best, solve(rest ^ (1 << w)))
        return best

    return solve


def all_graphs(n):
    edges = list(combinations(range(n), 2))
    for subset in range(1 << len(edges)):
        yield adjacency(n, (edges[j] for j in bits(subset)))


def test_graph(adj, choices):
    full = (1 << len(adj)) - 1
    optimum = deficiency(adj)
    data = [(s, list(components(adj, full ^ s))) for s in submasks(full)]
    for chosen in choices:
        removed = sum(chosen)
        assert removed.bit_count() == 3 * len(chosen)
        expected = optimum(full ^ removed)
        best_parity = best_linear = -len(adj)
        for s, parts in data:
            spare = (s & ~removed).bit_count()
            parity = sum((part & ~removed).bit_count() % 2 for part in parts) - spare
            linear = sum(1 - sum((part & t).bit_count() % 2 for t in chosen)
                         for part in parts if part.bit_count() % 2) - spare
            assert linear <= parity <= expected
            best_parity = max(best_parity, parity)
            best_linear = max(best_linear, linear)
        assert best_linear == best_parity == expected


def check_projection():
    cases = 0
    for n in range(1, 7):
        triples = [sum(1 << i for i in group) for group in combinations(range(n), 3)]
        choices = [()] + [(t,) for t in triples]
        choices += [(a, b) for a, b in combinations(triples, 2) if not a & b]
        # All labeled graphs to order five, all paths' edge subsets at six.
        graphs = all_graphs(n) if n < 6 else (
            adjacency(n, [(j, j+1) for j in bits(m)]) for m in range(32)
        )
        for adj in graphs:
            test_graph(adj, choices)
            cases += len(choices)
    print("Graph and disjoint selection pairs checked:", cases)


def chain(k):
    edges = []
    for j in range(3*k):
        base = 3*j
        edges.extend(combinations(range(base, base+3), 2))
        if j:
            edges.append((base-2, base))

    # Each triangle has left, right, and terminal vertices, in that order.
    triples = [sum(1 << (9*i+3*j+2) for j in range(3)) for i in range(k)]
    return edges, triples


def perfect_test(adj, triples):
    assert all(2 <= neighbors.bit_count() + sum(t >> v & 1 for t in triples) <= 3
               for v, neighbors in enumerate(adj))

    @lru_cache(None)
    def perfect(mask):
        if not mask:
            return True
        v = next(bits(mask))
        rest = mask ^ (1 << v)
        return any(perfect(rest ^ (1 << w)) for w in bits(rest & adj[v]))

    return perfect


def check_chain(k):
    edges, triples = chain(k)
    perfect = perfect_test(adjacency(9*k, edges), triples)
    rejected = []
    for x in range(1 << k):
        remaining = ((1 << (9*k))-1) ^ sum(triples[i] for i in bits(x))
        ok = perfect(remaining)
        assert ok == ((k-x.bit_count()) % 2 == 0)
        if not ok:
            rejected.append(x)
    assert len(rejected) == 1 << (k-1)
    for x, y in combinations(rejected, 2):
        bit = (x ^ y) & -(x ^ y)
        a, b = x ^ bit, y ^ bit
        assert a not in rejected and b not in rejected
        assert (a & b, a | b) == (x & y, x | y)
    print("Chain k, feasible, rejected:", k, (1 << k)-len(rejected), len(rejected))


def check_two_chains(k):
    edges, triples = chain(k)
    offset = 9*k
    u = 2*offset
    edges = edges + [(a+offset, b+offset) for a, b in edges]
    edges += [(u, 0), (u, offset), (u+1, u+2)]
    triples = triples + [t << offset for t in triples] + [7 << u]
    adj = adjacency(u+3, edges)
    perfect = perfect_test(adj, triples)
    full = (1 << (u+3))-1
    mask = (1 << k)-1
    basis = {}
    origin = None
    diagonal_rejections = 0
    for x in range(1 << (2*k+1)):
        removed = sum(triples[i] for i in bits(x))
        remaining = full ^ removed
        ok = perfect(remaining)
        a, b, z = x & mask, (x >> k) & mask, x >> (2*k)
        total = ((k-a.bit_count()) % 2) + ((k-b.bit_count()) % 2) + z
        assert ok == (total == 1)
        for s in (0, 1 << u):
            score = sum((part & remaining).bit_count() % 2
                        for part in components(adj, full ^ s)) - (s & remaining).bit_count()
            assert score == (total-1 if s else 1 - total % 2)
        if ok:
            if origin is None:
                origin = x
            row = x ^ origin
            while row:
                lead = row.bit_length()-1
                if lead not in basis:
                    basis[lead] = row
                    break
                row ^= basis[lead]
        elif z and a == b:
            diagonal_rejections += 1
    assert len(basis) == 2*k and diagonal_rejections == 1 << (k-1)
    print("Double k, affine dimension, rejected diagonal:", k, len(basis), diagonal_rejections)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check_projection()
    for count in range(1, 10):
        check_chain(count)
    for count in range(1, 6):
        check_two_chains(count)
