"""Check the two-edge face on actual connected rows for several orders."""
from itertools import combinations, product
from random import Random
from orders import edge, scan


def test(order, n):
    suffix = set()
    adj = [set() for _ in range(n)]
    for e in reversed(order):
        i, j = e
        adj[i].add(j)
        adj[j].add(i)
        suffix.add(e)
        if max(len(adj[i]), len(adj[j])) == 2:
            B = i if len(adj[i]) == 2 else j
            A, C = sorted(adj[B])
            break
    terminals = {A, B, C}
    pool = set(range(n)) - terminals - adj[A] - adj[B] - adj[C]
    independent = []
    while pool:
        u = min(pool)
        independent.append(u)
        pool.remove(u)
        pool -= adj[u]
    s = (n-5)//8
    assert 2*len(independent) >= n-5
    chosen = independent[:4*s]
    assert all(not adj[u] & (terminals | set(chosen)) for u in chosen)
    groups = [chosen[j:j+4] for j in range(0, 4*s, 4)]
    lists = ((A, B), (B, C), (C, A), (A, B))
    # Enumerate all labels and all consecutive edge indicators.
    tight = []
    for string in product(*lists):
        for bits in product((0, 1), repeat=3):
            if all(2*f == (u == r) + (v == r)
                   for u, v, r, f in zip(string, string[1:], (B, C, A), bits)):
                tight.append(string)
    assert tight == [(A, C, C, B), (B, B, A, A)]
    for x in product((0, 1), repeat=s):
        prefix = {edge(B, v) for v in set(range(n))-terminals-set(chosen)}
        for g, bit in zip(groups, x):
            string = tight[bit]
            prefix.update(edge(v, r) for v, r in zip(g, string))
            prefix.update(edge(u, v) for u, v, a, b in
                          zip(g, g[1:], string, string[1:]) if a == b)
        for i, j in combinations(range(s), 2):
            a = groups[i][0]
            b = groups[j][0 if x[i] == x[j] else 3]
            prefix.add(edge(a, b))
            diff = edge(a, groups[j][3]) in prefix
            assert x[i]+x[j]-diff == 2*x[i]*x[j]
        assert not prefix & suffix
        late = {edge(A, B), edge(B, C)}
        _, _, pieces = scan(n, order, prefix)
        assert len(pieces) == 3 and all(len(t & terminals) == 1 for t in pieces)
        f, _, components = scan(n, order, prefix | late)
        assert late <= f and len(components) == 1
    return 2**s


if __name__ == "__main__":
    rng = Random(107)
    for n in (16, 32, 48, 64):
        edges = list(combinations(range(n), 2))
        orders = [edges, edges[::-1], sorted(edges, key=lambda e: (e[1], e[0]))]
        # Include a longest possible suffix matching before the collision.
        pairs = {(i, i+1) for i in range(0, n, 2)}
        orders.append([e for e in edges if e not in pairs] + sorted(pairs))
        orders += [rng.sample(edges, len(edges)) for _ in range(4)]
        print(n, "vertices, 8 orders, connected assignments:", sum(test(o, n) for o in orders))
