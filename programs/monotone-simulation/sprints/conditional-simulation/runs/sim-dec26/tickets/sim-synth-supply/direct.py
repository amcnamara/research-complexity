"""Exact finite checks of high-group marks and low-group suppressions."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def weight_guard():
    checks = 0
    for r in range(1, 6):
        a = r//2
        for d in range(1, 5):
            for counts in product(range(d, 2*d+1), repeat=r):
                for dummy in range(r-a, r+1):
                    gap = sum(counts) + dummy - r*(d+1)
                    if gap < 0:
                        continue
                    size = sum(c > d for c in counts)
                    assert size <= a+gap
                    if size >= a:
                        assert 0 <= a+gap-size <= gap
                    checks += 1
    return checks


def low_hits():
    checks = 0
    for d in range(1, 8):
        mass = Counter()
        for n in range(d+1):
            for order in permutations(range(d)):
                live = order[0]
                erased = order[:n]
                # Bernoulli marginal with probability 1/3.
                mass[live, bool(n)] += comb(d, n)*2**(d-n)
                assert (live in erased) == (d-n < d)
                checks += 1
        for live in range(d):
            assert Fraction(mass[live, True], sum(mass.values())) == \
                (1-Fraction(2, 3)**d)/d
    return checks


def marks():
    checks = repeats = 0
    for r in range(3, 8):
        a = r//2
        for d in range(2, 6):
            n = r*(d-1)
            good = a*(d-1)
            for g in range(1, min(good, 3)+1):
                cells = tuple(combinations(range(n), g))
                p = Fraction(comb(good, g), comb(n, g))
                if n+2*g <= 3*good:
                    assert p >= Fraction(1, 3)**g
                for high in combinations(range(r), a):
                    count = 0
                    for sample in cells:
                        groups = {c//(d-1) for c in sample}
                        if groups.issubset(high):
                            count += 1
                            repeats += len(groups) < g
                        checks += 1
                    assert Fraction(count, len(cells)) == p
    return checks, repeats


def two_levels():
    checks = 0
    for length in range(1, 5):
        for d in range(1, 4):
            n = length*d
            for hits in range(1 << n):
                # Partition the physical zeros into the old slots.
                erased = sum(bool(hits & (((1 << d)-1) << (j*d)))
                              for j in range(length))
                assert (not erased) == (not hits)
                checks += 1
            beta = Fraction(1, 3)
            alpha = 1-(1-beta)**d
            assert (1-alpha)**length == (1-beta)**n
    return checks


if __name__ == "__main__":
    print("floors, low ranks, (marks, repeated groups), arrays",
          weight_guard(), low_hits(), marks(), two_levels())
