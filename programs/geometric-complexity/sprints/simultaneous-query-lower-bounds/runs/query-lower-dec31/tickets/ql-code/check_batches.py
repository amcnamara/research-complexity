"""Finite checks of the local interpolation, hit counts and entropy estimates."""
from itertools import combinations
from math import comb

from sympy import Matrix, eye, kronecker_product, zeros
from sympy.polys.matrices import DomainMatrix


def rank(a):
    return DomainMatrix.from_Matrix(a).rank()


def seven():
    # Complements of the seven lines on the nonzero binary triples,
    # used only as a small set system. All lifts and ranks are rational.
    labels = set(range(8))
    requests = list(range(7))
    supports = [{i for i in range(1, 8) if ((a+1) & i).bit_count() % 2}
                for a in requests]
    assert all(len(s) == 4 for s in supports)
    c = zeros(8, 14)
    for a in requests:
        for i in supports[a]:
            c[i, 2*a] = 1
            c[i, 2*a+1] = i
    b = kronecker_product(Matrix([[1, a] for a in requests]).T, eye(2))
    # Each pair with any two label images pinned has full rank on the rest.
    minors = hits = 0
    for i, j in combinations(requests, 2):
        assert len(supports[i] | supports[j]) == 6
        ab = [2*i, 2*i+1, 2*j, 2*j+1]
        for x in combinations(labels, 2):
            assert rank(c[sorted(labels-set(x)), ab]) == 4
            minors += 1
    for j in (1, 2):
        w = 2*j-1
        for x in combinations(labels, w):
            assert sum(len(s-set(x)) <= 2-j for s in supports) <= 1
            hits += 1
    rc, rb, joined = rank(c), rank(b), rank(c.col_join(b))
    assert joined > rc
    print("pairs after erasure, samples, ranks C/B/stack", minors, hits, (rc, rb, joined))


def counts():
    # Exact sampling count in both orders. The final inequality is the
    # integer version of the designated-subset probability estimate.
    count = 0
    for u in range(2, 9):
        l = u**3
        for h in range(u, u*u):
            for j in range(1, u+1):
                w = h*j-1
                for s in (u, 2*u, 5*u):
                    b = s-u+j
                    if s > l or w < b:
                        continue
                    assert comb(l-b, w-b)*comb(l, b) == comb(l, w)*comb(w, b)
                    assert comb(w, b)*l**b >= comb(l, b)*(w-b+1)**b
                    count += 1
    print("sampling parameters", count)


def bounds():
    # The simple 5u comparison has union probability below exp(-ub)
    # since e^2 < 16. For the stronger condition use exact powers at a
    # tractable finite scale with h=u and s=8u.
    u, s = 1024, 8192
    assert s == 8*u
    for b in range(1, u):
        # Raise to 1/(ub), round 4/b upwards and bound e by 3.
        # This is a stronger check than negativity of the exponent.
        assert u**(4+(4+b-1)//b)*3*u**2*(b+8)**8 < b*(u**2)**8
    print("finite anchored probability bounds", u-1)


if __name__ == "__main__":
    seven()
    counts()
    bounds()
