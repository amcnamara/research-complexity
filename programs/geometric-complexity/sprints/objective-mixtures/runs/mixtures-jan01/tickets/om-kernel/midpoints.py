"""Exact finite checks for the complementary-midpoint correction argument."""

from itertools import combinations, product
from math import comb, gcd


def signs(n):
    return product((-1, 1), repeat=n)


def rank(rows):
    """Integer elimination with primitive rows."""
    basis = {}
    for v in rows:
        v = list(v)
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                factor = gcd(*v)
                basis[i] = [x//factor for x in v]
                break
            w = basis[i]
            v = [w[i]*x-v[i]*y for x, y in zip(v, w)]
    return len(basis)


def projected(widths):
    """Third-order forecast slots of the dictionary, restricted to one active set."""
    blocks = []
    offset = 0
    for d in widths:
        blocks.append(range(offset, offset+d))
        offset += d
    triples = [t for block in blocks for t in combinations(block, 3)]
    checks = 0
    rows = []
    for z in signs(offset):
        row = []
        for triple in triples:
            char = {pair: z[pair[0]] * z[pair[1]] for pair in combinations(triple, 2)}
            totals = {pair: 0 for pair in char}
            for x, y in signs(2):
                lit = dict(zip(triple, (1, x, y)))
                hits = sum(lit[i] == z[i] for i in triple)
                # The true counts are one per literal, so m=3. For both orientations
                # of the pair of masks, the entire base is the sum of triple terms.
                paid = comb(hits, 3) + comb(3-hits, 3)
                assert paid == int(hits in (0, 3))
                assert 4*paid == 1+sum(lit[i]*lit[j]*w for (i, j), w in char.items())
                for i, j in char:
                    totals[i, j] += paid * lit[i] * lit[j]
                if (x, y) == (1, 1):
                    row.append(paid)
                checks += 1
            assert totals == char
        rows.append(row)
    a = rank(rows)
    differences = [[x-y for x, y in zip(row, rows[0])] for row in rows]
    h = rank(differences)
    assert a == h == sum(min(comb(d, 2), comb(d, 3)) for d in widths)
    print("projected support", widths, checks, len(triples), h)


def dot(v, w):
    return sum(x*y for x, y in zip(v, w))


def orthogonal(t):
    """Unnormalized signed square arrays and exact second moment over row signs."""
    H = [[1]]
    while len(H) < t:
        H = [v+v for v in H] + [v+[-x for x in v] for v in H]
    assert all(dot(u, v) == t*int(i == j)
               for i, u in enumerate(H) for j, v in enumerate(H))
    tests = 0
    for flip in signs(t):
        A = [[x*y for x, y in zip(row, flip)] for row in H]
        for v in signs(t):
            y = [dot(v, w) for w in zip(*A)]
            assert [dot(y, w) for w in A] == [t*x for x in v]
            assert dot(y, y) == t*dot(v, v)
            tests += 1
    for v in product((-1, 0, 1), repeat=t):
        assert sum(dot(v, s)**2 for s in signs(t)) == 2**t * dot(v, v)
    print("orthogonal rows", t, tests, 3**t)


def sparse_terms():
    """Check the defect split including zero payments and large pure terms."""
    checks = 0
    for a, b, c in product((0, 1, 10**30), repeat=3):
        for y in product((0, 1, 2), repeat=3):
            for f in product((0, 1), repeat=3):
                # Positions are kept, infrequent and large-support respectively.
                actual = dot(y, f)
                represented = (y[0]-a)*f[0]
                omitted = y[2]*f[2] + int(b == 0)*y[1]*f[1]
                sparse = a*f[0]+int(b > 0)*y[1]*f[1]
                assert actual == represented+omitted+sparse
                assert 0 <= omitted <= actual
                assert not sparse or a > 0 or b > 0
                checks += 1
    print("defect split", checks)


if __name__ == "__main__":
    sparse_terms()
    for size in (1, 2, 4, 8):
        orthogonal(size)
    for dims in [(3,), (4,), (5,), (6,), (7,), (8,), (3, 5), (5, 5)]:
        projected(dims)
