"""Exact tests of weighted marginal correction, singular support and legal redraws."""
from fractions import Fraction as F
from itertools import product
from math import log2


def correction():
    # All signed 3 by 3 arrays with entries -1,0,1 and zero mass in
    # every cell of the two by two partition. Restricted rows can disagree.
    checked = sharp = 0
    groups = ((0, 1), (2,))
    subsets = [tuple(i for i in range(3) if (s >> i) & 1) for s in range(8)]
    for v in product((-1, 0, 1), repeat=9):
        def mass(a, b):
            return sum(v[3*i+j] for i in a for j in b)
        if any(mass(a, b) for a, b in product(groups, repeat=2)):
            continue
        cut = max(abs(mass(a, b)) for a, b in product(subsets, repeat=2))
        rows = sum(abs(mass((i,), b)) for i in range(3) for b in groups)
        cols = sum(abs(mass(a, (i,))) for i in range(3) for a in groups)
        assert max(rows, cols) <= 4*cut
        checked += 1
        sharp += max(rows, cols) == 4*cut > 0
    return checked, sharp


def rare():
    # A hidden diagonal supplies only the rare pair. Each branch observes X.
    p = F(1, 2**36)
    n = 32
    assert F(1, n) > 31 * F(1, n)**2
    pi = (1-p, p)
    lost = {(x, y): int(x == y == 1) for x,y in product(range(2), repeat=2)}
    assert max(lost.values()) == 1
    assert sum(pi[x]*pi[y]*v for (x,y), v in lost.items()) == p*p

    # Y reveals X half the time. The old index is private per site after
    # choosing a coarse cell. Tag b=1 sends X, b=0 sends no information.
    def entropy(rows):
        return -sum(float(v)*log2(v) for v in rows if v)
    for pi in ((F(1, 2), F(1, 2)), (F(31,32), F(1,32)), (1-p, p)):
        for w in (F(1,8), F(3,4), F(1)):
            posterior_entropy = 0
            for y, tag, msg in product(range(3), range(2), range(2)):
                weights = [pi[x] * F(int(y in (x, 2)), 2)
                           * (w if tag else 1-w) * int(msg == tag*x)
                           for x in range(2)]
                if sum(weights):
                    posterior_entropy += float(sum(weights))*entropy(
                        [v/sum(weights) for v in weights])
            price = entropy(pi)/2 - posterior_entropy
            assert abs(price - float(w)*entropy(pi)/2) < 1e-14

    # With two equiprobable observed tags, independent versus repeated draws.
    def overlap(table):
        return sum(min(F(1, 4), x) for x in table)
    assert overlap([F(1, 4)] * 4) == 1
    assert overlap([F(1, 2), 0, 0, F(1, 2)]) == F(1, 2)


def quantize():
    # Test the rounded left coefficients for a subprobability product mixture.
    target = (F(1,3), F(2,3))
    supply = [(1, 0), (F(1,2), F(1,2))]
    ties = misses = 0
    for a, b, c in product(range(9), repeat=3):
        exact = [F(a, 16), F(b, 32), F(c, 32)]
        rounded = [F(int(5*x), 5) for x in exact]
        def difference(v, j):
            return v[0]*target[j] - sum(v[i+1]*row[j]
                                        for i, row in enumerate(supply))
        lost = 0
        for j in range(2):
            z, q = difference(exact, j), difference(rounded, j)
            lost += max(z, 0) - (z if q > 0 else 0)
            ties += q == 0
            misses += (z > 0) != (q > 0)
        assert lost <= sum(x-y for x, y in zip(exact, rounded))
    return ties, misses


if __name__ == "__main__":
    print("Zero-cell residuals and tight cases", correction())
    rare()
    print("One-sided quantization ties and sign changes", quantize())
