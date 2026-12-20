"""Rational finite controls, with common powers of ten suppressed."""
from itertools import product
from fractions import Fraction as F

A = (((5, 1), (1, 4)), ((1, 3), (3, 2)))
I = ((1, 0), (0, 1))


def mul(x, y):
    return tuple(tuple(sum(a*b for a, b in zip(row, col)) for col in zip(*y)) for row in x)


def det(x):
    return x[0][0]*x[1][1]-x[0][1]*x[1][0]


def inverse(x):
    (a, b), (c, d) = x
    return tuple(tuple(F(u, det(x)) for u in row) for row in ((d, -b), (-c, a)))


def words(n):
    for word in product((0, 1), repeat=n):
        c = I
        for b in word:
            c = mul(A[b], c)
        yield c


if __name__ == "__main__":
    R = mul(A[0], inverse(A[1]))
    assert R[0][0]+R[1][1] == F(-8, 7) and det(R) == F(-19, 7)
    rows = tuple(mul(((1, 1),), a)[0] for a in A)
    assert rows == ((6, 5), (4, 5)) and det(rows)
    for i in range(101):
        t = F(i, 100)
        p = ((t,), (1-t,))
        y = [mul(a, p) for a in A]
        assert y[0][0][0]*y[1][1][0]-y[0][1][0]*y[1][0][0] == -10+26*t-2*t*t
        assert sum(col[0][0] for col in y) == 4+2*t
    negative = 0
    for n in range(6):
        for c in words(n):
            g = mul(mul(c, R), inverse(c))
            assert mul(g, mul(c, A[1])) == mul(c, A[0])
            x = mul(c, ((1,), (1,)))
            for j in range(100):
                if min(a[0] for a in mul(rows, x)) < 0:
                    negative += 1
                    break
                x = mul(g, x)
    assert negative == 63
    print("101 prefix checks, 63 conjugacies with negative continuation")
