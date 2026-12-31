"""Exact certificates for the fixed visibility examples in crossing.md."""
from itertools import product


def add(*xs):
    return tuple(map(sum, zip(*xs, strict=True)))


def scale(k, x):
    return tuple(k * a for a in x)


def parity(x):
    return tuple(a % 2 for a in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def strict(price, vertex, terms):
    assert vertex in terms
    assert all(dot(price, vertex) > dot(price, x) for x in terms if x != vertex)


def padding():
    d = 6
    terms = set(product(range(3), repeat=d))
    corners = set(product((0, 2), repeat=d))
    assert {parity(x) for x in terms} == set(product(range(2), repeat=d))
    assert {parity(x) for x in corners} == {(0,) * d}
    for x in terms - corners:
        i = x.index(1)
        endpoints = [x[:i] + (k,) + x[i+1:] for k in (0, 2)]
        assert set(endpoints) <= terms and add(*endpoints) == scale(2, x)
    print(f"padding: {len(terms)} terms, {len(corners)} corners, {2**d} vs 1 residues")


def crossing():
    zero, e, f, v = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
    u, z = add(e, v), add(e, v, v)
    labels = {zero, e, f, add(e, f, v)}
    points = {add(t, h) for t in labels for h in (zero, scale(2, v))}
    face = {zero, scale(2, v), e, z}
    w = (0, -1, 0)
    assert {x for x in points if dot(w, x) == 0} == face
    assert all(dot(w, x) < 0 for x in points - face)
    assert {v, u}.isdisjoint(labels)
    assert add(zero, scale(2, v)) == scale(2, v)
    assert add(e, z) == scale(2, u)

    # Local failure: a common V choice used twice, including inside B.
    left = {zero, v}
    right = {add(a, b) for a in labels for b in left}
    local_terms = {add(a, b) for a in left for b in right}
    assert points <= local_terms
    assert local_terms - points == {add(t, v) for t in labels} - points
    for t in labels:
        assert add(t, add(t, v, v)) == scale(2, add(t, v))
    for price, x, y in [((-1, -10, -1), zero, zero), ((1, -10, 1), v, u)]:
        strict(price, x, left)
        strict(price, y, right)
        strict(price, add(x, y), local_terms)

    # Downstream failure: other branch omits precisely the two diagonals.
    shared = {add(x, y) for x in (zero, u) for y in (zero, v)}
    other = {scale(3, x) for x in points - {zero, z}}
    expanded = [add(*choices) for choices in product(shared, repeat=3)]
    root = set(expanded) | other
    assert {scale(3, x) for x in points} <= root
    assert all(dot(w, x) == 0 for x in expanded)
    assert all(dot(w, x) <= 0 for x in other)
    assert len(expanded) == 64 and len(set(expanded)) == 16
    assert expanded.count(zero) == expanded.count(scale(3, z)) == 1
    for x in expanded:
        i, b, j = x
        assert b == 0 and 0 <= i <= 3 and 0 <= j <= 6
        if x != zero and x != scale(3, z):
            assert 0 < j < 6  # strict mixture at that i of rows 0 and 6
    for a, c, vertex, winner in [(-1, -1, zero, zero), (1, 1, z, z),
                                 (-2, 1, v, scale(2, v)), (2, -1, u, e)]:
        price = (a, -10, c)
        strict(price, vertex, shared)
        strict(price, scale(3, vertex), set(expanded))
        strict(price, scale(3, winner), root)
    print("two-bit face: 4 strict shared corners, 64 triples, 16 slopes, "
          "2 surviving slopes, 2 illegal cross residues")


def directions():
    # The final comparator sees different nonzero residue differences.
    d = 9
    seen = set()
    for bits in product((0, 1), repeat=d-1):
        first, second = (1,) + (0,) * (d-1), (0,) + bits
        w = (sum(bits),) + tuple(2*b - 1 for b in bits)
        assert dot(first, w) == dot(second, w)
        assert all((v > 0) == bool(b) for v, b in zip(w[1:], bits, strict=True))
        seen.add(parity(add(first, second)))
    assert len(seen) == 2**(d-1)
    print(f"directions: {len(seen)} distinct changes at one comparator")


def matching():
    # Two independent swaps on disjoint 2-by-2 blocks in K_{4,4}.
    def block(start, flip):
        return tuple(int(i in (start, start+1) and j == (i ^ flip))
                     for i, j in product(range(4), repeat=2))

    a, b, c, d = (add(block(0, i), block(2, j))
                  for i, j in product(range(2), repeat=2))
    assert len({a, b, c, d}) == 4 and add(a, d) == add(b, c)
    for x in (a, b, c, d):
        assert all(sum(x[4*i:4*i+4]) == sum(x[i::4]) == 1 for i in range(4))
        strict(x, x, {a, b, c, d})
    print("matching: 4 distinct corner labels, equal diagonal sums")


if __name__ == "__main__":
    assert __debug__, "run with assertions enabled"
    padding()
    crossing()
    directions()
    matching()
