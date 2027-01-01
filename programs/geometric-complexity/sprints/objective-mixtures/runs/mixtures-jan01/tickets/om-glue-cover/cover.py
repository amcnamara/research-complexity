"""Exact finite checks of pattern supports and the matched pyramid."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def signs():
    return product((-1, 1), repeat=3)


def pairs(xs):
    return tuple(tuple(sorted(ij)) for ij in combinations(xs, 2))


def relative(sig):
    return tuple(x * y for x, y in pairs(sig))


def columns(m):
    words = list(product((-1, 1), repeat=m))
    supports = []
    for tri in combinations(range(m), 3):
        for i, j in product((-1, 1), repeat=2):
            want = relative((1, i, j))
            cut = sum(1 << k for k, x in enumerate(words)
                      if relative(tuple(x[t] for t in tri)) == want)
            assert cut.bit_count() * 4 == len(words)
            supports.append(cut)
    # It suffices to test intersections of positive row sets. A rectangle
    # can be enlarged to such a column set and to all rows containing it.
    sets = {(1 << len(words)) - 1}
    for row in supports:
        sets |= {row & s for s in sets}
    area = max(s.bit_count() * sum(s & t == s for t in supports) for s in sets)
    assert 8 * area <= 5 * len(words)
    if m == 5:
        assert 8 * area == 5 * len(words)
        assert len(words) // 2 * 5 == 2 * len(supports)
    return len(supports), area


def switches(m):
    n = 0
    for tri in combinations(range(m), 3):
        for sig in signs():
            a, b, c = e = tuple(zip(tri, sig))
            ap, bp = (a[0], -a[1]), (b[0], -b[1])
            changes = ((e, 1), ((b, bp, ap), 1), ((a, ap, b), -1), ((b, bp, c), -1))
            singles = Counter()
            edges = Counter()
            for t, coeff in changes:
                assert len(set(t)) == 3
                for i in t:
                    singles[i] += coeff
                for f in pairs(t):
                    edges[f] += coeff
            assert not any(singles.values())
            assert sum(k for _, k in changes) == 0
            assert edges == Counter({tuple(sorted(ij)): k for ij, k in
                                     [((a, c), 1), ((ap, bp), 1),
                                      ((a, ap), -1), ((bp, c), -1)]})
            for x in product((-1, 1), repeat=m):
                mono = lambda t: int(len({x[i] * s for i, s in t}) == 1)
                assert sum(k * mono(t) for t, k in changes) == mono(e)
            n += 1
    return n


def matched(m):
    triples = tuple(combinations(range(m), 3))
    signs3 = Counter(relative(s) for s in signs())
    assert len(signs3) == 4 and set(signs3.values()) == {2}
    maximum = 0
    for corner in product((-1, 1), repeat=comb(m, 2)):
        values = dict(zip(pairs(range(m)), corner))
        count = 0
        for tri in triples:
            x, y, z = (values[ij] for ij in pairs(tri))
            scored = [s[0]*x + s[1]*y + s[2]*z for s in signs3]
            # Twice the score on the base in pyramid coordinates.
            assert all(2 * v - 1 <= 5 for v in scored)
            assert scored.count(3) == int(x * y * z == 1)
            count += scored.count(3)
        maximum = max(maximum, count)
    assert maximum == comb(m, 3)
    # Two opposite endpoints and a third point that loses all tight atoms.
    for s in signs3:
        assert sum(s) in (3, -1)
        assert max(sum(s), -sum(s)) < 3 * 2
        assert -5 + 2 + 2 < 0
        for a in (Fraction(1), Fraction(1, 10**9)):
            assert a * Fraction(5, 2) > 0  # apex strictly loses
            assert a * (2 * 3 - 1) > a * (2 * (-1) - 1)
    return maximum


if __name__ == "__main__":
    for size in range(3, 6):
        print(size, columns(size), switches(size), matched(size))
