"""Check finite subset averaging on a dense layer and the sparse perturbation."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def average_test():
    # A law on 5-subsets of 15 labels. Only label 14 has marginal below 1/4.
    masks = [(frozenset((a+i) % 14 for i in range(5)), F(999, 14000)) for a in range(14)]
    masks.append((frozenset((0, 1, 2, 3, 14)), F(1, 1000)))
    assert sum(p for _, p in masks) == 1
    c, t = F(1, 4), 12
    heavy = {i for i in range(15) if sum(p for A, p in masks if i in A) >= c}
    assert heavy == set(range(14))
    count = 0
    for m in range(t, 16):
        total = F(0)
        for small in combinations(range(m), t):
            s = set(small)
            singles = pairs = F(0)
            for A, p in masks:
                j = len(s & (A | {14}))
                singles += p*j
                pairs += p*comb(j, 2)
            assert pairs >= singles >= 3
            value = F(comb(m, 2), comb(t, 2))*pairs-F(m, t)*singles
            assert value >= 0
            total += value
            count += 1
        truth = F(0)
        for A, p in masks:
            j = len(set(range(m)) & (A | {14}))
            truth += p*(comb(j, 2)-j)
        assert total == comb(m, t)*truth
    return count


def sparse_test():
    count = 0
    for r in range(3, 8):
        base = set(range(r))
        sets = [set(j+r for j, b in enumerate(x) if b) for x in product((0, 1), repeat=r)]
        eps = F(1, 10**50)
        for I in sets:
            A = I | set(range(2*r, 3*r-len(I)))
            assert len(A) == r and not base & A
            for J in sets:
                V = {0} | J
                value = (1-eps)*g(len(base & V)) + eps*g(len(A & V))
                assert value == eps*g(len(I & J))
                count += 1
    return count


if __name__ == "__main__":
    print("sample terms", average_test(), "vanishing-scale entries", sparse_test())
