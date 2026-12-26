"""Independent gap-to-rank and labeled slot checks for the two test families."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial, perm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-order-peak"))
from gaps import ordinary, split


def tables(m, widths, factor):
    # Work in unnormalized integer coefficients. Check compatibility at each
    # intersection separately, then invert to the ordinary rank weights.
    poly = {(m,): 1}
    yield {(): 1}
    for i, width in enumerate(widths, 1):
        slices = [split(poly, j, width) for j in range(1, i+1)]
        poly = {}
        for a in set().union(*slices):
            values = {s.get(a, 0) for j, s in enumerate(slices, 1) if a[j] < width}
            assert len(values) == 1
            poly[a] = values.pop()
        for sizes in product(range(width+1, m+1), repeat=i):
            if sum(sizes) > m-width+1:
                continue
            a = (m-sum(sizes),)+tuple(x-1 for x in sizes)
            assert a not in poly
            den = prod(map(factorial, a))*prod(sum(sizes[j:]) for j in range(i))
            coeff, rem = divmod(factorial(m), den)
            assert rem == 0
            value = coeff*factor(sizes)
            if value:
                poly[a] = value
        law = ordinary(poly)
        assert sum(law.values()) == comb(m, i)
        assert all(row[0] >= width-1 for row in law)
        yield law


def counts(m, laws):
    # Directly place the leaves at available ranks from the last center back.
    @cache
    def one_order(sizes):
        total = 0
        for row, weight in laws[len(sizes)].items():
            ways, used = 1, 0
            for rank, size in zip(row[::-1], sizes[::-1]):
                ways *= perm(max(m-1-rank-used, 0), size-1)
                used += size
            total += ways*weight
        return Q(total, perm(m, sum(sizes)))

    def both(sizes):
        # Coordinate 0 is the small center v and coordinate 1 is u.
        raw = ordered = Q(0)
        for p in permutations(range(len(sizes))):
            value = one_order(tuple(sizes[i] for i in p))
            raw += value
            if p.index(0) < p.index(1):
                ordered += value
        return raw, ordered

    def deficit(a, g, r):
        left = both((a, g))
        right = both((a, g, r))
        return tuple(x-r*y for x, y in zip(left, right))
    return deficit


def indicator(m, widths, sizes):
    return int(all(sum(x) <= m-widths[j-1]+1 for j in range(1, len(sizes)+1)
                   for x in combinations(sizes, j)))


def check(m, name):
    widths = (16, 8, 4)
    h, B = widths[0], widths[-1]+1

    def f(n):
        if n <= h:
            return 1
        if name == "signed" and n <= m-h+1:
            return (-1)**n*(n-h+1)
        return 0

    def factor(s):
        if name == "subsets":
            return indicator(m, widths, s)
        # Symmetric tensor supported on permutations of {5,6}^2 x {8,9}.
        x, y, z = sorted(s) if len(s) == 3 else (0, 0, 0)
        shift = 0
        if name == "signed" and 5 <= x <= y <= 6 and 8 <= z <= 9:
            shift = 37*(-1)**(x+y+z)
        return f(sum(s))+shift

    laws = tuple(tables(m, widths, factor))
    deficit = counts(m, laws)
    cases, negative = 0, 0
    for a in range(1, 9):
        unweighted = ordered = Q(0)
        for g in range(1, m-B-a+1):
            raw, pair = deficit(a, g, B)
            if min(a, g) < B:
                assert raw == pair == 0
            else:
                # Check (26) against the direct rank sums for each g.
                assert (g+a)*pair-a*raw == Q(f(g)-f(g+a), a)
                negative += raw < 0
            unweighted += a*g*raw
            ordered += (g+a)*pair-a*raw
            cases += 1
        assert ordered == int(a >= B)
        if name != "subsets":
            # At a=8 the total excluding g is already 13 > h/2.
            # The g=4 boundary is forgotten and must be excluded.
            expected = sum(f(j)-f(j+a+B) for j in range(B, m-B-a+1))
            assert unweighted == (expected if a >= B else 0)
            if a == 8:
                assert unweighted == (12 if name == "local" else 10)
        if a == B:
            print(m, name, "sum (5), sum (26), values at h", unweighted,
                  ordered, tuple(map(str, deficit(a, h, B))))
            if name == "subsets":
                assert unweighted == 0
                assert deficit(a, h, B) == (0, Q(1, a*(a+h)))
    assert (negative > 0) == (name == "signed")
    # Smaller internal final sets also vanish for the ordered product.
    for r in range(1, B):
        for g in (5, 13, 16, 19):
            assert deficit(B, g, r) == (0, 0)
            cases += 1
    print("rank cases, negative disjoint", cases, negative)


def assignments():
    # Given a,g and the eligible internal and external counts, average over
    # all labeled tail allocations and integrate x exactly. Compare (11),(27).
    total = 0
    q = Q(1, 7)
    for G, tail in product(range(1, 9), range(5)):
        for g in range(1, G+1):
            weight = first = second = tilted = Q(0)
            for roles in product(range(3), repeat=tail):
                v, u, none = (roles.count(i) for i in range(3))
                a = 5
                A, D = g-1+u, G-g+none
                base = comb(G-1, g-1)*q**v*(1-q)**(u+none)
                w = base*Q(factorial(A)*factorial(D), factorial(A+D+1))
                wx = w*Q(A+1, A+D+2)
                weight += w
                first += w*(a+v-tail*q)
                second += w*(g+u)-tail*(1-q)*wx
                tilted += 2*wx
            assert weight == Q(1, G)
            assert (first, second) == (weight*a, weight*g)
            assert tilted == Q(2*g, G*(G+1))
            total += 1
    print("integrated weight checks", total)


if __name__ == "__main__":
    assignments()
    for m, name in ((31, "local"), (31, "subsets"), (35, "signed")):
        check(m, name)
