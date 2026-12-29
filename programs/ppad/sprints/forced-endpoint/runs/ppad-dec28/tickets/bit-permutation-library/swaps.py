"""Finite checks of the exchange and counting steps of scattered.md."""
from itertools import combinations, permutations, product
from math import exp, factorial, perm


def support(k, bits):
    return {(i, j) for i, j in product(range(k), repeat=2) if bits >> (i*k+j) & 1}


def adjacency(k, a):
    return {v: {(i, j) for i, j in a if v[0] != i and v[1] != j
                and (v[0], j) in a and (i, v[1]) in a} for v in a}


def greedy(a, adj, keep, cutoff):
    u = a.copy()
    record = set()
    while len(u) > cutoff:
        v = min(u, key=lambda v: (-len(u & adj[v]), v))
        u.remove(v)
        if v in keep:
            record.add(v)
            u -= adj[v]
    return u, record


def graphs(k):
    # Conjugate the column names so the marked permutation is the identity.
    diag = {(i, i) for i in range(k)}
    words = list(combinations(range(k), k//2))
    orders = list(permutations(range(k)))
    count = coloured = unused = replay = 0
    for bits in range(1 << (k*k)):
        a = support(k, bits)
        passing = [p for p in orders if all((i, p[i]) in a for i in range(k))]
        # Complement mask and a direct check of the avoidance bound.
        assert len(passing)/factorial(k) <= exp(-(k*k-len(a))/(2*k))
        if not diag <= a:
            continue
        adj = adjacency(k, a)
        # Ordered complete rectangles with repetitions.
        sizes = [sum((i, j) in a and (h, j) in a for j in range(k))
                 for i, h in product(range(k), repeat=2)]
        rect = sum(s*s for s in sizes)
        assert rect*k**4 >= len(a)**4
        assert sum(map(len, adj.values())) >= rect-2*k**3
        exchange = sum(len(adj[v] & diag) for v in diag)
        assert exchange == sum(i != j and (i, j) in a and (j, i) in a
                               for i, j in product(range(k), repeat=2))
        for bound in (0, 1, 2):
            keep = {v for v in diag if len(adj[v] & diag) <= bound}
            assert (len(diag)-len(keep))*(bound+1) <= exchange
            u, rec = greedy(a, adj, keep, k*k//2)
            assert greedy(a, adj, rec, k*k//2) == (u, rec)
            assert len(keep-u) <= len(rec)*(bound+1)
            replay += 1
        for x in words:
            if not all({p[i] for i in x} == set(x) for p in passing):
                continue
            sign = [1 if i in x else -1 for i in range(k)]
            t = sum(sign[i]*sign[j] for i, j in a if i != j and (j, i) in a)
            assert t == exchange
            unused += sum(sign[i] != sign[j] for i, j in a)
            coloured += 1
        count += 1
    print("k, marked graphs, replays, sound cases, unused crossing incidences:",
          k, count, replay, coloured, unused)


def ordered_pairs(k):
    # All pairs of masks on three positions, all relative wirings.
    items = [support(k, u) for u in range(1 << (k*k))]
    orders = tuple(permutations(range(k)))
    pairs = tuple((i, j) for i, j in product(range(k), repeat=2) if i != j)
    directed = [[sum(1 << h for h, (i, j) in enumerate(pairs) if (i, p[j]) in a)
                 for p in orders] for a in items]
    reverse = [[sum(1 << h for h, (i, j) in enumerate(pairs) if (j, p[i]) in a)
                for p in orders] for a in items]
    count = 0
    for u, v in product(range(len(items)), repeat=2):
        hits = sum((x & y).bit_count() for x, y in zip(directed[u], reverse[v]))
        assert hits*perm(k, 2) <= len(items[u])*len(items[v])*factorial(k)
        count += 1
    print("k, mask pairs, directed graph draws:", k, count, count*len(orders))


def factorial_check(k):
    # Also exercise the m! denominator at m=2,3.
    cells = list(product(range(k), repeat=2))
    masks = [set(cells[r::d]) for d in (1, 2, 5, 7) for r in range(d)]
    edge_sets = {}
    for m in (2, 3):
        seen = {tuple(sorted(zip(w[::2], w[1::2]))) for w in permutations(range(k), 2*m)}
        assert len(seen)*factorial(m) == perm(k, 2*m)
        edge_sets[m] = list(seen)
    orders = tuple(permutations(range(k)))
    # For a fixed ordered matching each tuple of 2m distinct column
    # indices occurs equally often. Count by choosing those columns.
    count = 0
    for b, d in product(masks, repeat=2):
        for m, matchings in edge_sets.items():
            hits = 0
            for pairs in matchings:
                allowed = [[j for j in range(k) if (row, j) in mask]
                           for i, h in pairs for row, mask in ((i, b), (h, d))]
                hits += sum(len(set(t)) == 2*m for t in product(*allowed))
            assert hits*factorial(m) <= (len(b)*len(d))**m
            assert factorial(k-2*m)*perm(k, 2*m) == len(orders)
            count += 1
    print("k, ordered disjoint matching moment checks:", k, count)


if __name__ == "__main__":
    graphs(4)
    ordered_pairs(3)
    factorial_check(6)
