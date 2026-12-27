"""Six-bit example of the query obstruction. No asymptotic assumptions."""
from itertools import combinations, product


def example():
    words = list(range(64))
    X = [w for w in words if w & 1 and 2 <= w.bit_count() <= 3]
    Y = [w for w in words if not w & 1 and 2 <= w.bit_count() <= 3]
    left = [w for w in X if w.bit_count() == 2]
    right = [w for w in Y if w.bit_count() == 3]
    assert len(left) == 5 and len(right) == 10
    # Column j is the indicator of a two-element subset of the five rows.
    pairs = dict(zip(right, combinations(left, 2)))
    masks = {x | (y << 6) for y in right for x in pairs[y]}

    def g(x, y):
        u = x | (y << 6)
        return int(u.bit_count() >= 6 or any((u & m) == m for m in masks))

    def circuit(x, y, z, cut=None):
        p = g(x, y)
        val = 1-p if cut is None else cut
        low = (x & 1) & ((y & 1) | (z & p))
        high = (x & 1) & ((y & 1) | z | p)
        return low | (high & val)

    for x, y, z in product(words, words, (0, 1)):
        assert circuit(x, y, z) == ((x & 1) & ((y & 1) | z))

    A = {y: {w for w in X+Y if circuit(w, y, 1, 0)} for y in Y}
    B = {x: {w for w in X+Y if not circuit(x, w, 0, 1)} for x in X}
    assert all(s <= set(X) for s in A.values())
    assert all(s <= set(Y) for s in B.values())
    checks = 0
    for a, b in product(combinations(Y, 2), combinations(X, 2)):
        # On the common reply path all A are zero and all B are one.
        remaining = set(X+Y) - A[a[0]] - A[a[1]] - B[b[0]] - B[b[1]]
        assert remaining.intersection(left) and remaining.intersection(right)
        checks += 1

    for side, tests in ((set(X), A), (set(Y), B)):
        assert any(set.union(*t) == side for t in combinations(tests.values(), 3))
    print("global words", len(words)**2 * 2, "two plus two queries", checks,
          "three queries of either kind suffice")


if __name__ == "__main__":
    example()
