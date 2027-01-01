"""Exact swap bound for small row families, including nonproduct families."""

from itertools import combinations, permutations
from fractions import Fraction
from math import gcd


def subsets(items):
    for i in range(len(items) + 1):
        yield from map(frozenset, combinations(items, i))


def check_family(family, l, h, t):
    total = bad = cases = 0
    for positions in combinations(range(l), t):
        observations = []
        for i, z in permutations(positions, 2):
            others = frozenset(positions).difference((i, z))
            traces = {b & others for b in family if i in b and z not in b}
            observations.append((i, z, others, traces))
        for b in family:
            good = {z: set() for z in b}
            for i, z, others, traces in observations:
                total += 1
                if b & others not in traces:
                    bad += 1
                elif z in b and i not in b:
                    good[z].add(i)
            for z in b.intersection(positions):
                s = good[z]
                witnesses = [a for a in family if z not in a and len(a & s) == 1]
                assert len({tuple(bool(a & j) for a in witnesses) for j in subsets(s)}) == 2**len(s)
                cases += 1
    # Exponentiate (8) in base two and clear denominators.
    e, f = bad*(l-t+1), 2*total
    common = gcd(e, f)
    e, f = e//common, f//common
    assert (l*l)**e * (h**h*(l-h)**(l-h)*len(family))**f <= (
        (l*l-h*(l-h))**e * (l**l)**f)
    return total, cases


if __name__ == "__main__":
    families = draws = witness_sets = 0
    for l, h in ((4, 2), (5, 2)):
        rows = tuple(map(frozenset, combinations(range(l), h)))
        for family in subsets(rows):
            if not family:
                continue
            families += 1
            for t in range(2, l+1):
                m, k = check_family(family, l, h, t)
                draws += m
                witness_sets += k
    p = Fraction(98, 1000)
    assert (1-p*(1-p))**8 < Fraction(1, 2)
    assert Fraction(1, 1024) < p/100
    assert sum(Fraction(1, i) for i in (128, 32, 10, 50)) < Fraction(160, 1000)
    print(families, "families,", draws, "draws,", witness_sets, "swap sets")
