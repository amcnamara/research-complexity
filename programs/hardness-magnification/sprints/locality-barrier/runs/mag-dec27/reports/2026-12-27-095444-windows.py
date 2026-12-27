"""Structural controls for relabeling, simultaneous erasure and biased counts."""
from collections import Counter
from fractions import Fraction
from itertools import product


def rows():
    # Two sites per row. Input pairings in both roles can differ by row.
    # Each bit of c changes the phase, each bit of b the enabling value.
    windows = replays = 0
    for c, b, order in product(range(16), repeat=3):
        u, v, p, q = [(order >> j) & 1 for j in range(4)]
        def bit(x, j):
            return (x >> j) & 1

        def run(x, prev):
            y, erased = 0, 0
            for j in range(4):
                k = j % 2
                a = bit(prev, k ^ u) if j < 2 else bit(y, k ^ p)
                z = bit(prev, k ^ v) if j < 2 else bit(y, k ^ q)
                if z != bit(b, j):
                    erased |= 1 << j
                else:
                    y |= (bit(x, j) ^ bit(c, j) ^ a) << j
            return y, erased

        # The first site has a specified use as a second predecessor.
        i = 0
        first_use = (i ^ u) ^ v
        later_use = 2 + (i ^ q)
        required = bit(b, later_use) ^ bit(b, first_use) ^ bit(c, i)
        bg = 15 if required == 0 else 0
        group = (1 << i) | (1 << first_use) | (1 << later_use)
        for prev in range(4):
            table = [run(x, prev) for x in range(16)]
            old = table[bg][1]
            assert old & group
            windows += 1
            for x, (state, erased) in enumerate(table):
                assert (old & ~erased).bit_count() <= ((x ^ bg) & 3).bit_count()
                sub = erased
                while sub:
                    assert table[x ^ sub][0] == state
                    sub = (sub-1) & erased
                    replays += 1
    return windows, replays


def pair_moments():
    # Two groups, each requesting a window on all its incident bins.
    # Test the one shared bin correction and what goes wrong for two.
    probs = (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4))
    q = Fraction(1, 64)
    cases = excess = 0
    for start in (0, 1, 2):
        bins = ({0, 1, 2}, set(range(start, start+3)))
        for prob in product(probs, repeat=3+start):
            def mass(ids):
                result = Fraction(1)
                for i in ids:
                    result *= prob[i]
                return result
            a, b = bins
            joint = mass(a | b) * (q / mass(a)) * (q / mass(b))
            assert joint == q*q / mass(a & b) <= q
            if joint > q*q / prob[2]:
                assert len(a & b) > 1
                excess += 1
            cases += 1
    assert excess
    return cases, excess


def biased():
    # Measured fibers on a six-dimensional cube. Positions may be padded.
    checks = 0
    for mask in range(1 << 6):
        total = Counter()
        for word in range(1 << 6):
            total[word & ~mask] += 7 ** (6 - word.bit_count())
        for word in range(1 << 6):
            g = mask.bit_count()
            assert 7 ** (6 - word.bit_count()) * 8**g <= total[word & ~mask] * 7**g
            checks += 1
    return checks


if __name__ == "__main__":
    print("signed windows and nonempty toggles", rows())
    print("joint inclusions and failures of the one-bin bound", pair_moments())
    print("biased mass comparisons", biased())
