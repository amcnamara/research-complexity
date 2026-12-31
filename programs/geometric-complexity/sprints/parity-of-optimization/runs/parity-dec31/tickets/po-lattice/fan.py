"""Finite checks of the common-fan linear argument and its lower-order premises."""

from itertools import combinations, product
from functools import reduce
from operator import xor
from math import comb

from replay import rank, coordinates, point


def bits(v):
    return sum(1 << i for i, x in enumerate(v) if x)


def independent_sevens(n):
    words = [tuple(i for i, bit in enumerate(b) if bit)
             for b in product((0, 1), repeat=n)]
    columns = [bits((1,) + point(word, coordinates(n))) for word in words]
    small = [reduce(xor, t, 0) for d in range(4)
             for t in combinations(columns, d)]
    # The constant rules out odd-cardinality relations. A dependence with
    # two, four or six words splits into two sets of size at most three.
    assert len(set(small)) == len(small)
    if n >= 3:
        assert reduce(xor, columns[:8]) == 0
    print(f"n={n} distinct sums of up to three columns={len(small)}")


def stars():
    # Degree of the marked star is d+1. The case d=1 covers subdivision.
    for d in (1, 2, 3, 5):
        normals = [1 << i for i in range(d)] + [(1 << d)-1]
        balanced = [w for w in product((0, 1), repeat=len(normals))
                    if not reduce(xor, (v for a, v in zip(w, normals, strict=True) if a), 0)]
        assert balanced == [(0,)*(d+1), (1,)*(d+1)]


def submasks(s):
    a = s
    while True:
        yield a
        if not a:
            break
        a = (a-1) & s


def rows(n, k, pool):
    # Unit simplex with n vertices and every listed subface as a column.
    # At codimension k, the only nonzero rows have ONE (k+1)-tuple T
    # tied. The remaining vertices are strict. B precedes T in the order.
    top = (1 << n) - 1
    for t in submasks(top):
        if t.bit_count() != k + 1:
            continue
        for b in submasks(top ^ t):
            row = bits(a & t == t and not (a & b) for a in pool)
            yield b == 0, row


def test_family(n, pool, present):
    for k in (1, 2, 4):
        # Use ONLY generic unmarked rows at level k, but demand the same
        # coset at all later levels. A top tie has prescribed bit one.
        pairs = list(rows(n, k, pool))
        zeros = [row for good, row in pairs if not good]
        anchor = next(row for good, row in pairs if good)
        r = rank(zeros)
        for q in (1, 2, 4):
            if q < k:
                continue
            more = [v ^ (anchor if good else 0) for good, v in rows(n, q, pool)]
            assert rank(zeros + more) == r
        assert rank(zeros + [anchor]) == r + int(present)
        print(f"  order={k} unmarked={r} with marked={r+int(present)}")
        if len(pool) >= (1 << n) - 2:
            assert r == sum(comb(n, t) for t in range(k+1, n))
        elif k == 1:
            assert r == n - 2


if __name__ == "__main__":
    for n in (3, 4, 5, 6):
        independent_sevens(n)
    stars()
    # All subface profiles, then delete the full face. Finally a single
    # ordinary comparison chain on six affine-independent simplex vertices.
    n = 6
    print("all nonempty subfaces")
    test_family(n, list(range(1, 1 << n)), True)
    print("proper nonempty subfaces")
    test_family(n, list(range(1, (1 << n)-1)), False)
    print("prefix subfaces")
    test_family(n, [(1 << t)-1 for t in range(2, n+1)], True)
