"""Finite exact tests of delayed restriction, cell counts and tie costs."""
from itertools import combinations, permutations, product


def block_grid(s):
    total = 3*(s-1)//2
    rows = [(i, j, total-i-j) for i, j in product(range(s), repeat=2)
            if 0 <= total-i-j < s]
    assert 4*len(rows) in (3*s*s, 3*s*s+1)
    for x in rows:
        for y in rows:
            if x == y:
                continue
            diffs = [a-b for a, b in zip(x, y)]
            assert min(diffs) < 0 < max(diffs)
    return len(rows)


def projection(size):
    labels = list(product(range(3), range(size)))
    weights = {ij: x*x-3*x-8 for x, ij in enumerate(combinations(labels, 2))}
    for e in combinations(range(size), 3):
        actual = sum(weights[f] for order in permutations(e)
                     for f in combinations(enumerate(order), 2))
        expected = sum(weights[tuple(sorted(((a, i), (b, j))))]
                       for i, j in combinations(e, 2) for a, b in permutations(range(3), 2))
        assert actual == expected


def families(a):
    # Membership masks of arbitrary families of distinct active sets.
    masks = range(1 << a)
    for flag in range(1, 1 << len(masks)):
        family = [x for x in masks if flag & (1 << x)]
        maximal = [x for x in family if not any(x != y and x & y == x for y in family)]
        assert sum(2**x.bit_count() for x in family) <= sum(3**y.bit_count() for y in maximal)
    return (1 << len(masks))-1


def boxes(size):
    # Edge cube [0,1]^p on actual triple laws. A support fixes just
    # its incident edges at one. Include all zero-frequency ties.
    edges = list(combinations(range(size), 2))
    supports = set()
    for tri in combinations(range(size), 3):
        mask = sum(1 << edges.index(e) for e in combinations(tri, 2))
        supports = supports | {mask} | {x | mask for x in supports}
    d = len(edges)
    assert max(supports) == (1 << d)-1
    full = 2**d * 3**d
    assert full <= 4**(2*d)
    for s in supports:
        # At the selected face each vertex has p-|s| further tight bounds.
        child = 2**(d-s.bit_count()) * 3**(d-s.bit_count())
        assert 3**s.bit_count() * child <= full
    assert sum(2**s.bit_count() for s in supports) <= 3**d
    return len(supports)


if __name__ == "__main__":
    print("blocks", [block_grid(s) for s in range(1, 22)])
    for m in range(3, 10):
        projection(m)
    print("active families", families(4))
    print("edge boxes", [boxes(m) for m in range(3, 7)])
