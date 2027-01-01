"""Tests on fixed masks, triples and contact restrictions only."""
from itertools import product, combinations
from fractions import Fraction as Q


def pair(x, y, signs=(None, None)):
    def term(u, sign):
        return abs(u) if sign is None else sign*u

    return 4*(x+y) - term(x-3*y, signs[0]) - term(y-3*x, signs[1])


def masks():
    # A binary tree with four leaves and six independently bypassable
    # absolute values. Every prescribed zero leaf must remain a zero.
    total = 0
    for signs in product((-1, 1, None), repeat=6):
        kept = True
        for leaf in range(4):
            a, b, c, d = [0 if i == leaf else 41**i for i in range(4)]
            x = pair(a, b, signs[:2])
            y = pair(c, d, signs[2:4])
            z = pair(x, y, signs[4:])
            assert x >= 0 and y >= 0 and z >= 0
            kept &= z == 0
            total += 1
        assert kept == all(t is None for t in signs)
    return total


def triples():
    # An affine pair of bits distinguishes three given words, with values
    # 10, 01, 00 after relabeling. Penalize quadratic deviations from them.
    words = list(product((0, 1), repeat=4))
    total = 0
    for face in combinations(words, 3):
        isolates = {}
        for j, col in enumerate(zip(*face)):
            if sum(col) in (1, 2):
                isolates[col.index(int(sum(col) == 1))] = j
        assert len(isolates) >= 2
        i, j = list(isolates)[:2]
        x, y, w = face[i], face[j], face[3-i-j]
        for z in words:
            u = int(z[isolates[i]] != w[isolates[i]])
            v = int(z[isolates[j]] != w[isolates[j]])
            gap = u*v + sum((t - c - u*(a-c) - v*(b-c))**2
                            for a, b, c, t in zip(x, y, w, z))
            assert (gap == 0) == (z in face)
            total += 1
    return total


def contacts():
    # Three groups each using two disjoint suffix triples. In group i,
    # suffix 2*i has the two isolated colors. Coordinates u,v are prices
    # on bits 1,2 of the smaller cube. The fixed contact has bits 00.
    def gap(z, side, u, v, center):
        return (z ^ (2*center)).bit_count() + (u if side == 0 else v)

    def color(i, side, u, v, center):
        return pair(*(gap(2*i+j, side, u, v, center) for j in range(2)))

    terms = list(product(range(3), range(1, 17)))
    count = 0
    for scale in (Q(1, 2**12), Q(1, 2**104)):
        for i, j in terms:
            v = scale
            for t, l in terms:
                samples = []
                for offset in (0, -1, 1):
                    u = scale * (j + Q(offset, 4))
                    a = color(t, 0, u, v, i)
                    b = color(t, 1, u, v, i)
                    samples.append(min(a, l*b))
                jump = 2*samples[0]-samples[1]-samples[2]
                if i == t:
                    assert jump == (2*scale if j == l else 0)
                elif l != 1:
                    # The other groups have equal positive limiting pairs.
                    # Only ratio one can interfere in this fixture.
                    assert jump == 0
                count += 1
    return count


if __name__ == "__main__":
    print("mask visits", masks())
    print("triple incidence tests", triples())
    print("contact differences", contacts())
