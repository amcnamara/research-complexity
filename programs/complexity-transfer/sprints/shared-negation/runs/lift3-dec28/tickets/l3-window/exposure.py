"""Finite controls for the scope and rounding of the exterior-score bounds."""
from itertools import combinations, product
from math import comb
from fractions import Fraction


def pairs():
    # Two copies of K4, matched, charge at vertex zero. Singleton groups.
    m = 4
    edges = [(i, i+m) for i in range(m)]
    edges += list(combinations(range(m), 2)) + list(combinations(range(m, 2*m), 2))
    assert all(sum(i in e for e in edges) == 4 for i in range(2*m))
    words = masks = 0
    for g in range(1, m):
        for T in combinations(range(m), g+1):
            for a in T:
                # Nonzero tuple label = unit on the first (matching) incidence.
                row = [{0} for _ in range(2*m)]
                for i in T:
                    row[i].add(1)
                row[a].remove(0)
                # Offset on edge 0-a, with slope only on the matching edge at a.
                for v, z in enumerate(row):
                    for bit in z:
                        offset = int(a != 0 and v in (0, a))
                        slope = bit if v in (a, a+m) else 0
                        assert offset ^ slope == int(v == 0)
                assert all(row[i] & row[i+m] for i in range(m) if i != a)
                assert not row[a] & row[a+m]
                assert sum(map(len, row)) == 2*m+g
                assert sum(len(z)-1 for z in row) == g
                words += 1
                # An omitted bit may hide at most one new high. The old
                # zero-tuple at a is the single removed raw bit.
                for take in product((0, 1), repeat=g+2):
                    hidden = sum(take[:-1])
                    exterior_jump = g-hidden+take[-1]
                    for slack in range(g):
                        if exterior_jump <= slack:
                            assert hidden >= g-slack
                        masks += 1
    return words, masks


def incidence():
    cases = 0
    for m in range(2, 12):
        for L in range(m+1):
            for g in range(1, m+1):
                for r in range(g):
                    h = g-r
                    hit = sum(comb(L, j)*comb(m-L, g-j) for j in range(h, g+1))
                    assert hit <= comb(L, h)*comb(m-h, g-h)
                    assert Fraction(hit, comb(m, g)) <= Fraction(comb(L, h)*comb(g, h), comb(m, h))
                    if r == 0:
                        assert hit == comb(L, g)
                    cases += 1
    return cases


def remove():
    count = 0
    for h in range(-2, 11):
        for r, cap in product(range(4), repeat=2):
            for ext, inside in product(range(9), range(cap+1)):
                if ext <= h+r:
                    assert ext+inside <= h+r+cap
                for gain in range(1, 9):
                    if ext >= h:
                        if gain > r:
                            assert ext+gain > h+r
                        if gain > r+cap:
                            assert ext+inside+gain > h+r+cap
                    count += 1
    return count


def prices():
    rows = 0
    for j in range(21, 401):
        for v in (2**(j-1)+1, 75*2**j//128, 75*2**j//128+1, 2**j):
            ranks = v//1200
            for width in (7, 8):
                flags = (ranks+width-1)//width
                assert (flags-1).bit_length() <= j+4-17
                if width == 8 and 128*v <= 75*2**j:
                    assert (flags-1).bit_length() <= j+4-18
                rows += 1
    return rows


if __name__ == '__main__':
    print('words, mask comparisons', pairs())
    print('incidence bounds', incidence())
    print('threshold controls', remove())
    print('price controls', prices())
