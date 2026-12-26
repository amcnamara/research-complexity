"""Finite controls for one ordered message per vertex, including opposite orders."""
from itertools import permutations, product


def successes(rank):
    return sum(rank[u][v] <= rank[u][c] and rank[v][u] <= rank[v][d]
               for u, v, c, d in permutations(range(len(rank)), 4))


def orders():
    # A strict order at each vertex. Arbitrary tie breaking suffices.
    local = []
    for v in range(4):
        local.append([dict(zip(p, range(3))) for p in permutations(set(range(4))-{v})])
    small = [successes(rank) for rank in product(*local)]
    assert (min(small), max(small)) == (2, 12)
    print("order systems, minimum and maximum good orders", len(small), min(small), max(small))


def neighbors(edges, v):
    return {x for e in edges if v in e for x in e if x != v}


def score(v, hood, reverse):
    if len(hood) != 1:
        return (7 if hood else 0)
    u, = hood
    return (v-u if reverse else u-v) % 6


def messages(edges, reverse):
    return tuple(score(v, neighbors(edges, v), reverse) for v in range(6))


def leq(a, b):
    return all(x <= y for x, y in zip(a, b))


def switches():
    good = total = 0
    for u, v, c, d, a, b in permutations(range(6)):
        low = [(u, v), (c, a), (d, b)]
        high = [(u, c), (v, d), (c, a), (d, b)]
        ok = score(u, {v}, False) <= score(u, {c}, False)
        ok &= score(v, {u}, False) <= score(v, {d}, False)
        assert ok == leq(messages(low, False), messages(high, False))
        if ok:
            assert all(neighbors(low, i) <= neighbors(high, i) for i in (c, d, a, b))
            good += 1
        total += 1
    assert 0 < good < total
    print("ordered switches, good switches", total, good)


def doubles():
    # On six vertices use all perfect matchings against all pairs of triples.
    def profiles(shape):
        tables = set()
        for labels in permutations(range(6)):
            edges = [(labels[i], labels[j]) for i, j in shape]
            tables.add(messages(edges, False) + messages(edges, True))
        return tables
    lower = profiles([(0, 1), (2, 3), (4, 5)])
    upper = profiles([(0, 1), (1, 2), (3, 4), (4, 5)])
    assert (len(lower), len(upper)) == (15, 90)
    assert not any(leq(x, y) for x in lower for y in upper)
    print("two-score comparisons", len(lower)*len(upper))


if __name__ == "__main__":
    orders()
    switches()
    doubles()
