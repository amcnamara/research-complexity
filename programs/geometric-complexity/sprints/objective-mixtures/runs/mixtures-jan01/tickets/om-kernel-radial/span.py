"""Exact arithmetic for two fixed moment configurations in span.md."""
from fractions import Fraction as F
from itertools import combinations


def plane():
    # Nine groups, six copies per point of the affine plane of order three.
    points = [(i, j) for i in range(3) for j in range(3)]
    lines = [{i for i, (x, y) in enumerate(points)
              if (x == b if m == 3 else (y-m*x) % 3 == b)}
             for m in range(4) for b in range(3)]
    assert len(lines) == 12 and all(len(a) == 3 for a in lines)
    masks = [{l for l in range(54) if l % 9 in a} for a in lines]
    r, k = 18, 54
    assert all(len(mask) == r for mask in masks)
    edges = list(combinations(range(k), 2))
    A = {(i, j): sum(i in mask and j in mask for mask in masks) for i, j in edges}
    assert all(w == (4 if i % 9 == j % 9 else 1) for (i, j), w in A.items())
    B = {(i, j): w + int({i, j} <= masks[0]) for (i, j), w in A.items()}
    assert min(B.values()) == 1 and max(B.values()) == 5
    ratio = 10**90
    total = 12*ratio + 13
    v = {e: w-1 for e, w in A.items()}
    u = {e: 3*(B[e]-1)-4*v[e] for e in edges}
    a1, a2 = F(3*ratio+4, total), F(3, total)
    t1, t2 = 1, -1
    assert max(map(abs, u.values())) == 3 and a1 > a2 * 10**80
    minimum = F(ratio+1, total)
    assert a1*t1/3+a2*t2/9 == minimum > 0
    for e in edges:
        w = F(A[e]*ratio + B[e], total)
        assert 3*(w-minimum)-a1*v[e] == a2*u[e]/3
        assert w == a1*(v[e]+t1)/3 + a2*(u[e]+t2)/9
    # Matrix entries after multiplication by the inverse uniform matrix.
    alpha = F(k-r, r-1)
    for digits, shift in [(v, t1), (u, t2)]:
        diag = [F(sum(val for e, val in digits.items() if l in e), r-1)
                for l in range(k)]
        def observed(i, j):
            m = diag[i] if i == j else digits[min(i, j), max(i, j)]
            return (m-r*diag[i]/(k+alpha))/alpha
        for i in range(k):
            for j in range(k):
                assert (observed(i, j) + shift*(i == j)
                        == observed(i % 9, 9+j % 9))
        for spare in range(18, k):
            # A duplicate row supplies the row-space witness. Columns with
            # the same label test the corner that was absent from the minor.
            assert observed(spare % 9, spare)-observed(spare, spare) == shift
    # The disjoint first block is (3 I + c J)/alpha and nonsingular.
    c = 1 - F(4*r, k+alpha)
    assert 3+9*c != 0
    return len(edges), 2*k*k, 2*(k-18)


def corner():
    # Three masks with a common four-label core. The pair array has a
    # missing pair. Work with Z in units that clear one positive scalar.
    masks = [{0, 1, 2, 3, i} for i in (4, 5, 6)]
    def Z(i, j):
        return sum((7*(j in a)-2) for a in masks if i in a)
    assert Z(0, 1)*Z(4, 5)-Z(0, 5)*Z(4, 1) != 0
    # In disjoint rows and columns, each side needs two of three distinct
    # variable labels for rank three, so order two is maximal.
    for j in (1, 5):
        assert Z(2, j) == Z(0, j)
        assert Z(6, j) == Z(4, j)
    good = Z(2, 2) - Z(0, 2)
    bad = Z(6, 6) - Z(4, 6)
    assert good == 0 and bad == 7
    return good, bad


if __name__ == "__main__":
    print("pairs, corrected entries, spare-label identities", plane())
    print("two residuals on the same law", corner())
