"""Integer counts for walks conditioned on their two endpoints, not on a matching."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def test(n, edges, terminals, length, margin):
    nbr = [[] for _ in range(n)]
    for u, v in edges:
        nbr[u].append(v)
        nbr[v].append(u)
    den = 2*max(map(len, nbr))
    for x, adj in enumerate(nbr):
        adj.extend([x]*(den-len(adj)))
    by_time = [Counter() for _ in range(length+1)]
    endpoint = Counter()
    # Mask of the whole visit set and of the portion outside the two margins.
    visits = Counter()

    def enumerate_paths(current):
        if len(current) <= length:
            for x in nbr[current[-1]]:
                enumerate_paths(current+[x])
            return
        if current[-1] not in terminals:
            return
        endpoint[current[0], current[-1]] += 1
        for counts, x in zip(by_time, current):
            counts[x] += 1
        visits[sum(1 << i for i in set(current)),
               sum(1 << i for i in set(current[margin:-margin]))] += 1

    for x in terminals:
        enumerate_paths([x])
    total = sum(endpoint.values())

    def extend(a):
        return [sum(a[y] for y in adj) for adj in nbr]

    def powers(S):
        rows = [[int(i in S) for i in range(n)]]
        for _ in range(length):
            rows.append(extend(rows[-1]))
        return rows

    f = powers(terminals)
    assert total == sum(f[length][x] for x in terminals)
    assert F(total, den**length) >= F(len(terminals)**2, n)
    for j, row in enumerate(by_time):
        for x in range(n):
            assert row[x] == f[j][x]*f[length-j][x]
    for size in range(1, len(terminals)):
        for A in combinations(terminals, size):
            B = terminals.difference(A)
            g = powers(B)[length]
            assert sum(g[x] for x in A) == sum(endpoint[x, y] for x, y in product(A, B))

    meet = sum(k*l for (_, interior), k in visits.items()
               for (whole, _), l in visits.items() if interior & whole)
    upper = sum(row[x]*other[x] for row in by_time[margin:-margin]
                for other in by_time for x in range(n))
    assert 0 < meet <= upper
    print(f"n={n} steps={length} returned={total} "
          f"ordered pairs meeting={meet}, sum of marginal products={upper}")


if __name__ == "__main__":
    test(6, [(i, (i+1) % 6) for i in range(6)], {0, 2, 4}, 6, 2)
    test(7, [(0, 1), (0, 2), (0, 3), (2, 4), (3, 5), (3, 6), (4, 6)], {1, 2, 5, 6}, 6, 2)
    test(5, list(combinations(range(5), 2)), {0, 1, 3}, 4, 1)
