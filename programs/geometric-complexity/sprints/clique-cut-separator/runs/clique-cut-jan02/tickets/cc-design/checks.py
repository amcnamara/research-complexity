"""Exact finite checks for rows.md and library.md. Run with python3 -B."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random


def tight_basis(r, ell):
    """Independent tight masks over F_1009 give independence over the reals."""
    k = 3*r
    pairs = list(combinations(range(k), 2))
    S = set(range(ell))
    masks = [set(a) for a in combinations(range(k), r) if len(S.intersection(a)) in (1, 2)]
    Random(100*r+ell).shuffle(masks)
    # Coefficients of r(r-1) times homogeneous loss.
    normal = [2-r*((i in S)+(j in S))+r*(r-1)*(i in S and j in S) for i, j in pairs]
    assert min(normal) < 0 < max(normal) and all(normal)
    rows = {}
    basis = []
    for a in masks:
        row = [int(i in a and j in a) for i, j in pairs]
        assert sum(c*x for c, x in zip(normal, row)) == 0
        for i, value in enumerate(row):
            if not value:
                continue
            if i not in rows:
                inv = pow(value, -1, 1009)
                rows[i] = [v*inv % 1009 for v in row]
                basis.append(a)
                break
            old = rows[i]
            for j in range(i, len(row)):
                row[j] = (row[j] - old[j]*value) % 1009
        if len(rows) == len(pairs)-1:
            break
    assert len(basis) == len(pairs)-1
    return basis


def facet(r, ell, u, basis):
    k, d = 3*r, comb(3*r, 2)
    S, U = set(range(ell)), set(range(u))
    size = comb(k-u, ell-u)
    scale = 8*k*r*u*d*size
    dominant = [(set(x+y), scale) for x in combinations(range(u), 2)
                for y in combinations(range(ell, k), r-2)]
    # One actual box point with all independent directions present.
    law = dominant + [(a, size-(j % size)) for j, a in enumerate(basis)]
    total = sum(w for a, w in law)
    single = [sum(w for a, w in law if i in a) for i in range(k)]
    assert sum(single) == r*total
    deficit = 2*total-sum(single[:u])
    assert 0 <= deficit and 2*k*r*deficit < single[0]
    assert all(len(a & S) in (1, 2) for a, w in law)
    assert total+size < 2**(4*k)
    for i, j in combinations(range(k), 2):
        y = sum(w for a, w in law if i in a and j in a)
        offset = 1+(i*k+j) % size
        assert 0 < y == (y+offset)-offset
    # True conditioning on 0 as one safe witness at this box point.
    hit = [(a-{0}, w) for a, w in law if 0 in a]
    hm = Q(sum(w*len(a & U) for a, w in hit), single[0])
    assert 1-Q(1, 2*k) <= hm <= 1
    support = {i for a, w in hit if a & U for i in a-U}
    assert support.isdisjoint(S) and len(support) >= r-2
    marked = set(sorted(support)[:r-2])
    assert sum(marked.isdisjoint(z) for z in combinations(range(u, k), ell-u)) == (
        comb(k-u-(r-2), ell-u))
    if u == 2 and ell == 2*r-1:
        assert comb(k-u-(r-2), ell-u) == comb(2*r, 3)
        assert size >= 2**(r+1)


def full_support(r):
    k = 3*r
    within = Q(r-1, 3000*(3*r-1))
    across = Q(999, 9000)+within
    scale = 9000*(3*r-1)
    assert all((scale*w).denominator == 1 for w in (within, across))
    assert within >= Q(1, 12000)
    assert 2*within+(k-3)*across == Q(r-1, 3)
    f = 3*within
    gamma = 1-Q(41, 32)**2/Q(5, 3)
    assert gamma == Q(77, 5120)
    assert 1-Q(r//2, r)-f/gamma > Q(47, 100)
    # On this cut the row excess terminal really does fail.
    mu, eta = Q(1, k), Q(1, 2*(r-1))
    excess = sum(count*max(Q(0), p/(r*(r-1))-(1+eta)*mu**2)
                 for count, p in ((2, within), (k-3, across)))
    assert excess > mu/(16*r)


def main():
    count = 0
    for r in (4, 5, 6):
        for ell in range(r, 2*r):
            basis = tight_basis(r, ell)
            for u in sorted({2, r//2}):
                facet(r, ell, u, basis)
                count += 1
    print("Tight bases", sum((4, 5, 6)), "translated grid checks", count)
    for r in range(4, 257):
        full_support(r)
    print("Full-support examples and terminal margins", 253)


if __name__ == "__main__":
    main()
