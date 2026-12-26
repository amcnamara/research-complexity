"""Finite controls for the shared interval construction. No circuit search."""
from itertools import combinations, product
from math import comb


def choose(n, k):
    if k < 0 or k > n:
        return 0
    val = 1
    for i in range(k):
        val = val * (n - i) // (i + 1)
    return val


def member(m, weight, rank, pos):
    """Membership by streaming the lexicographic combination."""
    for i in range(pos + 1):
        first = choose(m - 1 - i, weight - 1)
        take = rank < first
        if i == pos:
            return take
        if take:
            weight -= 1
        else:
            rank -= first


def extend(m, weight, rank, pos):
    """Address one level down. The new position must be absent."""
    needed, target = weight + 1, 0
    for i in range(m):
        if i == pos or member(m, weight, rank, i):
            needed -= 1
        else:
            target += choose(m - i - 1, needed - 1)
    assert needed == 0
    return target


def check():
    # Materialized tuples here belong only to the independent small oracle.
    states = arcs = cuts = 0
    for m in range(1, 13):
        for j in range(m + 1):
            assert choose(m, j) == comb(m, j)
            children = {s: idx for idx, s in enumerate(combinations(range(m), j + 1))}
            for rank, subset in enumerate(combinations(range(m), j)):
                states += 1
                for pos in range(m):
                    assert member(m, j, rank, pos) == (pos in subset)
                    if pos not in subset:
                        new = tuple(sorted((*subset, pos)))
                        assert extend(m, j, rank, pos) == children[new]
                        arcs += 1
    for b, t in product(range(1, 6), range(1, 6)):
        for s, y, j in product(range(t * (b - 1) + 1), range(t + 1),
                               range(t * (b - 1) + 1)):
            odd = (s >= j + 1) or (s >= j and s + y >= j + t)
            assert odd == (2 * s + (y == t) >= 2 * j + 1)
            cuts += 1
    print(f"{states} states, {arcs} child addresses, {cuts} AND cuts")


if __name__ == "__main__":
    check()
