"""Finite counts for controls.md. Run with Python 3, without optimization."""
from itertools import combinations, product
from fractions import Fraction as F
from math import comb


def pairs(h):
    groups = h*h
    blocks = h//2
    choices = list(product(range(h), repeat=blocks))
    cases = []
    for digits in choices:
        subset = set()
        table = []
        for j, i in enumerate(digits):
            left = 2*(j*h+i)
            subset.update([left, left+1])
            table.extend([1]*(2*i) + [0, 1] + [0]*(2*(h-i-1)))
        assert len(subset) == h and len(table) == groups
        cases.append((digits, subset, table))
    for (a, sa, ta), (b, sb, tb) in combinations(cases, 2):
        j = next(j for j in range(blocks) if a[j] != b[j])
        i1, i2 = 2*(j*h+a[j]), 2*(j*h+b[j])+1
        assert a[j] < b[j]
        assert i1 in sa and i2 in sb
        assert ta[i1] == ta[i2] == 0 and tb[i1] == tb[i2] == 1
    return comb(len(cases), 2)


def cuts(n, H):
    unit = F(1, comb(n-2, n//2-1))
    colors = range(n)
    c = F(4*(n-1), n)
    groups = range(H)
    sets = [set(cut) for cut in combinations(colors, n//2)]
    assert len(sets)*unit == c
    count = 0
    for x in colors:
        for v in colors:
            assert unit*sum(x in a and v not in a for a in sets) == (x != v)
            assert unit*sum(v not in a for a in sets) == c/2 <= 2
            count += 1
    for u, v in combinations(groups, 2):
        assert 2*len(sets)*unit == 2*c > 2  # two extended groups
        for i in groups:
            for x in colors:
                full = int(i == u) + int(i == v)
                optimal = unit*sum(x in cut for cut in sets)*full
                assert full == (i in (u, v))
                assert optimal == c/2*full
                assert optimal >= full
                count += 1
    return count


def deficit(n):
    # Half-unit weights on one pair. A pure term is given its largest
    # possible singleton area. Mixed terms have both projection sizes.
    pure = [(i, 0, i*(n-i)) for i in range(1, n+1)]
    terms = pure + [(0, i, e) for i, _, e in pure]
    terms += [(i, j, 0) for i in range(1, n+1) for j in range(1, n+1)]
    terms += [(0, 0, 0)]  # padding
    from itertools import combinations_with_replacement
    count = 0
    for family in combinations_with_replacement(terms, 4):
        if any(sum(t[i] for t in family) < 2*n for i in (0, 1)):
            continue
        mixed = sum(a*b > 0 for a, b, _ in family)
        single = [(max(a, b), e) for a, b, e in family if (a == 0) != (b == 0)]
        assert sum(n-a for a, _ in single) <= n*mixed
        assert sum(n*n-4*e for a, e in single) >= (4-6*mixed)*n*n
        count += 1
    return count


def parameters():
    for h in range(4, 42, 2):
        H = h*h
        t = h**3
        n = 2**H
        w = F(4*(n-1)*(t*h+H), n)
        assert w < w+H <= 2*w
        assert (1+(H-1).bit_length())**4 <= w**3
        assert (1+(comb(H, h)-1).bit_length())**4 <= w**3
        assert comb(H-1, h-1) <= n
        assert (2*t)**4 < w**3 < (4*t)**4


if __name__ == "__main__":
    parameters()
    print("parameter sets", 19)
    print("pair conflicts", sum(pairs(h) for h in (4, 6)))
    print("exclusion and pair answers", sum(cuts(n, 8) for n in (4, 6, 8)))
    print("averaged load tests", sum(deficit(n) for n in (2, 4, 6)))
