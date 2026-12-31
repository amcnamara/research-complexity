"""Exact linear and finite shadow checks for the common rescaling bound."""
from itertools import combinations_with_replacement as multisets
from itertools import product
from math import comb, prod

from sympy import Matrix, diag, eye, ones
from sympy.polys.matrices import DomainMatrix


def rank(a):
    return DomainMatrix.from_Matrix(a).rank()


def shadow(source, u):
    return sorted({tuple(sorted(m+(i,))) for i in range(u) for m in source})


def growth(u, d):
    return u*d - comb(d, 2) + (u-1)*max(d-u, 0)


def arithmetic():
    merges = cuts = 0
    for u in range(2, 57):
        for d in range(1, 2*u):
            for a in range(1, d):
                assert growth(u, a)+growth(u, d-a) >= growth(u, d)+max(0, d-u)
                merges += 1
        for k in range(1, u):
            d = 2*u-k
            assert growth(u, d) == u*u-comb(k, 2)
            if k*(k+1) < 2*u:
                assert growth(u, d)+(u-k) > u*u
                m = 1+u*comb(k, 2)
                assert u**3-m < u*growth(u, d)
                cuts += 1
    for u in range(3, 10):
        for degree in range(2, 6):
            row = list(multisets(range(u), degree))
            for d in range(1, 2*u):
                assert len(shadow(row[:d], u)) == growth(u, d)
            assert len(shadow(row[:2*u], u)) > u*u
    for l in (8, 27, 64):
        for m in range(1, l+1):
            for s in range(l+1):
                # Integer form of the convex lower estimate for missing all m labels.
                assert comb(l-s, m)*(l-m+1)**m >= comb(l, m)*max(l-m+1-s, 0)**m
    print("group mergers, codimension checks", merges, cuts)


def multiplier_dimension(y, p):
    # One scalar variable per request. Each coordinate times it must lie
    # in the column space of p. Count the intersection by the joined rank.
    n, u = y.shape
    a = Matrix.vstack(*(diag(*y[:, j]) for j in range(u)))
    b = diag(*([p]*u))
    assert rank(a) == n
    return n+rank(b)-rank(a.row_join(b))


def quadratic(u, k, alphabet):
    words = [x for x in product(range(alphabet), repeat=u) if any(x)]
    y = Matrix([[sum(x), *x[1:]] for x in words])
    d = 2*u-k
    source = list(multisets(range(u), 2))[:d]
    forms = shadow(source, u)
    assert len(forms) == growth(u, d)
    def values(monomials):
        return Matrix([[prod(y[i, j] for j in m) for m in monomials]
                       for i in range(y.rows)])
    q, p = values(source), values(forms)
    assert rank(q) == d and rank(p) == len(forms)
    # Multiplying all functions by the same nowhere-zero denominator clears it.
    for idx, m in enumerate(source):
        for j in range(u):
            at = forms.index(tuple(sorted(m+(j,))))
            assert p[:, at] == q[:, idx].multiply_elementwise(y[:, j])
    # Dense invertible transformations on the stored columns leave the span.
    assert rank(p * (eye(len(forms))+ones(len(forms)))) == len(forms)
    assert multiplier_dimension(y, p) == d
    assert multiplier_dimension(y, y) == 1
    print("u, k, sample words, multipliers, product rank", u, k, len(words), d, p.cols)


def sharp_grid_two():
    # Entire u=2 grid. The cubic basis has four scalar columns per output.
    u, k = 2, 16
    missed = [0]*4
    for x, y in product(range(k), repeat=2):
        v = [(x+y)**(3-j)*y**j for j in range(4)]
        assert v[0]-v[1] == x*(x+y)**2 and v[1] == y*(x+y)**2
        for i, c in enumerate(v):
            missed[i] += c == 0
    assert missed == [1, k, k, k]
    assert max(missed) <= (4*u-3)*k
    print("u=2 inactive counts", missed)


def blocks():
    for u in range(3, 12):
        h = u.bit_length()-1
        basis = {0}
        for i in range(0, u, h):
            basis.update(v << i for v in range(2**min(h, u-i)))
        good = [word for word in range(2**u)
                if all(word ^ (1 << j) in basis for j in range(u))]
        assert good == [0]


if __name__ == "__main__":
    arithmetic()
    sharp_grid_two()
    blocks()
    for data in ((2, 1, 6), (3, 1, 4), (4, 1, 3), (4, 2, 3)):
        quadratic(*data)
