"""Independent subdivision and multigraph minor tests on small labelled graphs."""

from collections import Counter
from functools import cache
from itertools import combinations

from networks import rank


def deficit(edges):
    # Edges always go from a row to a column. Parallel edges are listed separately.
    parity = {}
    neighbors = {}
    for i, j in edges:
        parity[i] = parity.get(i, 0) ^ (1 << j)
        neighbors.setdefault(i, set()).add(j)
    reachable = {0}
    for cols in neighbors.values():
        reachable |= {used | (1 << j) for used in reachable for j in cols}
    return max(m.bit_count() for m in reachable) - rank(parity.values())


def sides(n):
    # Swapping types transposes the problem.
    for bits in range(1 << (n - 1)):
        yield [(bits >> i) & 1 for i in range(n)]


def deletions(n, edges, evaluate):
    return max([0] + [evaluate(n, edges[:i] + edges[i+1:]) for i in range(len(edges))])


@cache
def sub(n, edges):
    best = deletions(n, edges, sub)
    for side in sides(n):
        pairs = []
        for k, (i, j) in enumerate(edges):
            if side[i] != side[j]:
                pairs.append((i, j) if side[i] == 0 else (j, i))
            elif side[i] == 0:
                pairs.extend([(i, n+k), (j, n+k)])
            else:
                pairs.extend([(n+k, i), (n+k, j)])
        best = max(best, deficit(pairs))
    return best


@cache
def minor(n, edges):
    best = deletions(n, edges, minor)
    for side in sides(n):
        if all(side[i] != side[j] for i, j in edges):
            best = max(best, deficit((i, j) if side[i] == 0 else (j, i) for i, j in edges))
    for i, j in set(edges):
        # Contract j into i, dropping loops and preserving multiplicities.
        labels = [i if u == j else u - int(u > j) for u in range(n)]
        changed = tuple(sorted(tuple(sorted([labels[u], labels[v]]))
                               for u, v in edges if labels[u] != labels[v]))
        best = max(best, minor(n-1, changed))
    return best


def check(n, edges):
    b = sub(n, edges)
    r = minor(n, edges)
    assert b == r, (n, edges, b, r)
    for i in range(n):
        smaller = tuple(e for e in edges if i not in e)
        assert 0 <= b - sub(n, smaller) <= 1
    return b


def main():
    for n in range(1, 6):
        whole = list(combinations(range(n), 2))
        freq = Counter()
        for mask in range(1 << len(whole)):
            edges = tuple(e for j, e in enumerate(whole) if mask >> j & 1)
            freq[check(n, edges)] += 1
        print("vertices, common value histogram", n, dict(freq))
    for n, edges in [
        (6, tuple((i, j) for i in range(3) for j in range(3, 6))),
        (7, ((0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (4, 5), (4, 6), (5, 6))),
        (8, tuple((i, j) for i, j in combinations(range(8), 2) if (i ^ j).bit_count() == 1)),
    ]:
        print("vertices, edges, common value", n, len(edges), check(n, edges))


if __name__ == "__main__":
    main()
