"""Finite controls on list matching, common scripts, charge overlap and rates."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

from probes import Body
from replay import Row, bits


def check_interval(rows, query):
    lo, hi = 0, len(rows)
    for j, symbol in enumerate(query):
        matches = [i for i in range(lo, hi) if rows[i][j] == symbol]
        lo, hi = (matches[0], matches[-1]+1) if matches else (0, 0)
        assert list(range(lo, hi)) == [
            i for i, v in enumerate(rows) if v[:j+1] == query[:j+1]]
    return lo < hi


def sparse():
    counts = Counter()
    # All Boolean predicates on strings of length three, with both polarities.
    # Also check the first late cut selected by a fixed K on exact tiny MCSP.
    cube = list(product(range(2), repeat=3))
    for code in range(1 << len(cube)):
        answers = bits(code, len(cube))
        for label in (0, 1):
            rows = [v for v, ans in zip(cube, answers) if ans == label]
            for word, ans in zip(cube, answers):
                assert check_interval(rows, word) == (ans == label)
                counts["cube"] += 1
    row = Row(3, 3, 1)
    for k in (1, 2, 4):
        for word in product(range(2), repeat=8):
            for i in range(5, 9):
                tails = list(product(range(2), repeat=8-i))
                yes = [v for v in tails if word[:i]+v in row.yes]
                no = [v for v in tails if v not in yes]
                if min(len(yes), len(no)) <= k:
                    color = len(yes) <= k
                    rows = yes if color else no
                    assert check_interval(rows, word[i:]) == ((word in row.yes) == color)
                    counts["YES" if color else "NO"] += 1
                    break
            else:
                raise AssertionError("No trigger")
    assert counts["YES"] and counts["NO"]
    print("Interval checks", dict(counts))


def scripts():
    # Common script accepts exactly its listed YES inputs. Use every two-entry
    # script for six sites, weighted by the multiplicities of a finite source.
    universe = range(6)
    menus = list(combinations(universe, 2))
    probes = list(combinations(universe, 2))
    weights = [i*i+1 for i in range(len(probes))]
    hits = [sum(w for pair, w in zip(probes, weights) if set(pair) <= set(menu))
            for menu in menus]
    assert sum(hits) == sum(weights)
    assert max(hits)*len(menus) >= sum(weights)
    for probe in probes:
        assert any(set(probe) <= set(menu) for menu in menus)
    assert not any(all(set(p) <= set(menu) for p in probes) for menu in menus)
    print("Two-positive probes", len(probes), "global script impossible")
    # One unit paid at each actual alternative. Individually maximizing each
    # diagonal charge before adding overcounts by the number of alternatives.
    for k in (2, 7, 64):
        costs = [[int(i == j) for j in range(k)] for i in range(k)]
        assert sum(map(max, costs)) == k
        assert max(map(sum, zip(*costs))) == 1


def two_levels():
    # Low fields x,y are fixed. Varying the lowest j high bits translates
    # the resulting j-bit projection by exactly those bits.
    count = 0
    for f, p, j, r in ((3, 11, 2, 7), (3, 13, 2, 7), (4, 19, 3, 11)):
        outer, inner = Body(f, p, b""), Body(j, r, b"")
        a, q = 1 << f, 1 << j
        for x, y in product(range(a), range(q)):
            def ordinate(u):
                v = outer.pair(u*a+x)[1]
                return inner.pair(v*q+y)[1]

            for z in range(32):
                shift = ordinate(z*q)
                for s in range(q):
                    assert ordinate(z*q+s) == shift ^ s
                    count += 1
    print("Two-level translations", count)


def scales():
    for d in (1, 2, 3, 11, 1000, 10**6):
        mu = Fraction(1, 200*d)
        assert 0 < mu < Fraction(1, 8)
        assert d*mu < Fraction(1, 100)
        assert mu/2 < d*mu and mu <= d*mu
        assert Fraction(1, 2)+d*mu < 1
    assert 2*Fraction(1, 200) == Fraction(1, 100)
    for n in (12000, 65536, 10**6):
        for s in (256*n*(n-1).bit_length(), n*n):
            assert s <= n*n and (Fraction(s, n))**2 <= s
    print("Fixed-degree and historical comparisons passed")


if __name__ == "__main__":
    sparse()
    scripts()
    two_levels()
    scales()
