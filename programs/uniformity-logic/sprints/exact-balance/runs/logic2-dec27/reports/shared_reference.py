"""Exact finite checks for a single length held fixed throughout a trial."""
from fractions import Fraction
from itertools import combinations_with_replacement, product


def compare():
    # Four seed atoms. Each mask records acceptance of the corresponding
    # two-bit prefix. Repeat each word twice with quota one. This can be
    # read at actual lengths four through seven.
    n = 4
    sets = range(1 << n)
    pairs = {}
    for x, y in product(sets, repeat=2):
        count = 0
        for i, h in product(range(n), range(1, 5)):
            a = (x >> i) & 1
            b = (y >> i) & 1
            count += (h <= 1 + 2*a) and (h > 1 + 2*b)
        assert count == 2*(x & ~y).bit_count()
        pairs[x, y] = count // 2  # in units of 1/8
    checked = 0
    for masks in combinations_with_replacement(sets, n):
        sizes = [x.bit_count() for x in masks]
        totals = [sum(x >> i & 1 for x in masks) for i in range(n)]
        # distances to the pointwise mean in units of 1/16
        dist = [sum(abs(n * ((x >> i) & 1) - totals[i]) for i in range(n))
                for x in masks]
        for power in range(1, 5):
            mass = sum(pairs[x, y]**power for x in masks for y in masks)
            # M = mass/(4 * 8^a), D = spread/16^a.
            spread = sum(d**power for d in dist)
            assert mass * 2**power <= 4 * spread <= mass * 8**power
            for x, size in zip(masks, sizes):
                terms = sum(pairs[x, y]**power for y in masks)
                excess = max(4*size - sum(sizes), 0)
                assert terms * 4**power >= 4 * excess**power
            checked += 1
    return checked


def examples():
    # Ideal independent steps. One common reference for all steps.
    for a in range(1, 6):
        for j in range(2, 11):
            n = 2**j
            for ordinary in (0, 1):
                high = n//2 if not ordinary else 1
                low = n-high
                q = Fraction(4-ordinary, 8)
                mass = high*low*q**a/n
                if ordinary:
                    assert mass == (n-1)*Fraction(3, 8)**a/n < 1
                else:
                    assert mass == Fraction(n, 2**(a+2))
            # Sampling a fresh reference at each step gives a different law.
            if a > 1:
                assert Fraction(1, 4)**a < Fraction(1, 2)**a/2


if __name__ == "__main__":
    print("Four-length populations with powers", compare())
    examples()
    print("Both fixed examples passed at nine sizes and five powers.")
