"""Finite checks for the two counting-cost restrictions. No floating point."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def counts():
    # All multilinear corners with at most 80 selected coordinates.
    tested = tight = 0
    for one in range(81):
        for fair in range(81-one):
            mu = 2*one + fair  # singletons in halves
            pairs = 4*comb(one, 2)+2*one*fair+comb(fair, 2)
            g = 4-2*mu+pairs  # in quarters
            d = comb(fair, 2)
            assert 0 <= d <= 3*g
            tight += 0 < d == 3*g
            for high in range(fair+1):
                h = one+high
                low = fair-high
                s = comb(low, 2)
                if h == 0:
                    assert g >= 1
                    R = 4+s
                elif h == 1:
                    R = 2*high+s
                elif h == 2:
                    R = int(high == 2)+s+2*low
                else:
                    R = 4+pairs
                assert 0 <= g <= R <= 33*g
                tested += 1
    return tested, tight


def endpoint():
    # First three labels have 1 or 2 hits equiprobably. Compare with fair bits.
    for r in range(3, 121):
        n = 3*r-3
        filler = F(2*r-3, 2*n)
        for counts_j in [(0, 1, 1, 0), (1, 3, 3, 1)]:
            probabilities = [F(v, sum(counts_j)) for v in counts_j]

            def mean(fn):
                return sum(w*fn(j) for j, w in enumerate(probabilities))

            core = mean(lambda j: j*(j-1))/6
            cross = mean(lambda j: j*(r-j))/(3*n)
            rest = mean(lambda j: (r-j)*(r-j-1))/(n*(n-1))
            assert core >= cross >= rest
            assert abs(cross-filler/2) <= filler/6
            if r == 3 and counts_j[0] == 0:
                assert rest/filler**2 - 1 == -F(7, 15)
            else:
                assert abs(rest-filler**2) <= filler**2/3
            assert abs(core-F(1, 4)) <= F(1, 12)
            assert 1-F(3, 2)+3*core == (0 if counts_j[0] == 0 else F(1, 4))
    return 118


def masks():
    # Quadratic family, two copies per choice. The sets below are zero-based.
    tested = 0
    for r in range(4, 17):
        n = (2*r+4)//4
        common = set(range(4*n, 4*n+r-4))
        family = [common | {2*i, 2*i+1, 2*n+2*j, 2*n+2*j+1}
                  for i, j in product(range(n), repeat=2)]
        for bit in range(3*r):
            assert sum(bit in a for a in family) not in (1, len(family)-1)
        assert all(len(a-b) >= 2 for a, b in combinations(family, 2))
        edges = {ij for a in family for ij in combinations(sorted(a), 2)}
        for a in family:
            u, v = min(a), min(i for i in a if i >= 2*n)
            neighbors = {i for i in range(3*r) if all(
                tuple(sorted((i, j))) in edges for j in (u, v) if i != j)}
            assert a == neighbors
            tested += 1
    return tested


def off_contact():
    # Every assignment of edge scores 0,1,2,3 on four labels, one order by
    # symmetry. The 6 ranks are written in decreasing order of reward.
    edges = tuple(combinations(range(4), 2))
    triangles = [[edges.index(ij) for ij in combinations(a, 2)]
                 for a in combinations(range(4), 3)]
    errors = total = contacts = 0
    for values in product(range(4), repeat=6):
        deficit = sum((6-i)*(t-v) for i, (t, v) in
                      enumerate(zip(sorted(values, reverse=True), values)))
        for e in range(6):
            choices = [triangle for triangle in triangles if e in triangle]
            active = [a for a in choices if all(values[i] for i in a)]
            if len(active) == 1:
                total += 1
                contacts += deficit == 0
                # Bound every tie breaking in the proposed column choice.
                for b in choices:
                    if max(b) == min(map(max, choices)) and b != active[0]:
                        assert deficit >= min(values[i] for i in active[0]) > 0
                        errors += 1
    return total, contacts, errors


if __name__ == "__main__":
    print("corners and sharp cases", counts())
    print("endpoint sizes", endpoint())
    print("masks with a private pair", masks())
    print("forced choices, contacts, charged errors", off_contact())
