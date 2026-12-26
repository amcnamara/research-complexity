"""Expand the functional certificate into actual literal cubes and sum on all boards."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb


def subsets(values):
    for size in range(len(values)+1):
        yield from combinations(values, size)


def expand(n, surplus):
    m = n + surplus
    rows = [[1 << (i*n+j) for j in range(n)] for i in range(m)]
    cols = list(zip(*rows))
    # Each source term is (positive mask, negative mask, sign).
    terms = [(0, sum(row), 1) for row in rows]
    for lines, sign in ((cols, 1), (rows, -1)):
        for line in lines:
            for i, k in combinations(range(len(line)), 2):
                terms.append((line[i] | line[k], sum(line[:i]), sign))
    assert len(terms) == m + n*comb(m, 2) + m*comb(n, 2)
    coeff = defaultdict(Fraction)
    for holes in subsets(cols):
        zero = sum(map(sum, holes))
        k = len(holes)
        factor = Fraction((-1)**k, surplus*comb(k+surplus, k))
        for pos, neg, sign in terms:
            if pos & zero == 0:
                coeff[pos, neg | zero] += sign * factor
    mass = sum(map(abs, coeff.values()))
    assert mass <= len(terms) * sum(
        Fraction(comb(n, k), surplus*comb(k+surplus, k)) for k in range(n+1))
    # Sum only on satisfying completions, with no promise on the board.
    table = [Fraction(0)] * (1 << (n*m))
    for (pos, neg), value in coeff.items():
        assert pos & neg == 0
        assert (any(neg & sum(row) == sum(row) for row in rows)
                or any((pos & sum(line)).bit_count() >= 2 for line in rows + cols))
        free = (len(table)-1) ^ (pos | neg)
        subset = free
        while True:
            table[pos | subset] += value
            if not subset:
                break
            subset = (subset-1) & free
    assert all(value == 1 for value in table)
    print(f"m={m} n={n} boards={len(table)} mass={mass}")


if __name__ == "__main__":
    for holes in range(1, 4):
        for extra in (1, 2):
            expand(holes, extra)
