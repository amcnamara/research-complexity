"""Finite checks of the volume proof on actual tight mixtures and scalar sums."""
from fractions import Fraction
from itertools import combinations, product
from math import prod, factorial


def determinant(matrix):
    """Integer determinant by fraction-free elimination."""
    a = [list(r) for r in matrix]
    sign = last = 1
    n = len(a)
    for i in range(n-1):
        if not a[i][i]:
            j = next(j for j in range(i+1, n) if a[j][i])
            a[i], a[j] = a[j], a[i]
            sign *= -1
        p = a[i][i]
        for j in range(i+1, n):
            for k in range(i+1, n):
                value = a[j][k]*p-a[j][i]*a[i][k]
                a[j][k], rem = divmod(value, last)
                assert not rem
        last = p
    return sign*a[-1][-1]


def volume_fixture():
    # Four genuine masks on the j=1 part of the face with disjoint pair supports.
    masks = [{0, 2, 3}, {1, 4, 5}, {0, 6, 7}, {1, 2, 8}]
    V = {0, 1}
    edges = list(combinations(range(9), 2))
    d = len(edges)
    b = [2-3*((i in V)+(j in V))+6*(i in V and j in V) for i, j in edges]
    assert all(b)
    C = 32*d*2048 + 2
    pure = [[int(i in a and j in a) for i, j in edges] for a in masks]
    q = [2, 3, 7, 5]
    v = [[t*u for u in x] for t, x in zip(q, pure)]
    assert all(sum(x*y for x, y in zip(b, u)) == 0 for u in v)
    weights = [Fraction(1)]
    for t in q[:-1]:
        weights.append(weights[-1]/(2*C*t))
    w = [sum(c*col for c, col in zip(weights, x))/sum(weights) for x in zip(*pure)]
    assert sum(w) == 3
    R = w
    scales = []
    for t, u in zip(q, v):
        a = max(map(abs, R))
        scales.append(a)
        R = [t*z-a*x for z, x in zip(R, u)]
        assert a > 0 and C*max(map(abs, R)) < a
        assert sum(x*y for x, y in zip(b, R)) == 0
    assert not any(R)

    # Every choice among tied pivots works. Check all prefixes at one
    # fixed omitted nonpivot and vary the omission in a further fixture.
    cases = 0
    choices = [[j for j, bit in enumerate(row) if bit] for row in pure]
    for pivots in product(*choices):
        assert len(set(pivots)) == len(pivots)
        for h in range(1, 5):
            dropped = next(j for j in range(d) if not any(u[j] for u in pure))
            cases += verify(d, w, v, scales, q, pivots, h, dropped)
    pivots = tuple(row[-1] for row in choices)
    for dropped in set(range(d))-set(pivots):
        cases += verify(d, w, v, scales, q, pivots, 4, dropped)
    print(cases, "integer Jacobians from four tight masks, including tied pivots")


def verify(d, w, v, scales, q, pivots, h, dropped):
    keep = [i for i in range(d) if i != dropped]
    rows = {i: [int(j == i) for j in keep] for i in keep}
    fixed = []
    for i in range(h):
        pivot = rows.pop(pivots[i])
        assert sum(x*w[j] for x, j in zip(pivot, keep)) == scales[i]
        fixed.append(pivot)
        for j, row in rows.items():
            rows[j] = [q[i]*x-v[i][j]*y for x, y in zip(row, pivot)]
    Q = prod(q[i]**(d-2-i) for i in range(h))
    assert abs(determinant(fixed+list(rows.values()))) == Q
    return 1


def exponents():
    for d in (36, 66, 105, 153, 210):
        C = 32*d*65536+2
        m = d-2
        S = [sum(d-2-i for i in range(h)) for h in range(1, m+1)]
        assert sum(S)*6 == m*(m+1)*(2*m+1)
        assert all(sum(range(h))+(d-1-h)*h == s for h, s in enumerate(S, 1))
        q = [1+i % 5 for i in range(m)]
        assert prod(q[i]**(m-i) for i in range(m)) == prod(prod(q[:i]) for i in range(1, m+1))
        # A larger integer upper bound on 1+ln C^{d^2} for exact checking.
        J = 1+d*d*C.bit_length()
        B = 2*d*factorial(d-1)*C*(4*d)**d*J**d
        bits = ((C//3).bit_length()-1)*sum(S)-m*B.bit_length()
        bits -= (2*factorial(d-1)*C*2**d).bit_length()
        assert bits > 0
        print("d", d, "certified bits at the indicated C", bits)
    for h in range(1, 6):
        for bound in (1, 3, 9, 13):
            count = sum(prod(row) <= bound for row in product(range(1, bound+1), repeat=h))
            harmonic = sum(Fraction(1, i) for i in range(1, bound+1))
            assert count <= bound*harmonic**(h-1)
    print("20 product-count inequalities")


if __name__ == "__main__":
    volume_fixture()
    exponents()
