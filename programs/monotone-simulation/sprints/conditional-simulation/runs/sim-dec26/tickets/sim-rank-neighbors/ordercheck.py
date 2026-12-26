"""Check the attainable order independently of the scheduled examples."""
from itertools import combinations, product


def nested(w):
    """Enumerate all contained pairs of subsets of a w-element universe."""
    for big in range(1 << w):
        small = big
        while True:
            yield small, big
            if not small:
                break
            small = (small-1) & big


def rows(w):
    # Each row pair realizes a tuple (external sizes, intersection, union).
    def row(a, b):
        return tuple(x.bit_count() for x in (a, b, a & b, a | b))
    return {(row(a, b), row(c, d)) for (a, c), (b, d) in product(nested(w), repeat=2)}


def below(a, b):
    return all(i <= j for i, j in zip(a, b, strict=True))


def exhaustive(w):
    # Enumerate all graphs on the other labels and all nested graph pairs.
    # The two observed rows and the central bit are independent of this graph.
    E = list(combinations(range(w), 2))
    high = []
    for graph in range(1 << len(E)):
        degree = [0] * w
        for l, (a, b) in enumerate(E):
            if graph >> l & 1:
                degree[a] += 1
                degree[b] += 1
        high.append([sum(1 << j for j in range(w) if degree[j] >= r)
                     for r in range(w+1)])
    flags = [set() for _ in range(w+1)]
    for a, b in nested(len(E)):
        for r in range(w+1):
            flags[r].add((high[a][r], high[b][r]))
    base = rows(w)
    vertices = {lo for lo, _ in base}
    assert base == {(a, b) for a, b in product(vertices, repeat=2) if below(a, b)}
    prefixes = [(1 << i)-1 for i in range(w+1)]
    print("w", w, "row pairs", len(base), "internal graph pairs", 3**len(E))
    for r in range(w+1):
        # Simultaneous permutations act transitively on nested intersections
        # of fixed sizes. Enumerate using two initial segments of those sizes.
        allowed = {(k, l): {((p & prefixes[k]).bit_count(), (q & prefixes[l]).bit_count())
                             for p, q in flags[r]}
                   for l in range(w+1) for k in range(l+1)}
        realized = {(a+(x, i), b+(y, j)) for a, b in base
                    for i, j in allowed[a[2], b[2]] for x, y in nested(1)}
        attained = {lo for lo, _ in realized}
        expected = {(a, b) for a, b in product(attained, repeat=2) if below(a, b)}
        assert realized == expected, (w, r)
        print("  r", r, "tuples", len(attained), "comparisons", len(realized))


def chain(w, r):
    m, k = w-2, r-1
    p, z = m, m+1
    degree = [0] * w
    edges = set()
    seen = set()

    def join(i, j):
        pair = tuple(sorted((i, j)))
        assert i != j and pair not in edges
        edges.add(pair)
        degree[i] += 1
        degree[j] += 1

    def record():
        seen.add(sum(x >= r for x in degree))

    for i in range(m):
        for l in range(1, k//2+1):
            join(i, (i+l) % m)
    if k % 2:
        for i in range(m//2):
            join(i, i+m//2)
    # For odd m the pairs above form a maximum matching of the
    # distance-floor(m/2) cycle.
    assert all(x in (k-1, k) for x in degree[:m])
    assert sum(x == k-1 for x in degree[:m]) <= 1
    record()
    first = [i for i in range(m) if degree[i] == k][:k]
    assert len(first) == k
    for i in first:
        join(p, i)
        record()
    join(p, z)
    record()
    for i in first:
        join(z, i)
    record()
    for i in range(m):
        if degree[i] < r:
            join(i, p)
            if degree[i] < r:
                join(i, z)
            record()
    assert seen == set(range(w+1))


if __name__ == "__main__":
    for w in [4, 5]:
        exhaustive(w)
    total = 0
    for w in range(4, 65):
        for r in range(2, w-1):
            chain(w, r)
            total += 1
    print("interior chains", total)
