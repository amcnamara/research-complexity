"""Finite checks for the separate maps and the price of saving a tuple."""
from itertools import combinations, product


def ports(*tests):
    return {a for a in range(16)
            if all((a & mask).bit_count() % 2 == bit for mask, bit in tests)}


def masks():
    # At a tuple the first two incidences, then the third and the leaf.
    # Local slots at either equality node: outer, outer, middle.
    equal = ports((3, 0), (5, 0))
    assert len(equal) == 4 and equal <= ports((3, 0))
    checked = 0
    for a, b, c, z in product(range(2), repeat=4):
        defect = a ^ b ^ c
        mid = a ^ b
        assert equal <= ports((a + 2*b + 4*mid, 0))
        assert equal <= ports((c + 2*defect + 4*mid, 0))
        leaf = ports((1, z))
        lost = leaf - ports((defect, 0))
        assert len(lost) == 8 * (defect & z)
        assert len(ports((1, z))) == 8
        checked += 1
    # Every internal parity and the special leaf.
    for h in (0, 1):
        assert ports((7, 0)) <= ports((7*h, 0))
    assert len(ports((7, 0))) == len(ports((1, 1))) == 8
    print("tuple patterns", checked)
    return equal


def links(equal):
    cases = 0
    for length in (3, 4, 5, 10, 31, 101, 1024):
        for z, h in product(range(2), repeat=2):
            price = 2 * (len(ports((3, 0))) - len(equal))
            # The middle link has zero at its two ends, ones between.
            slope = [0] + [1] * (length-2) + [0]
            parity = 0
            for a, b in zip(slope, slope[1:]):
                row = ports((3, 0)) if a == b else ports((1, z), (2, z))
                active = ports((3*h, 0))
                rhs = (a ^ b) & z
                parity ^= rhs
                saved = ports((a + 2*b, rhs))
                assert row <= active and row <= saved
                assert (z * 3) in row and len(saved) - len(row) <= 4
                price += len(saved) - len(row)
            assert price == 16 and parity == 0
            cases += 1
    # At length two a single internal relay between two zero slopes
    # would instead need 12 deletions to leave just the prescribed pair.
    assert len(ports((0, 0))) - len(ports((1, 0), (2, 0))) == 12
    print("middle paths", cases, "price per tuple", price)


def source():
    # Subdivide edge 01 of K4 and charge the new vertex 4. Alphabet two.
    edges = list(combinations(range(4), 2))[1:] + [(0, 4), (1, 4)]
    inc = [[j for j, e in enumerate(edges) if w in e] for w in range(5)]
    tuples = [(w, t) for w in range(5) for t in product(range(2), repeat=len(inc[w]))]
    rows = []
    for x in product(range(2), repeat=7):
        chosen = [j for j, (w, t) in enumerate(tuples)
                  if tuple(x[i] for i in inc[w]) == t]
        assert len(chosen) == 5 and tuples[chosen[-1]][0] == 4
        for i in range(7):
            for a in range(2):
                leaves = sum(t[inc[w].index(i)] == a for j in chosen
                             for w, t in [tuples[j]] if i in inc[w])
                assert leaves == 2 * (x[i] == a)
        rows.append((x, sum(1 << j for j in chosen)))
    # Sets of tuples are packed in integers. Compare terminal losses with
    # the source endpoint parity by a separate boundary calculation.
    owner = [sum(1 << j for j, (u, _) in enumerate(tuples) if u == w)
             for w in range(5)]
    cols = []
    for y in range(1 << 14):
        bad = 0
        for j, (w, t) in enumerate(tuples):
            signs = [(y >> (2*i + a)) & 1 for i, a in zip(inc[w], t)]
            if w == 4:
                signs.append(1)
            assert len(signs) == 3
            bad |= (sum(signs) & 1) << j
        cols.append(bad)
    boundary = [(1 << u) ^ (1 << v) for u, v in edges]
    for x, selected in rows:
        cells = [1 << (2*i + a) for i, a in enumerate(x)]
        for y, bad in enumerate(cols):
            expected = 1 << 4
            for code, cut in zip(cells, boundary):
                if y & code:
                    expected ^= cut
            lost = selected & bad
            decoded = sum(1 << w for w, group in enumerate(owner) if lost & group)
            assert decoded == expected and lost
    print("tuples", len(tuples), "row-column pairs", len(rows)*len(cols))


if __name__ == "__main__":
    links(masks())
    source()
