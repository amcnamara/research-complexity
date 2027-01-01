"""Exact local tests of the pinned geometric implications. Only prescribed prices."""

from collections import Counter
from fractions import Fraction
from itertools import product


def block(x, y):
    return 4 * (x + y) - abs(x - 3 * y) - abs(y - 3 * x)


def probe(xs):
    left, middle, right = xs
    return 2 * middle - left - right


def cross_groups(reps):
    return len(set(reps[:2]).intersection(reps[2:]))


def deletion():
    """Six bits, three deleted. Partition the full labels into groups of four.
    The third payload bit chooses the sector. The two low bits run over
    00, 01, 10, 11 in that order. These groups lack the incidence guarantees.
    """
    D = 64
    ratios = range(1, D + 1)
    distribution = Counter(cross_groups(r) for r in product(range(8), repeat=4))
    assert distribution == {0: 2408, 1: 1576, 2: 112}
    assert cross_groups((0, 0, 0, 0)) == 1  # subcube
    assert cross_groups((0, 0, 1, 1)) == 0  # origin, A and B in separate groups
    assert cross_groups((0, 1, 1, 0)) == 2  # origin, two balanced groups

    # On each full word wall take a weighted Hamming contact. Every supplier
    # is strict. The terminal is the only place two readings can differ.
    # The value below is the signed terminal slope before mixing with zero.
    mix = Fraction(1, 2**127 + 1)
    for z in range(64):
        h = [sum(128**i for i in range(6) if (z ^ x) >> i & 1) for x in range(64)]
        assert h[z] == 0 and h.count(0) == 1
        for offset in range(0, 64, 4):
            a, b, c, d = h[offset:offset + 4]
            for x, y in ((a, b), (c, d)):
                assert x != 3 * y and y != 3 * x
            f, g = block(a, b), block(c, d)
            assert all(f != j * g for j in ratios)
            if offset <= z < offset + 4:
                left = z - offset < 2
                assert (f == 0) == left and (g == 0) != left
                j_sum = D if left else sum(ratios)
                # Height increases every gap by one. All signs persist here.
                shifted = block(64*a + 1, 64*b + 1) if left else block(64*c + 1, 64*d + 1)
                assert shifted == 8
                assert mix * (-1 - shifted * j_sum) != 0
            else:
                assert f > 0 and g > 0

    # For each possible subset of terminals retained within one sector
    # and group, use the four prescribed simple Hamming contacts. Test all
    # simultaneous sign bypasses and every allowed action for each ratio.
    def arm(action, x, y):
        return (x, y, min(x, y))[action]

    def signed(x, y, r, t):
        a, b = x - 3*y, y - 3*x
        return 4*(x + y) + arm(r, a, -a) + arm(t, b, -b)

    for subset in range(1, 16):
        both = bool(subset & 3 and subset & 12)
        available = set()
        for mask in product(range(3), repeat=4):
            pairs = []
            for anchor in range(4):
                if subset >> anchor & 1:
                    x, y, z, w = ((r ^ anchor).bit_count() for r in range(4))
                    pairs.append((signed(x, y, *mask[:2]), signed(z, w, *mask[2:])))
            assert all(min(f, g) >= 0 for f, g in pairs)
            # A terminal sum can vanish only if every ratio there vanishes.
            choices = [{r for r in range(3) if all(arm(r, f, j*g) == 0 for f, g in pairs)}
                       for j in ratios]
            assert all(r == choices[0] for r in choices)
            available.update(choices[0])
        if both:
            assert available == {2}
        else:
            assert available == ({0, 2} if subset & 3 else {1, 2})

    # In a balanced group the terminals at residues 1 and 2 have opposite
    # demands. A fixed choice for any ratio fails at one of them. Two
    # balanced groups at the origin have identical projected ratio columns.
    # Probe them on the simple wall of payload 4, scaling all gaps by L.
    L = 2**28
    for j in ratios:
        probes = []
        for e in (-1, 0, 1):
            gap = [L * (x.bit_count() - 1)**2 + (4*j + e) * (x & 1) +
                   4 * ((x >> 1) & 1) for x in range(8)]
            assert gap[4] == 0 and all(gap[x] > 0 for x in range(8) if x != 4)
            f, g = block(*gap[:2]), block(*gap[2:4])
            assert (f, g) == (8 * (4*j + e), 32)
            cols = [min(f, r * g) for r in ratios]
            probes.append(cols + cols)
        assert list(map(probe, zip(*probes))) == [8 * (j == r) for r in ratios] * 2
    print("Full strict contacts 64. Per-sector representative counts", dict(distribution))
    print("15 terminal subsets and all 81 simultaneous sign masks checked.")
    print("Duplicated ratio columns give [8I | 8I] of size 64 by 128.")


def oblique():
    """Probe the three other-group directions on the same wall.
    The oblique lift of singleton i has an extra singleton i+4 for i=4..7.
    Values are scaled by L, with one unit of displacement per probe.
    """
    for L in (2**18, 2**107):
        matrix = []
        for j in (1, 2, 3):
            samples = []
            for e in (-1, 0, 1):
                a, s = 4*j + e, 4
                # Linear prices of the singleton terms, using a common
                # quadratic gap (|x|-1)^2, zero on these words.
                singleton = {1: a, 2: s, 3: 0}
                for i, p in enumerate((6*L + 9*a, 2*L + 3*s,
                                       3*L + 2*a, L + 2*s), 4):
                    singleton[i] = singleton[i + 4] = Fraction(p, 2)
                assert all(p > 0 for i, p in singleton.items() if i != 3)
                x, y, z, w = (singleton[i] + singleton[i + 4] for i in range(4, 8))
                f, g = block(x, y), block(z, w)
                assert f == 16*L + 6*s + 18*min(a, s)
                assert g == 8*L + 4*s + 4*min(a, 3*s)
                samples.append([min(a, r*s) for r in (1, 2, 3)] +
                               [min(f, r*g) for r in (1, 2, 3)])
            row = list(map(probe, zip(*samples)))
            assert row[:3] == [int(j == r) for r in (1, 2, 3)]
            matrix.append(row[3:])
        assert matrix == [[0, 0, 18], [0, 8, 0], [4, 0, 0]]
    print("Other-group block has rank three at both scales, determinant -576.")


if __name__ == "__main__":
    deletion()
    oblique()
