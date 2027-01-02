"""Exact arithmetic for the sparse-row and signed-layer estimates in directions.md."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod


def signed(t):
    eta = F(1, 512)
    high = [2048*i*i for i in range(1, t+1)]
    w = {1: F(1, 2), 2: F(1, 2)}
    w.update({j: eta/j**3 for j in high})
    ell = {j: prod(F(i, i-j) for i in w if i != j) for j in w}
    assert all(abs(ell[j]) <= 4 for j in (1, 2))
    assert all(abs(ell[j])*j*j <= 16 for j in high)
    assert eta*sum(ell[j]**2/w[j] for j in w) <= F(3, 8)
    for d in range(t+2):
        assert sum(ell[j]*j**d for j in w) == int(d == 0)
    w[0] = -eta
    z = sum(w.values())
    assert 1-eta <= z <= 1
    assert sum(v*(F((j-1)*(j-2), 2)+F(1, 4096)) for j, v in w.items())/z <= -F(1, 1024)
    return t+2


def change(n, m, l):
    sets = list(map(frozenset, combinations(range(n), l)))
    subsets = list(map(frozenset, combinations(range(n), m)))
    families = [[row for row in subsets if sum(row) % 3 == a] for a in range(3)]
    checks = 0
    for family in families:
        freq = {s: F(sum(row <= s for row in family), comb(l, m)) for s in sets}
        assert sum(freq.values())/len(sets) == F(len(family), len(subsets))
        for s, v in freq.items():
            for i in s:
                for j in range(n):
                    if j not in s:
                        assert abs(v-freq[(s-{i}) | {j}]) <= F(m, l)
                        checks += 1
    return checks


if __name__ == '__main__':
    print("Interpolation moments", sum(signed(t) for t in (1, 2, 5, 8, 15, 32, 64)))
    print("Row density exchanges", sum(change(*s) for s in ((8, 2, 4), (10, 3, 5), (12, 4, 6))))
