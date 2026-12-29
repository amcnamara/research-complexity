"""Exact affine certificates for both earlier Bockstein diagrams."""
from operations import ALIGN, K, V, backwards
from reflected import det
from walk import COLORS, J, lift, slots, tree
from witness import ends, presentation

KEEP = [(1, 2, 3, 4, 5, 6, 9, 10, 16, 18, 20), (*range(1, 9), 16, 18, 20)]
# The largest row in each signed sum is the omitted row with coefficient one.
ZERO = [
    [(-1, 5, -6, 7), (-1, -2, 3, 4, -6, 8), (1, 6, 11), (1, 2, -5, 6, 12),
     (1, 2, -4, 6, 13), (4, 9, 14), (5, 10, 15), (-1, 4, -6, 9, -16, 17),
     (-1, -2, 4, 5, -6, 10, -18, 19)],
    [(-1, 4, -6, 9), (-1, 4, -6, 10), (1, 6, 11), (2, 7, 12), (3, 8, 13),
     (1, 6, 14), (1, -4, 5, 6, 15), (-1, 2, -16, 17), (-18, 19)]
]


def order_formula(i, k):
    if i == 0:
        return 1344*(28-1065*k)
    return 20160*(171+21434*k-57600*k*k)


def matrix(i, k):
    if i == 0:
        colors, before, after, g, e = COLORS, J[:15], J[16:], 3, 60*k-1
    else:
        colors, before, after, g, e = ALIGN, V, backwards(V)+K, 1, 60*k
    a, w, travel = lift(colors, slots(before)+[(g, e)]+slots(after))
    assert w == (10 if i == 0 else 38)-60*k
    if k in (-4, 0, 1):
        # Original single-letter implementation, with all 15 columns.
        word = before + (g if e > 0 else -g,)*abs(e) + after
        raw, axes, tour, wr = presentation(word, colors)
        assert tour == travel and wr == w
        if e:
            assert ends(axes[len(before)]) == ("42513" if i == 0 else "12345")
        assert a == [tuple(x for j, x in enumerate(r) if j not in tree(colors)) for r in raw]
    return a


def check(i):
    a, b = matrix(i, 0), matrix(i, 1)
    assert len(a) == len(b) == 20
    assert sorted([*KEEP[i], *(s[-1] for s in ZERO[i])]) == list(range(1, 21))
    for s in ZERO[i]:
        assert all(abs(x) in KEEP[i] for x in s[:-1])
        for table in (a, b):
            for j in range(11):
                assert sum((1 if x > 0 else -1)*table[abs(x)-1][j] for x in s) == 0

    values = []
    for k in [*range(12), -4]:
        c = [[x+k*(y-x) for x,y in zip(r,u)] for r,u in zip(a,b)]
        assert c == [list(r) for r in matrix(i, k)]
        f = det([c[j-1] for j in KEEP[i]])
        assert f == order_formula(i, k)
        values.append(f)
    print("case", i+1, "retained rows", KEEP[i], "determinants at 0..11 and -4", values)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for case in (0, 1):
        check(case)
