"""Finite exact checks of the two-edge entropy and face-chain calculations."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, prod

from penalty import matchings


def xlogx_product(counts):
    return prod(c**c for c in counts)


def cost_test(n, family):
    """Compare integer powers after exponentiating both sides of (16)."""
    count = len(family)
    assert count
    h = n // 2
    first = Counter(e for m in family for e in m)
    pairs = Counter(p for m in family for p in permutations(m, 2))
    assert all(sum(c for e, c in first.items() if v in e) == count for v in range(n))
    assert all(set(e).isdisjoint(f) for e, f in pairs)
    assert first == Counter({e: sum(c for (a, _), c in pairs.items() if a == e) // (h-1)
                             for e in first})
    total = count*h
    both = total*(h-1)
    disjoint = sum(a*b for e, a in first.items() for f, b in first.items()
                   if set(e).isdisjoint(f))
    assert disjoint == total**2 - 4*total**2//n + sum(c*c for c in first.values())
    # exp(total * first cost), exp(both * second conditional cost)
    a = Fraction(comb(n, 2)**total * xlogx_product(first.values()), total**total)
    b = Fraction(comb(n-2, 2)**both * xlogx_product(pairs.values()),
                 xlogx_product((h-1)*c for c in first.values()))
    assert a >= 1 and b >= 1
    assert b**n >= a**((h-1)*(n-8))


def choices(free):
    for u in combinations(free, 3):
        outside = sorted(set(free)-set(u))
        internal = frozenset(combinations(u, 2))
        for i in u:
            for j in outside:
                fixed = frozenset((tuple(v for v in u if v != i), tuple(sorted((i, j)))))
                yield internal, fixed, tuple(v for v in outside if v != j)


def chain_test():
    """Two lexicographic blocks, using signed prices with a base of ten."""
    v = tuple(range(8))
    all_m = list(matchings(v))
    ends = Counter()
    checks = 0
    for u, f, free in choices(v):
        one = [m for m in all_m if f <= m]
        assert all(len(m & u) == 1 for m in one)
        assert len(one) == 3
        for v2, f2, free2 in choices(free):
            assert not free2
            final = f | f2
            ends[final] += 1
            score = lambda m: 1000*len(m & u) + 100*len(m & f) + 10*len(m & v2) + len(m & f2)
            assert final in one
            assert score(final) == 1212
            assert all(score(m) < 1212 for m in one if m != final)
            # Compare the known winners of the first face to every earlier loser.
            assert all(1000*len(m & u) + 100*len(m & f) <= 1100
                       for m in all_m if not f <= m)
            # Simultaneous ties and duplicate preactivations are allowed.
            rows = (u, f, v2, f2)
            for e, g in (((0, 1), (1, 3)), ((2, 4), (3, 7)), ((5, 7), (0, 6))):
                z = 0
                events = 0
                for row in rows:
                    old = z
                    z = 10*z + (e in row) - (g in row)
                    events += (not old and z != 0)
                    assert old == 0 or old*z > 0
                assert events <= 1
            checks += 1
    assert set(ends) == set(all_m)
    assert len(set(ends.values())) == 1
    return checks, len(ends), next(iter(ends.values()))


def main():
    cols = list(matchings(tuple(range(10))))
    tests = [cols, cols[:1], cols[:17], cols[3::11], cols[::2],
             [m for m in cols if (2, 9) in m],
             [m for m in cols if (2, 9) not in m],
             [m for m in cols if sum(i*j for i, j in m) % 5 == 2]]
    for family in tests:
        cost_test(10, family)
    print(f"K10 entropy checks on {len(tests)} families")
    total, size, multiplicity = chain_test()
    print(f"K8: {total} paths, {size} terminal matchings, {multiplicity} occurrences each")


if __name__ == "__main__":
    main()
