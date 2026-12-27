"""Exact tests of the shared-star criterion on K4 and six vertices."""
from itertools import combinations, permutations
from random import Random


def cycles(n):
    for size in range(3, n+1):
        for first, *rest in combinations(range(n), size):
            for tail in permutations(rest):
                if tail[0] > tail[-1]:
                    continue
                seq = (first,) + tail
                yield tuple(tuple(sorted((seq[i-1], seq[i]))) for i in range(size))


def rooted(n, graph):
    # Store the current components and decide acceptance independently
    # of which of their many spanning trees will be used next.
    color = list(range(n))
    for u, v in graph:
        x, y = color[u], color[v]
        if x != y:
            color = [x if c == y else c for c in color]
    return all(color.count(c) % 2 == 0 for c in set(color))


def factor(n, order, graph):
    # Incremental odd-target pairing in the greedy forest. At each merge
    # maintain all connecting paths. Within each final tree take the
    # symmetric difference of paths from one root to each other vertex.
    paths = {(i, i): 0 for i in range(n)}
    for i, (u, v) in enumerate(order):
        if (u, v) not in graph or (u, v) in paths:
            continue
        left = [a for a in range(n) if (a, u) in paths]
        right = [b for b in range(n) if (b, v) in paths]
        for a in left:
            for b in right:
                paths[a, b] = paths[b, a] = paths[a, u] ^ (1 << i) ^ paths[b, v]
    result = 0
    for i in range(n):
        j = min(j for j in range(n) if (i, j) in paths)
        result ^= paths[i, j]
    return frozenset(e for i, e in enumerate(order) if result >> i & 1)


def signature(n, order, all_cycles):
    pos = {e: i for i, e in enumerate(order)}
    return tuple(c.index(max(c, key=pos.get)) % (2 if len(c) == n else n)
                 for c in all_cycles)


def test(n, orders):
    edges = list(combinations(range(n), 2))
    ys = [g for m in range(1 << len(edges))
          if rooted(n, g := {e for i, e in enumerate(edges) if m >> i & 1})]
    all_cycles = list(cycles(n))
    signatures = [signature(n, o, all_cycles) for o in orders]
    if n == 4:
        tables = [tuple(factor(n, o, g) for g in ys) for o in orders]
        for i, j in combinations(range(len(orders)), 2):
            assert (signatures[i] == signatures[j]) == (tables[i] == tables[j])
    else:
        # Check all inputs streaming so the tables stay small.
        pairs = list(combinations(range(len(orders)), 2))
        equal = set(pairs)
        for g in ys:
            f = [factor(n, o, g) for o in orders]
            equal = {(i, j) for i, j in equal if f[i] == f[j]}
        assert equal == {(i, j) for i, j in pairs if signatures[i] == signatures[j]}
    num = len(orders)
    print(f"K{n}: {len(ys)} yes graphs, {num*(num-1)//2} order pairs, "
          f"{len(set(signatures))} distinct signatures")


if __name__ == "__main__":
    test(4, list(permutations(combinations(range(4), 2))))
    rnd = Random(431)
    e = list(combinations(range(6), 2))
    orders = [e, e[::-1], [e[1], e[0], *e[2:]]]
    # Agreement on all proper cycles with the maximum on a Hamiltonian
    # cycle moved either inside one class or across the two classes.
    circuit = next(c for c in cycles(6) if len(c) == 6)
    for last in circuit[:3]:
        orders.append([x for x in circuit if x != last] + [last] +
                      [x for x in e if x not in circuit])
    orders += [rnd.sample(e, len(e)) for _ in range(3)]
    test(6, orders)
