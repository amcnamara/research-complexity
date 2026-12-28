"""Finite checks for the randomized-cover comparison. Only the standard library."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def monochromatic(sizes, g):
    return sum(comb(t, g) for t in sizes)


def balanced(n, b):
    a, r = divmod(n, b)
    return (a + 1,) * r + (a,) * (b - r)


def occupancies(n, b):
    if b == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for tail in occupancies(n - a, b - 1):
            yield (a,) + tail


def check_balancing():
    cases = odd = 0
    for n in range(2, 19):
        for b in range(2, min(5, n) + 1):
            for g in range(2, min(n, 7) + 1):
                best = monochromatic(balanced(n, b), g)
                assert best * b ** (g - 1) <= comb(n, g)
                if b * g <= n:
                    scale = Fraction(1)
                    for i in range(1, g + 1):
                        scale *= Fraction(n - b * i, n)
                    assert Fraction(best * b ** (g - 1), comb(n, g)) >= scale
                for sizes in occupancies(n, b):
                    assert monochromatic(sizes, g) >= best
                    cases += 1
                    odd += n % 2
    print("occupancies, odd population", cases, odd)


def check_overlaps():
    # A nonempty bit mask gives the blocks containing each position.
    cases = 0
    for b, n in [(2, 6), (3, 5)]:
        for masks in product(range(1, 1 << b), repeat=n):
            cells = [m & -m for m in masks]
            for g in range(2, 1 + min(n, 4)):
                occupied = homogeneous = 0
                for subset in combinations(range(n), g):
                    common = (1 << b) - 1
                    for i in subset:
                        common &= masks[i]
                    occupied += bool(common)
                    homogeneous += len({cells[i] for i in subset}) == 1
                assert occupied >= homogeneous >= monochromatic(balanced(n, b), g)
                cases += 1
    print("overlapping covers with subset size", cases)


def check_moments():
    # Two uniform g-subsets of j labels. Use integer ratios throughout.
    cases = 0
    for k in range(2, 24):
        for g in range(1, min(k, 8) + 1):
            r, n = k + g, 2 * k + g
            def u(i):
                return Fraction(comb(r, i), comb(n, i))
            for j in range(g, n + 1):
                p = [Fraction(comb(g, i) * comb(j - g, g - i), comb(j, g))
                     for i in range(g + 1)]
                moment = sum(2 ** i * pi for i, pi in enumerate(p))
                assert moment == sum(Fraction(comb(g, i) ** 2, comb(j, i))
                                     for i in range(g + 1))
                assert moment <= Fraction(j + g, j) ** g
                total = sum(p[i] * u(2 * g - i) for i in range(1, g + 1))
                assert total <= 2 * (moment - 1) * u(g) ** 2
                cases += 1
    print("overlap moment triples", cases)


if __name__ == "__main__":
    check_balancing()
    check_overlaps()
    check_moments()
