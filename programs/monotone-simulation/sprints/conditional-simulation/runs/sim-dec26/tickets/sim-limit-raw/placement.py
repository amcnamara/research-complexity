"""Same-weight test of the separate transcript and raw-predicate charges.

The toy yes graph is a triangle. The no graph is a three-edge path.
This checks the restriction argument, not a finite size lower bound.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product

from raw import increasing


edges = tuple(combinations(range(4), 2))
words = tuple(range(64))
slice3 = tuple(x for x in words if x.bit_count() == 3)


def orbit(graph):
    return tuple(sum(1 << edges.index(tuple(sorted((s[i], s[j]))))
                     for i, j in graph) for s in permutations(range(4)))


yes = orbit(((0, 1), (0, 2), (1, 2)))
no = orbit(((0, 1), (1, 2), (2, 3)))
assert set(yes + no) <= set(slice3)
# Contrast rows in units of 1/120, separately for each provisional label.
plus = {x: 5*yes.count(x)-6 for x in slice3}
minus = {x: 6-5*no.count(x) for x in slice3}


def one_bit(y, domain, i):
    return all(len({y[x] for x in domain if (x >> i) & 1 == b}) <= 1
               for b in (0, 1))


def check():
    # Freeze the guard f to the first edge. Branches can use g,h,i,
    # with both adjacent and disjoint pairs represented.
    menu = [(a, b) for a in range(3) for b in range(a, 3)]
    # The three monotone responses to the raw bit, ordered pointwise.
    response = ((0, 0), (0, 1), (1, 1))
    raw = tuple(increasing(3))
    ok = charged = seen = static = 0
    for lo, hi in product(raw, repeat=2):
        y = tuple((hi if x & 1 else lo)[(x >> 1) & 7] for x in words)
        varies = not one_bit(y, words, 0)
        for m0, m1 in product(menu, repeat=2):
            h = (m0, m1)
            a = sum(plus[x]*response[h[x & 1][1]][y[x]] for x in slice3)
            b = sum(minus[x]*response[h[x & 1][0]][y[x]] for x in slice3)
            if varies:
                charged += 1
                seen += int(a != 0 or b != 0)
            else:
                assert a == b == 0
                ok += 1
    # On constant transcripts, only copies of the predicate matter.
    for g in raw:
        y = tuple(g[x & 7] for x in words)
        for m in menu:
            for label, row in enumerate((minus, plus)):
                out = sum(row[x]*response[m[label]][y[x]] for x in slice3)
                assert out == (m[label] == 1)*sum(row[x]*y[x] for x in slice3)
                if any(one_bit(y, slice3, i) for i in range(6)):
                    assert out == 0
                static += 1
    # A literal on a different edge is enough to create a wedge
    # when the branch response is zero for f=0 and copies g for f=1.
    gap = tuple(F(sum((x & 3) == 3 for x in law), len(law))
                for law in (yes, slice3, no))
    assert gap == (F(1, 4), F(1, 5), F(1, 6))
    assert ok and seen
    print("moving cases retained, charged, showing a contrast", ok, charged, seen)
    print("constant cases", static, "wedge means", *gap)


if __name__ == "__main__":
    check()
