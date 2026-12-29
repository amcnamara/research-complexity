"""Small exact checks for the two kinds of sign support in sample.md."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def thinning():
    count = 0
    for j in range(1, 11):
        for old in range(12):
            for theta in [Q(1, 2), Q(1, 4), Q(1, 8)]:
                expected = sum(comb(j, h)*(1+theta)**(old+h)
                               for h in range(j+1))/2**j
                assert expected == (1+theta)**old*(1+theta/2)**j
                for a in range(j+1):
                    small = sum(comb(j, h)*theta**h for h in range(a+1))
                    assert small*(1+theta)**old <= 2**a*expected
                    count += 1
    return count


def chaos():
    # Four new marks, two old words and all singleton/pair supports.
    # On each two-mark layer the active list then has five entries.
    ysets = list(combinations(range(4), 2))
    tags = [(), ()] + [(i,) for i in range(4)] + ysets
    count = 0
    for degree in range(1, 7):
        values = []
        for y in ysets:
            active = [i for i, t in enumerate(tags) if set(t) <= set(y)]
            row = {}
            for indices in product(active, repeat=degree):
                support = tuple(i for i in active if indices.count(i) % 2)
                row[support] = row.get(support, 0)+1
            for r in range(1, len(active)+1):
                whole = [s for s in row if len(s) == r]
                if not whole:
                    continue
                assert len({row[x] for x in whole}) == 1
                for cutoff in (0, 1):
                    small = sum(len(set().union(*(tags[i] for i in x))) <= cutoff
                                for x in whole)
                    single = sum(len(tags[i]) <= cutoff for i in active)
                    assert small*len(active) <= single*len(whole)
                    count += 1
            values.append(row)

        # Every nonconstant sign support has a fixed set of required marks.
        for s in set().union(*(set(row) for row in values)) - {()}:
            req = set().union(*(tags[i] for i in s))
            coeff = [row.get(s, 0) for row in values]
            assert all(not c or req <= set(y) for c, y in zip(coeff, ysets))
            for v in [(1,)*6, (1, -4, 1, 8, 0, 3), (0, 0, 0, 1, 0, 0)]:
                w = [x*y for x, y in zip(v, coeff)]
                assert sum(w)**2 * 2**len(req) <= len(ysets)*sum(u*u for u in w)
                count += 1
    return count


def grouped():
    count = 0
    for m, b in product(range(2, 6), (2, 3)):
        for j in range(1, m+1):
            # Degrees are measured on distinct groups.
            for a in range(m+1):
                included = comb(m-a, j-a)*b**(j-a) if j >= a else 0
                assert included*b**a <= comb(m, j)*b**j
                count += 1
    return count


def gram_diagonal():
    # Transitivity of the degree-one projection computed over rationals.
    count = 0
    for n in range(2, 8):
        for j in range(1, n):
            layer = list(combinations(range(n), j))
            basis = []
            for i in range(n):
                v = [Q(i in y) for y in layer]
                for u in basis:
                    a = sum(x*y for x, y in zip(v, u))/sum(x*x for x in u)
                    v = [x-a*y for x, y in zip(v, u)]
                if any(v):
                    basis.append(v)
            for pos in range(len(layer)):
                diag = sum(u[pos]**2/sum(x*x for x in u) for u in basis)
                assert diag*len(layer) == len(basis) == n
                count += 1
    return count


if __name__ == "__main__":
    print("thinning", thinning())
    print("support and covariance", chaos())
    print("grouped", grouped())
    print("projection diagonal", gram_diagonal())
