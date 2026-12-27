"""Finite slice witnesses, marginal products and rational constant checks."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial


def five():
    # Three directions in the order-three plane, and one isolated label.
    points = list(product(range(3), repeat=2))
    sets = []
    for direction in (0, 0, 1, 1, 2):
        parts = [{p for p, (x, y) in enumerate(points)
                  if (x, y, (x+y) % 3)[direction] == value} for value in range(3)]
        parts.append({9})
        assert set.union(*parts) == set(range(10)) and sum(map(len, parts)) == 10
        sets.append(parts)
    assert max(len(set.union(*word)) for word in product(*sets)) == 9
    print("five axes, 10 labels,", 4**5, "words")


def exp_bounds(x):
    assert 0 < x < 1
    lo = sum(x**j/factorial(j) for j in range(13))
    return lo, lo + 2*x**13/factorial(13)


def constants():
    count = 7
    for _ in range(4, 40):
        count = (4*count+2)//3
    assert count == 266995
    D = count*F(3, 4)**40
    # Compare D to the two proposed upper bounds, with outward rounding.
    for tau, radius in [(F(1), F(219, 1000)), (F(1, 10), F(1, 1000))]:
        upper = exp_bounds(1-tau/8)[1]*(1+3*radius*(exp_bounds(tau/6)[1]-1))
        assert upper < D
        print("tau, radius, upper, target", tau, radius, float(upper), float(D))
    # No iteration of rounding alone reaches e. Bound the remaining geometric tail.
    assert D+3*F(3, 4)**40 < F(27, 10)


def pair():
    for A, B in product(combinations(range(8), 6), repeat=2):
        hits = sum(i in A and j in B for i, j in permutations(range(8), 2))
        assert hits == 30+len(set(A)-set(B))
    print("pair counts passed")


def twelve():
    stages = [8]
    while len(stages) <= 7:
        stages.append((16*stages[-1]+12)//13)
    assert stages == [8, 10, 13, 16, 20, 25, 31, 39]
    assert 16 < F(4, 3)**12 < 32
    edges = [set(e) for start, stop in [(0, 5), (5, 10), (10, 16)]
             for e in combinations(range(start, stop), 2)]
    assert len(edges) == 35
    assert all(any(pair <= set(S) for pair in edges) for S in combinations(range(16), 4))
    print("twelve-axis restriction, stages and four-sets", stages, 1820)


if __name__ == "__main__":
    five()
    constants()
    pair()
    twelve()
