"""Exact controls for levels.py. Toy parameter replacements are confined to tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial
from unittest.mock import patch

import levels as L
from encoding import control


def budget():
    for ell in range(8, 19):
        frequencies = Counter(L.level(ell, z) for z in range(1 << (ell-L.FIRST)))
        assert frequencies[L.FIRST] == 1
        total = 0
        for j, k in frequencies.items():
            assert k == (1 << (ell-j) if j > L.FIRST else 1)
            total += k*L.counts(ell, j)[0]
        expected = Q(total, 1 << (ell-L.FIRST))
        assert L.mean_cost(ell) == expected
        for inner, outer in ((1, 1), (3, 9), (1 << 1800, 1 << 1478)):
            need = L.bits(ell, inner, outer)
            space = need+2*ell
            assert L.choose(space, expected, inner, outer) == (ell, need)
            assert L.choose(space-1, expected, inner, outer) != (ell, need)
            assert L.choose(space, expected-1, inner, outer) != (ell, need)
    for r, h in ((1, 1), (4, 11)):
        with patch.object(L, "repetition", lambda ell: r), patch.object(L, "gap", lambda ell: h):
            for j in range(5):
                gaps = list(L.strides(8, j))
                assert L.counts(8, j) == (len(gaps), sum(max(z, 0) for z in gaps),
                                         sum(max(-z, 0) for z in gaps))


def payoff():
    def passes(num, den, K, k):
        # Exact inequality with the radical eliminated, expanded as a polynomial.
        z = min(Q(num, den), Q(2))
        t = k*(3+z)
        return 2*K >= t and 4*K*K-4*K*t+(1-z)*t*t >= 0

    for k in (16, 256, 4**18):
        for den in range(1, 40):
            for num in range(3*den+1):
                n = L.units(num, den, k)
                assert passes(num, den, k, n) and not passes(num, den, k, n+1)

    for row in product((0, 1, 9), repeat=8):
        exact = Counter(sum(pair) for pair in combinations(row, 2))
        assert exact == L.subsums(row)
    rows = [[0, 0, 1, 0, 9, 5, 1, 4], [0, 0, 1, 9], [9]]
    exact = [L.units(4*(x+y+z), 13, 4096)
             for x, y in combinations(rows[0], 2) for z in rows[1]]
    assert L.average_smaller(rows, 13, 4096) == Q(sum(exact), len(exact))
    # True scoring constants, synthetic homogeneous rows. The last group changes the result.
    ell = j = 9
    M, R = 4**ell, L.repetition(ell)
    den, K = M*R*R, M*M
    rows = [[0]*k for _, k in L.layout(j)]
    rows[-1][0] = 9*den
    y = L.threshold(ell, j, rows)
    assert y == 2*L.units(9, M, K) - L.units(0, 1, K) < L.units(0, 1, K)


def group_inputs():
    for a in (1, 4, 16, 64):
        r = 8
        n = r*a
        prior = [1, -1]*(r*((a-1)//3)//2)
        full = [1]*n
        blank = [1, -1]*(n//2)
        rest = full+full
        assert L.cluster(iter(prior+blank+rest), a, r) == 0
        assert L.cluster(iter(prior+full+rest), a, r) == min(n*n, 9*r*r*a)
        assert L.cluster(iter(prior+full+full+[-1]*n), a, r) == 0
        if a > 1:
            assert L.cluster(iter([1]*len(prior)+full+rest), a, r) == 0


def reduced_run():
    # Test the actual routing and stopping logic with tiny alphabets and just two levels.
    with patch.object(L, "FIRST", 0), patch.object(L, "repetition", lambda ell: 1), \
         patch.object(L, "gap", lambda ell: 1), patch.object(L, "base", lambda n: (2, 1)):
        need = L.bits(1, 2, 2)
        block = 1 << (4+need)
        total = 4*block+block//2
        with patch.object(L, "design", lambda u, cap: (total, (1, need))):
            for digit, uniform, adaptive in product((0, 1), repeat=3):
                j = L.level(1, digit)
                reference = list(L.addresses(2, 1, j, 1))
                assert len(reference) == L.counts(1, j)[0]
                for coin in range(16):
                    z = ((16+coin)*2+digit)+2*block
                    log = []

                    def source(u, x):
                        assert u == 2
                        log.append(x)
                        return int(not uniform and x == 1)

                    out = L.evaluate_rank(2, z, source, adaptive=adaptive)
                    assert out == int(not uniform and coin < 4)
                    assert log == (reference[:4] if uniform and adaptive else reference)
            assert L.evaluate_rank(2, total-1, None) == 0


def fallback():
    for u in range(2, 65):
        total, option = L.design(u)
        assert option is None and total > (1 << (u*u))*(u-1)
        assert L.vertices(u-1, 3) < L.vertices(u, 3)
    path = control["path"]
    for adaptive in (False, True):
        hits = 0
        for w in permutations(range(1, 8)):
            log = []

            def flip(u, x):
                assert u == 2
                log.append(x)
                return x == 1

            hits += L.evaluate(7, path(w), flip, adaptive=adaptive)
            assert len(log) in (0, 2)
        assert hits == 2 and factorial(7) == 5040
        assert L.evaluate(7, [(1, 2), (2, 1)], None, adaptive=adaptive) == 0
        assert L.evaluate(8, path(range(1, 9)), None, adaptive=adaptive) == 0


if __name__ == "__main__":
    budget()
    payoff()
    group_inputs()
    reduced_run()
    fallback()
    print("levels 8..18, 6561 rows, exact threshold bounds, pilots, two stopping modes,"
          " 5040 fallback orders each, sizes through 64")
