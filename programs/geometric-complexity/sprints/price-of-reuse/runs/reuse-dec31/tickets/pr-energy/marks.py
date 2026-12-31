"""Finite checks for the two slack copies and same-stage payments."""
from fractions import Fraction as F
from itertools import combinations, product


def full_rank(a):
    b = [list(map(F, row)) for row in a]
    n = len(b)
    for j in range(n):
        p = next(i for i in range(j, n) if b[i][j])
        b[j], b[p] = b[p], b[j]
        for i in range(j+1, n):
            ratio = b[i][j] / b[j][j]
            b[i] = [v - ratio*u for u, v in zip(b[j], b[i], strict=True)]


def split(g, x, y):
    a = F(1, 4)
    if len(x) == 1 and y is not None:
        a += F(1 + (x[0] == g) + (x[0] == y), 6)
    return a, 1-a


def check_readouts(d, m):
    components = [(x, None) for size in (0, 1, 2) for x in combinations(range(d), size)]
    components += [(x, j) for size in (0, 1) for x in combinations(range(d), size)
                   for j in range(m)]
    all_signals = []
    for g in range(d):
        table = {(x, y): split(g, x, y) for x, y in components}
        av = [sum(pair[r] for pair in table.values())/len(table) for r in (0, 1)]
        assert sum(av) == 1 and min(av) >= F(1, 4)
        signals = []
        for r in (0, 1):
            mixed = [[(table[(i,), j][r] - table[(i,), None][r]
                       - table[(), j][r] + table[(), None][r])/av[r]
                      for j in range(m)] for i in range(d)]
            full_rank(mixed)
            signals.append(mixed)
        for i, j in product(range(d), range(m)):
            assert signals[0][i][j]*av[0] == F(1 + (i == g) + (i == j), 6)
            assert sum(signals[r][i][j]*av[r] for r in (0, 1)) == 0
        all_signals.append(signals[0])
    for j in range(m):
        full_rank([[all_signals[g][i][j] for g in range(d)] for i in range(d)])
    return d*m*d


def check_crosses(d):
    count = 0
    for a in range(1 << d):
        cols = [v for v in range(1 << d) if v != a]
        prices = [1, 3, 22, 67]
        for v, w in product(cols, repeat=2):
            for p, q in product(prices, repeat=2):
                av, aw = (a ^ v).bit_count(), (a ^ w).bit_count()
                # Width M=8, completed segment endpoints, scaled cost omitted.
                aa, ab = 4*p*av, 4*p*aw
                ba, bb = 4*q*av, 4*q*aw
                assert aa*bb == ab*ba and min(aa, bb) >= 4
                # Arbitrary nonnegative perturbation within 1/4 of the box gap.
                assert 25*ab*ba >= 16*(aa+p)*(bb+q)
                count += 1
    return count


if __name__ == "__main__":
    print("normalized mixed pairs", sum(check_readouts(d, d+1) for d in range(2, 9)))
    print("same-stage crosses", check_crosses(5))
