"""Exact checks of the local-to-global estimate and the three-test control."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def loss(k, p):
    """Bias of absolute value for a mean of k iid signs with positive chance p."""
    a, b = p.numerator, p.denominator
    numerator = sum(abs(2*j - k) * comb(k, j) * a**j * (b-a)**(k-j)
                    for j in range(k+1))
    return Fraction(numerator, k * b**k) - abs(2*p - 1)


def exact_losses():
    eps = Fraction(1, 10)
    for k in range(1, 101):
        central = Fraction(comb(2*(k//2), k//2), 2**(2*(k//2)))
        assert loss(k, Fraction(1, 2)) == central
        assert (central < eps) == (k >= 64)
        if k in (63, 64, 100):
            print("fair loss", k, central)
    for j in range(129):
        p = Fraction(j, 128)
        assert 0 <= loss(64, p) <= loss(64, Fraction(1, 2))


def triple_control():
    # Eight questions. There are four copies of each nonzero triple, plus
    # one more copy of four triples. Each of the 32 tape outcomes is fair.
    points = list(product((0, 1), repeat=3))
    nonzero = points[1:]
    tapes = nonzero*4 + nonzero[:4]

    def sign(x, r):
        return (-1) ** sum(a*b for a, b in zip(x, r))

    columns = {x: tuple(sign(x, r) for r in tapes) for x in points}
    # All tape coordinates cancel. This holds before taking an average
    # against any report, including a randomized report.
    assert all(sum(row) == 0 for row in zip(*columns.values()))
    for size in (1, 2, 3):
        margins = []
        for chosen in combinations(points, size):
            vote = [sum(columns[x][i] for x in chosen) for i in range(32)]
            # Mean zero at ties corresponds to a fresh fair bit.
            report = [(v > 0) - (v < 0) for v in vote]
            score = min(Fraction(sum(a*b for a, b in zip(columns[x], report)), 32)
                        for x in chosen)
            margins.append(score)
        assert len(margins) == comb(8, size)
        assert min(margins) >= Fraction(3, 8) > Fraction(7, 20)
        print("list size, lists, minimum achieved", size, len(margins), min(margins))


def score_checks():
    # A lost row stops participating. The bound is for one designated row.
    rho = Fraction(199, 200)
    assert rho + Fraction(1, 1000) * rho**(-100) < 1
    assert rho**4000 < Fraction(1, 10**6)
    for edge_size in range(1, 101):
        assert -100 + (edge_size - 1) <= -1
    assert Fraction(1, 36*40) - Fraction(1, 10000) > Fraction(1, 2000)
    # Both slack transfers used by the report lemma.
    gap = loss(64, Fraction(1, 2))
    assert Fraction(7, 20) - gap > Fraction(1, 4)
    assert Fraction(3, 20) - gap > Fraction(1, 20)


if __name__ == "__main__":
    exact_losses()
    triple_control()
    score_checks()
