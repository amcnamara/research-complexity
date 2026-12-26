"""Exact finite checks for the rep-dec25 cutoff. No asymptotic verdicts."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations


def character(a, i):
    return (-1) ** ((a & i).bit_count() % 2)


def parity_profiles():
    # Both integer profiles have denominator 208. Bits are numbered from zero.
    p = [24, 12, 12, 16] + [8, 12, 12, 16] * 3
    q = [24, 8, 8, 8, 16, 16, 12, 12, 16, 16, 12, 12, 12, 12, 12, 12]
    assert sum(p) == 208 and sorted(p) == sorted(q)
    g = range(16)
    nonzero = range(1, 16)
    moments = {a: sum(q[i] * character(a, i) for i in g) for a in nonzero}
    assert sum(map(abs, moments.values())) == 208
    for i in g:
        # Hyperplane a contributes its entire weight uniformly on eight cells.
        assert sum(max(0, w * character(a, i)) for a, w in moments.items()) == 8*q[i]
    eps = Fraction(1, 156)
    assert Fraction(moments[2], 416) - eps == Fraction(11, 156)

    scores = [(x - 8) // 2 for x in p]
    best = max(sum(scores[i] for i in g if character(a, i) == sign)
               for a in nonzero for sign in (-1, 1))
    assert best == 8*3
    average = Fraction(sum(x*u for x, u in zip(p, scores)), 208)
    assert average - 3 - Fraction(23, 2)*eps == Fraction(1, 312)
    # Check the three coefficient patterns directly on unordered pairs.
    planes = 0
    for d in nonzero:
        pairs = {(i, i ^ d): scores[i] + scores[i ^ d] - 6
                 for i in g if i < (i ^ d)}
        assert len(pairs) == 8
        if d % 4 == 3:
            assert pairs[0, d] == 6 and sorted(pairs.values()) == [-2]*7 + [6]
        elif d % 4:
            assert pairs[0, d] == 4 and sorted(pairs.values()) == [-4]*3 + [0]*4 + [4]
            # In the quotient the four participating pairs are a plane.
            selected = {k for ij, v in pairs.items() if v for k in ij}
            assert selected == set(range(0, 16, 4)) | {i ^ d for i in range(0, 16, 4)}
        else:
            assert sorted(pairs.values()) == [-6] + [-2]*4 + [2]*3
            for a in nonzero:
                if character(a, d) != 1:
                    continue
                for sign in (-1, 1):
                    assert sum(v for (i, _), v in pairs.items() if character(a, i) == sign) <= 0
                    planes += 1
    assert planes == 42
    print("15 directions, 42 quotient planes, margins 1/312 and 11/156")


def persistent_poisson():
    # Compare all ordered pairs without fixing either permutation.
    sparse = [tuple(2*((i == a) - (i == b)) for i in range(8))
              for a, b in permutations(range(8), 2)]
    dense = [tuple(2*(i in plus) - 1 for i in range(8))
             for plus in combinations(range(8), 4)]
    assert len(set(sparse)) == 56 and len(set(dense)) == 70
    signed = Counter()
    for left, right, factor in ((sparse, sparse, 1), (sparse, dense, -2), (dense, dense, 1)):
        weight = Fraction(factor, len(left)*len(right))
        for x in left:
            for y in right:
                signed[sum(u*v for u, v in zip(x, y))] += weight
    expected = dict(zip(range(-8, 9, 4), [1, -4, 6, -4, 1]))
    assert {x: w*Fraction(280, 9) for x, w in signed.items()} == expected
    for degree in range(4):
        assert sum(w*x**degree for x, w in signed.items()) == 0
    assert sum(w*x**4 for x, w in signed.items()) > 0
    print("11,956 ordered pairs, first nonzero signed moment at degree four")


if __name__ == "__main__":
    parity_profiles()
    persistent_poisson()
