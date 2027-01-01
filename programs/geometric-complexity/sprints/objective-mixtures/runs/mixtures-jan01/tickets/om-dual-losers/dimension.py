"""Fixed direct-label and mixture fixtures for dimension.md.

The physical slots and their seven profiles are given here. No comparison
graph, assignment routine, or change of the known winning word is needed.
"""
from itertools import combinations, product
from math import isqrt

from checks import dot, loss, mod_rank


def monomials(bits):
    return [1, *bits, *(x*y for x, y in combinations(bits, 2))]


def coefficients(bits, r):
    v = (1, *bits, *((0,)*(3*r-1-len(bits))))
    return tuple(2-r*(i+j)+r*(r-1)*i*j for i, j in combinations(v, 2))


def diagonal_factors(entries):
    poly = [1]
    for a in entries:
        poly = [x+a*y for x, y in zip(poly+[0], [0]+poly)]
    return poly


def seven():
    # Labels 1 through 4 in the direct display. Label 0 is always present.
    triples = list(product((0, 1), repeat=3))
    words = [(x, y, z, x*y) for x, y, z in triples if x*y*z == 0]
    # On the first three slots the seven projected moments span all eight.
    assert len(words) == mod_rank(monomials(w[:3]) for w in words) == 7
    assert mod_rank(monomials(t) for t in triples) == 7
    # On the fourth slot the two given linear equalities in the moments
    # exclude exactly the nine unwanted extensions.
    branches = [(x, y, z, a) for x, y, z in triples for a in (0, 1)]
    assert all((x*y == a and z*a == 0) == ((x, y, z, a) in words)
               for x, y, z, a in branches)
    assert mod_rank(monomials(w) for w in words) == 7
    # Multiplication in a basis of the seven degree <= 2 monomials of
    # the first three labels. Here xyz=0 and the fourth label equals xy.
    basis = [set(i) for j in range(3) for i in combinations(range(3), j)]
    products = 0
    for w in words:
        row = monomials(w[:3])
        for label, support in enumerate([{0}, {1}, {2}, {0, 1}]):
            for i, a in enumerate(basis):
                union = a | support
                value = 0 if len(union) > 2 else row[basis.index(union)]
                assert value == w[label]*row[i]
                products += 1
    entries = patterns = 0
    for r in (3, 4):
        rows = []
        coeff = [coefficients(w, r) for w in words]
        L = r*(r-1)
        for mask in combinations(range(3*r), r):
            a = set(mask)
            pairs = tuple(int(i in a and j in a)
                          for i, j in combinations(range(3*r), 2))
            hits = [int(0 in a)+sum(bit for i, bit in enumerate(w, 1) if i in a)
                    for w in words]
            direct = [L*loss(0, 1, j) for j in hits]
            assert direct == [dot(pairs, b) for b in coeff]
            rows.append(direct)
        for row, right in zip(rows, rows[1:]+rows[:1]):
            for z in (0, 1, 10**40):
                mixed = [a+z*b for a, b in zip(row, right)]
                assert all(x >= 0 for x in diagonal_factors(mixed))
                entries += len(mixed)
            # A contrast of genuine rows only for the scalar sign identity.
            f = [a-b for a, b in zip(row, right)]
            assert (min(f) < 0) == (min(diagonal_factors(f)) < 0)
            patterns += 1
    print("seven profiles: products", products, "mixture entries", entries, "contrasts", patterns)


def dimensions():
    # Whole Boolean intervals of direct physical slots and their
    # first two layers, not a simulation of the comparison lift.
    total = 0
    for n in range(1, 9):
        bits = list(product((0, 1), repeat=n))
        for m in sorted({1, 2, n}):
            if m > n:
                continue
            sample = [b for b in bits if sum(b) <= m]
            rank = mod_rank(monomials(b) for b in sample)
            dim = rank-1
            assert len(sample) <= 1+n*2**isqrt(2*dim)
            r = max(3, (n+3)//3)
            assert mod_rank([1, *coefficients(b, r)] for b in sample) == rank
            total += 1
    print("moment rank cases", total)


def caps():
    good = fractional = 0
    for a in range(7):
        for u in range(a+1):
            for t in range(8):
                b = min(u, t)
                d = max(0, t-a)
                assert 0 <= b <= min(u, t) and t-b <= a-u+d
                if min(u, a-u)+d == 0:
                    assert b == (0 if not u else t)
                    good += 1
                else:
                    fractional += 1
    print("scale caps", good, "clean", fractional, "others")


if __name__ == "__main__":
    seven()
    dimensions()
    caps()
