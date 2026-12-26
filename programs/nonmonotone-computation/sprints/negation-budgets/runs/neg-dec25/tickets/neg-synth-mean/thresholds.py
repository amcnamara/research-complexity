"""Exact checks for the fair-coin comparison. No sampling or circuit search."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil


def check_levels(j):
    gamma = F(1, 3)
    r = 2**j
    n = 2*r - 1
    width = F(j, 3*(r-1))
    base = j * gamma
    middle = base + width / 2
    end = base + width
    high = base + 3 * width / 2
    scale = 16*r

    def up(p):
        return F(ceil(scale*p), scale)

    # Theorem 71A, sufficiency. A conservative rational bound for 2^-n
    # keeps the checks small even when n itself exceeds machine word size.
    p = up(gamma + width / (4*j))
    assert n >= j+5
    failure = F(1, 32*r)
    assert j*p <= middle and p * (1 - 2*failure) >= gamma
    assert gamma - middle * F(r-1, j*r) == F(1, 6*r)
    # Theorem 47 and Corollary 48, no collapse assumption.
    p0 = gamma * F(r, r-1)
    p1 = up(p0)
    assert j*p0 == end and p0*(1-F(1, r)) == gamma
    assert j*p1 <= high and p1*(1-F(1, r)) >= gamma
    assert middle < end < j*p1
    # Maximal falls for the two parities on n bits.
    assert n//2 == r-1 and (n+1)//2 == r
    # Check slopes below and above the NOT budget on the saturated example.
    for q in range(j+5):
        gap = q*(r-1) - j*min(2**q-1, r-1)
        assert gap >= 0 and (gap == 0) == (q in (0, j))
    return p, p1


def check_small():
    # One-bit complementation. A draw can be correct at both endpoints
    # only at positive cost. This forces precisely 1/3 active mass.
    for bits in range(25):
        count = 2**bits
        assert (count + 2)//3 > count//3
    # For weight 2 versus weight 1 on three bits, these are all the
    # nonconstant monotone tests with no more than one binary gate.
    gaps = []
    for size in (1, 2):
        for chosen in combinations(range(3), size):
            for op in (all, any):
                def accepts(w):
                    return sum(op(i in x for i in chosen) for x in combinations(range(3), w))
                gaps.append(F(accepts(2)-accepts(1), 3))
    assert set(gaps) == {F(1, 3)}
    return len(gaps)


if __name__ == "__main__":
    print("One-gate test cases", check_small())
    table = [check_levels(j) for j in range(2, 129)]
    print("First rounded probabilities", *table[0])
    print("Uniform allowance checks", len(table))
