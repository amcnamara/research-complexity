"""Finite truth tables for the logic and disjoint flag placements in cylinder.md."""
from itertools import combinations, product
from math import comb


def branch_pairs():
    # T1 uses three one-bit seeds. Allow two of the three extrema as bounds.
    low, high = (tuple(x for x in range(8) if x.bit_count() == k) for k in (1, 2))
    count = 0
    for a, b in product(low, high):
        for x, y in product(range(8), repeat=2):
            if ((x in low and x != a or x == 0) and
                    (y in high and y != b or y == 7)) or (
                    x.bit_count() >= 2 and y.bit_count() < 2):
                assert (x & a, y & b) not in ((a, b), (x, y))
                count += 1
    return count


def banks():
    # Four bits per row, order H1,H2,J1,J2, rows no,no,yes,yes.
    collisions = extensions = 0
    for a, b, c, d in product(range(4), repeat=4):
        rows = [4*a, 4*b, 12+c, 12+d]
        undecidable = bool(set(rows[:2]) & set(rows[2:]))
        assert undecidable == (max(a, b) == 3 and min(c, d) == 0)
        collisions += undecidable
    # Only require the validity tests at the indicated extreme layers.
    for length in range(1, 13):
        for on, off, layer in product(range(length+1), range(length+1), range(length)):
            if on == 0 and off > layer:  # first accepts yes from 0, no rejected at layer
                assert all(on <= i < off for i in range(layer+1))
                extensions += 1
            if off == length and on <= layer:  # last rejects no through top
                assert all(on <= i < off for i in range(layer, length))
                extensions += 1
    return collisions, extensions


def placements():
    # At r=5 the witness positions have three names. Compare the ten
    # transversal constraints to the ten fixed cubic terms, including spare flags.
    edges = list(combinations(range(5), 2))
    m = len(edges)
    checks = 0
    for star in (True, False):
        flags = [(0 if star else i, 2*m+i) for i in range(2*m)]
        assert len(set(flags)) == 2*m
        assert len(set(sum(flags, ()))) == (2*m+1 if star else 4*m)
        for x in range(1 << m):
            spare = (1 << (m-x.bit_count()))-1
            assert x.bit_count()+spare.bit_count() == m
            for z in (0, spare, (1 << m)-1):
                for names in combinations(range(5), 3):
                    expected = actual = True
                    for i, (p, q) in enumerate(edges):
                        f, g = (x >> i) & 1, (z >> i) & 1
                        need = (p in names) + 2*(q in names)
                        accepted = [g, 1, 1, f]
                        actual &= any(accepted[j] and j & need == need for j in range(4))
                        expected &= need != 3 or f == 1
                    assert actual == expected
                    checks += 1
        for v in range(1024, 1090):
            anchors = 1 if star else 2*m
            k = (v+1)//2
            p = 3+m+anchors
            extra = 15+4*m+anchors-p
            Q = comb(v, 2)
            low, high = comb(k-p, 2), comb(k+extra, 2)
            assert high + m <= (Q+2)//3
            assert low + m + (v-k-extra)*(k-2) >= (2*Q)//3
    return checks


if __name__ == "__main__":
    print("branch comparisons", branch_pairs())
    print("collisions and extensions", banks())
    print("flag checks", placements())
