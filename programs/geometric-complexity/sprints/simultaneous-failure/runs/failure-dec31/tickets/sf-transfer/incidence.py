"""Exact local checks for the two directions of the rectangle argument."""
from itertools import combinations, product
from math import comb
from fractions import Fraction


def slope_checks():
    earlier = later = quarters = traces = 0
    # Current X,Y, later target Z, and a fourth suffix bit R.
    points = tuple(product(range(2), repeat=4))
    for a, b, c, d, ab, ac, ad, bc, bd, cd in product((-1, 0, 1), repeat=10):
        gap = {
            (x, y, z, r): a*x+b*y+c*z+d*r+ab*x*y+ac*x*z+ad*x*r+bc*y*z+bd*y*r+cd*z*r
            for x, y, z, r in points
        }
        mn = min(gap.values())
        if a and not (ab or ac or ad):
            # On this background the first-bit slope is fixed across the suffix.
            assert all(gap[int(a > 0), y, z, r] > mn
                       for y, z, r in product(range(2), repeat=3))
            earlier += 1
        for x, y in product(range(2), repeat=2):
            if gap[x, y, 1, 0] == gap[x, y, 0, 0]:
                continue
            nz = sum(gap[x, y, 1, r] != gap[x, y, 0, r] for r in range(2))
            hits = sum(gap[x, y, z, r] > mn for z, r in product(range(2), repeat=2))
            assert 2*nz >= 2 and hits >= nz
            later += 1
            quarters += hits == 1
    assert quarters
    for x, e, u in product(range(2), repeat=3):
        values = [int(x == u and y == (u ^ e)) for y in range(2)]
        assert values[1]-values[0] == int(u == x)*(2*(x ^ e)-1)
        traces += 1
    return earlier, later, quarters, traces


def sample_checks():
    # Count all possible incidence degrees for the local estimates.
    draws = levels = 0
    for n in range(4, 30):
        for m in range(1, n+1):
            d = Fraction(m, n)
            for hits in range((m+1)//2, n+1):
                for length in range(1, m//4+1):
                    assert Fraction(comb(hits, length), comb(n, length)) >= (d/4)**length
                    draws += 1
            # At most d/2 on the complement, one on the good set.
            for high in range(n+1):
                good = Fraction(high, n)
                if good+(1-good)*d/2 >= d:
                    assert good >= d/2
                    levels += 1
    return draws, levels


def rank_mod2(vectors):
    basis = {}
    for v in vectors:
        while v:
            j = v.bit_length()-1
            if j not in basis:
                basis[j] = v
                break
            v ^= basis[j]
    return len(basis)


def supports():
    # A fixed support removes at most its dimension from diagonal rank.
    # Three independent own readings and three possible additional coordinates.
    eliminations = revisions = 0
    for off in product(range(8), repeat=3):
        own_on_kernel = []
        for u in range(8):
            out = 0
            for i in range(3):
                if u & (1 << i):
                    out ^= off[i]
            if out == 0:
                own_on_kernel.append(u)
        for size in range(4):
            for support in combinations(range(3), size):
                mask = sum(1 << j for j in support)
                if any(v & ~mask for v in off):
                    continue
                assert rank_mod2(own_on_kernel) >= 3-size
                eliminations += 1
    # On a chosen label set the earlier hits prescribe a bit per label.
    # Ignore all other labels. Test the small-tail bound used at the last step.
    for m in range(1, 129):
        bad = sum(comb(m, i) for i in range(m+1) if 4*i < m)
        assert bad**4 <= (2**m)**4 * Fraction(81, 128)**m
        revisions += 1
    return eliminations, revisions


if __name__ == "__main__":
    print("First slopes, later slopes, quarter hits, own traces", *slope_checks())
    print("Distinct draws, density checks", *sample_checks())
    print("Support eliminations, mask tails", *supports())
