"""Exhaust the marker and positive recursion on small graphs."""
from itertools import combinations, combinations_with_replacement
from math import comb
from functools import cache


def check(n, k, t):
    u = k-t-1
    parts = [a for a in combinations_with_replacement(range(1, n), t)
             if sum(a) == n-u]
    full = (1 << n)-1
    indices = range(n)
    edges = list(combinations(indices, 2))
    checked = marked = yes_count = 0
    for mask in range(1 << len(edges)):
        adj = [0]*n
        for i, (x, y) in enumerate(edges):
            if (mask >> i) & 1:
                adj[x] |= 1 << y
                adj[y] |= 1 << x
        degree = [v.bit_count() for v in adj]
        universal = {i for i in indices if degree[i] == n-1}

        def clique(s):
            return all(adj[x] & (1 << y) for x, y in combinations(s, 2))

        @cache
        def accepts(s, candidates):
            if s == t:
                return candidates.bit_count() >= k-s
            return sum(accepts(s+1, candidates & adj[x])
                       for x in indices if candidates & (1 << x)) >= k-s

        yes = any(clique(s) for s in combinations(indices, k))
        c = accepts(0, full)
        yes_count += yes
        hits = set()
        for s in combinations(indices, t):
            if len(universal.difference(s)) < u or not clique(s):
                continue
            need = sorted(n-degree[x] for x in s)
            hits.update(a for a in parts if all(x <= y for x, y in zip(need, a)))
        assert not yes or c
        if not yes and hits:
            assert not c and len(hits) == 1
            marked += 1
        checked += 1
    return checked, yes_count, marked


def recovery():
    # Exact first moment endpoints with a .47V threshold.
    cases = 0
    for V in range(4000, 6000):
        Q, k = comb(V, 2), (V+1)//2
        for b in (8, V//400, V//200):
            f = k-(b+1)//2
            a = b+f
            J = Q-comb(a, 2)
            top = (2*Q)//3-comb(f, 2)-b*f
            assert 100*(f-2) > 47*V and 1000*top < 565*J
            assert 100*(a*top*J + (V-a)*top**2) < 45*V*J**2
            cases += 1
    return cases


if __name__ == "__main__":
    for params in ((6, 4, 2), (6, 5, 3)):
        print(params, "graphs, yes, marked no", check(*params))
    print("core endpoints", recovery())
