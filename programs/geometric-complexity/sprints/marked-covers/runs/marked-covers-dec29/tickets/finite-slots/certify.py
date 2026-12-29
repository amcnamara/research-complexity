"""Two fixed six-plat families. Integer arithmetic only, Python 3.12+."""
from math import gcd

from primary import KEEP, ZERO
from reflected import det
from walk import lift, slots, smith, tree
from witness import BLOCK, COLORS, ends, presentation, rank

U = (-4, -3, -3)
BACK = (3, 3, 4)
ROWS = KEEP[0]
OMIT = ZERO[0]


def diagram(sign, k):
    """Signed exponent in the fixed prefix is 4*sign. The variable slot is later."""
    prefix = U + (2*sign,)*4 + BACK
    before = prefix + BLOCK[:15]
    e = 60*k-1
    after = BLOCK[16:]
    blocks = slots(before) + [(3, e)] + slots(after)
    return before, e, after, blocks


def table(sign, k):
    before, e, after, blocks = diagram(sign, k)
    m, w, visit = lift(COLORS, blocks)
    assert visit == [0, 3, 2, 5, 4, 1] and w == 10-4*sign-60*k
    assert len(m) == 20 and all(len(row) == 11 for row in m)
    if k in (0, 1, -1):
        # Independently walk all letters, then delete tree columns.
        letters = before + (3 if e > 0 else -3,)*abs(e) + after
        assert len(letters) == 39 + abs(e)
        raw, axes, order, writhe = presentation(letters, COLORS)
        assert tree(COLORS) == [0, 2, 5, 7]
        assert (visit, w) == (order, writhe) and ends(axes[len(before)]) == "42513"
        assert m == [tuple(x for j, x in enumerate(row) if j not in tree(COLORS))
                     for row in raw]
    return m


def reduced(m):
    return [m[i-1] for i in ROWS]


def drop(a, i, j):
    return [row[:j-1]+row[j:] for r, row in enumerate(a, 1) if r != i]


def factors(sign, k):
    if sign < 0:
        return 6, 30*(122299*k - 2968)
    return 2, 6*(50792 - 2073045*k)


def check(sign):
    a, b = table(sign, 0), table(sign, 1)
    assert a[0][-1] == -1 and b[0][-1] == 14
    assert sorted([*ROWS, *(row[-1] for row in OMIT)]) == list(range(1, 21))
    for terms in OMIT:
        assert all(abs(x) in ROWS for x in terms[:-1])
        for m in (a, b):
            assert all(sum((1 if x > 0 else -1)*m[abs(x)-1][j] for x in terms) == 0
                       for j in range(11))

    def affine(k):
        return [tuple(x+k*(y-x) for x, y in zip(r, s)) for r, s in zip(a, b)]

    # Degree at most 11. Check the proposed signed determinant at 12 points.
    for k in range(12):
        u, v = factors(sign, k)
        assert det(reduced(affine(k))) == u*v
    u0, v0 = factors(sign, 0)
    u1, v1 = factors(sign, 1)
    assert gcd(u0*v0, u1*v1) == (180 if sign < 0 else 12)

    # Bound the gcd of order-ten minors. Each rank test uses a complete
    # residue system, and the two indicated minors have exact valuation one.
    expected = (9, 9, 10) if sign < 0 else (9, 10, 11)
    for p, want in zip((2, 3, 5), expected):
        assert all(rank(reduced(affine(k)), p) == want for k in range(p))
    assert all(det(drop(reduced(affine(k)), 3, 2)) % 4 == 2 for k in range(4))
    if sign < 0:
        assert all(det(drop(reduced(affine(k)), 2, 8)) % 9 == 3 for k in range(9))

    print("sign", sign, "constant", u0*v0, "linear", u1*v1-u0*v0,
          "ranks", expected, "tenth divisor", u0)
    # Extra integral Smith checks including negative and large slots.
    for k in (-111, -1, 0, 1, 2, 8, 49, 9277):
        u, v = factors(sign, k)
        actual = table(sign, k)
        assert actual == affine(k)
        assert smith(actual) == [1]*9 + [u, abs(v)]
    return a, b


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    assert gcd(122299, 2073045) == 1
    print("retained", ROWS)
    for sign in (-1, 1):
        check(sign)
    print("ok")
