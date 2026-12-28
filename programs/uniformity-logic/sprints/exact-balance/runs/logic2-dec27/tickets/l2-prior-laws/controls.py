"""Additional checks for the source comparison. Standard library, assertions enabled."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod


def falling(t, k):
    return prod(t-j for j in range(k))


def psd(m, r):
    """Exact Gram check on all squarefree monomials through degree m-1."""
    bits = range(2*m)
    rows = [frozenset(sub) for j in range(m) for sub in combinations(bits, j)]
    moment = [Q(falling(r, t), falling(2*m, t)) for t in range(2*m-1)]
    matrix = [[moment[len(i | j)] for j in rows] for i in rows]
    rank = 0
    for i, row in enumerate(matrix):
        assert row[i] >= 0
        if row[i] == 0:
            assert not any(row[i:])
            continue
        rank += 1
        for j in range(i+1, len(rows)):
            ratio = matrix[j][i]/row[i]
            for h in range(i+1, len(rows)):
                matrix[j][h] -= ratio*row[h]
    return len(rows), rank


def fractional(m, offset):
    nblocks = 2*m
    r = m+offset

    def mass(d, a):
        return Q(falling(r, a)*falling(nblocks-r, d-a), falling(nblocks, d))

    assert mass(0, 0) == 1
    for d in range(m+1):
        for a in range(d+1):
            w = mass(d, a)
            assert w > 0 and a <= m and d-a <= m
            if d < m:
                assert w == mass(d+1, a) + mass(d+1, a+1)
            if d <= m-2:
                remaining = nblocks-d
                mean = remaining*mass(d+1, a+1)/w
                second = mean + remaining*(remaining-1)*mass(d+2, a+2)/w
                ey = a + mean
                ey2 = a*a + 2*a*mean + second
                assert ey == r and ey2 == r*r
                ez = 4*(ey-m)
                ep = 64*(ey2-2*m*ey+m*m) - 2*ez
                assert (ez, ep) == ((Q(1, 2), 0) if offset == Q(1, 8)
                                    else (Q(1, 4), -Q(1, 4)))
    if m <= 4:
        print("m", m, "offset", offset, "Gram dimension and rank", psd(m, r))


def cyclic_bands(side, b):
    # Each row occurs in an interval after the boundary rows are retained.
    rows = set(range(side))
    seam = {i for i in rows if i < b or i >= side-b}
    bags = []
    for i in range(side):
        local = {(i+j) % side for j in range(-b, b+1)}
        bags.append(local | seam)
        assert len(bags[-1]) <= min(side, 4*b+1)
    for j in rows:
        hits = [i for i in rows if j in bags[i]]
        assert len(hits) == max(hits)-min(hits)+1
    assert 2*(4*b+1)*(2*side+1) + 100*(side+1)+3 <= 200*(b+3)*side


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    for size in [3, 4, 6, 12, 24]:
        for shift in [Q(1, 8), Q(1, 16)]:
            fractional(size, shift)
    # Check the side arithmetic and interval budgets, without constructing histories.
    for s in range(1, 201):
        assert (s >= 9 and s % 3 == 0) == any(3*t+6 == s for t in range(1, 67))
        for radius in [1, 2, 5, 20, 100]:
            cyclic_bands(s, radius)
    print("Fractional moments, arithmetic and cyclic band checks passed.")
