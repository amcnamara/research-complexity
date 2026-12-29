"""Check the count conversion and the shifted-sample comparator on small chains."""

from fractions import Fraction
from math import floor
from itertools import combinations, product

from controls import tables


def shifts():
    tested = 0
    for n, W in product(range(1, 11), range(1, 10)):
        for w in range(1, W+1):
            for z, B in product(range(n+1), range(W+1)):
                heights = []
                for u in range(1-w, W):
                    clamp = lambda j: min(n+w, max(0, j-u))
                    lo, hi = clamp(0), clamp(n+W)
                    assert max(lo, min(hi, 0)) == lo
                    assert max(lo, min(hi, n+w)) == hi
                    heights.append(clamp(z+B))
                    tested += 1
                assert sum(h >= z+w for h in heights) == B
                assert sum(h >= z+1 for h in heights) == B+w-1
    print("draws including endpoint clamps", tested)


def lookup():
    n = 3
    cube = set(range(1 << n))
    ops = list(tables(n))
    words = shifts_ok = 0
    for T, S in combinations(ops, 2):
        count = {z: int(z in T)+int(z in S) for z in cube}
        for W in range(2, 6):
            M = n+W
            score = {z: Fraction(M*count[z], 2)-z.bit_count() for z in cube}
            for b in set(score.values()):
                for w in range(1, W):
                    vals = [min(n+w, max(0, floor(Fraction(M*i, 2)-b)))
                            for i in range(3)]
                    assert vals == sorted(vals)
                    for z in cube:
                        H = max(vals[0], min(vals[1], (n+w)*int(z in T or z in S)),
                                min(vals[2], (n+w)*int(z in T and z in S)))
                        assert H == vals[count[z]]
                        if score[z] >= b+w:
                            assert H >= z.bit_count()+w
                            shifts_ok += 1
                        if score[z] <= b:
                            assert H <= z.bit_count()
                        words += 1
    print("lookup words", words, "required positive checks", shifts_ok)


def tilt():
    cases = 0
    for n in range(1, 10):
        for W, k, i in product(range(1, 8), range(-2*n, 2*n+1), range(11)):
            delta, t = Fraction(k, 2), Fraction(i, 10)
            assert ((delta+n*t)/(1+t) < W*(1-t)/(1+t)) == (delta+(n+W)*t < W)
            cases += 1
    print("mean-weight inequalities", cases)


if __name__ == "__main__":
    shifts()
    lookup()
    tilt()
