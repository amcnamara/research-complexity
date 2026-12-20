"""All constants checked using rationals, without enumerating giant words."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import ceil


def between(predicate, low, high):
    # Predicate returns -1 to raise the lower bound, +1 to lower the upper.
    for _ in range(4096):
        mid = (low+high)/2
        sign = predicate(mid)
        if not sign:
            return mid
        if sign < 0:
            low = mid
        else:
            high = mid
    raise AssertionError("bisection")


def construction(m):
    t = F(1, 10**6*m**4)
    lam = [F(1, 5*(m-1))]*(m-1)+[F(4, 5)]
    a = [t**(m-1-i) for i in range(m)]
    a = [v/sum(a) for v in a]
    D = sum(x/y for x, y in zip(lam, a))
    b = [x/(y*D) for x, y in zip(lam, a)]
    assert sum(a) == sum(b) == sum(lam) == 1

    def test(u):
        p = u*(1-u)/D
        z = u*u+2*p-F(3, 5)
        return -1 if z <= 0 else 1 if z >= t*p/4 else 0

    u = between(test, F(7, 10), F(4, 5))
    p = u*(1-u)/D
    z = u*u+2*p-F(3, 5)
    h = between(lambda x: -1 if x*(1-x) <= p-z/2 else
                1 if x*(1-x) >= p else 0, F(0), F(1, 10))
    A, B = [u*x for x in a], [(1-u)*y for y in b]
    assert 0 < h <= 5*m*t and h*(1-h) < p <= 2*h
    assert z < h*t and F(3, 5) < u*u+2*h*(1-h)
    assert all(x*y == p*w for x, y, w in zip(A, B, lam))
    J = sum(A[i]*B[j] for i in range(m) for j in range(i+1, m))
    assert J <= 2*p*t <= 4*h*t
    assert lam[-1]*(1-h)**2 >= u*u
    assert all(w*h*(1-h) <= x*y for x, y, w in zip(A, B, lam))
    # Choose an integer with elementary log and power bounds.
    L = int(1/t)*(ceil(1/(h*t)).bit_length() + (2*m).bit_length()+5)
    assert L > 8*m and L*t >= (2*m).bit_length()+2
    assert t*L >= ceil(1/(h*t)).bit_length()
    d = [F(i, 4*m) for i in range(m)]
    c = [x+(1-x)/h for x in d]
    lengths = [int(L*v) for v in d+c[::-1]]
    assert all(x < y for x, y in zip(lengths, lengths[1:]))
    assert all((1-h)*int(L*x)+h*int(L*y) <= L for x, y in zip(d, c))
    # Explicit deficit bounds before the simplified constants.
    charge = 5*m*(h+8*t+2*J/h+z/h+3*t)
    assert charge <= 100*m*m*t
    assert 2*p*min(lam) > z+2*J+4*h*h+8*h*charge+3*h*t
    print("m", m, "L", L, "longest length digits", len(str(lengths[-1])))
    return t, h, d, c


def distributions(m):
    t, h, d, c = construction(m)
    n = 4
    vectors = [[F(s.count(i), n) for i in range(m)]
               for s in combinations_with_replacement(range(m), n)]
    count = 0
    for x in vectors:
        for y in vectors:
            a = sum(u*v for u, v in zip(x, d))
            b = sum(u*v for u, v in zip(y, c))
            H = (1+2*t-a)/(b-a)
            P = sum(x[i]*y[j] for j in range(m) for i in range(j))
            Q = sum(x[i]*y[j] for j in range(m) for i in range(j+1, m))
            score = 2*H-H*H-2*H*(1-H)*P
            assert score <= 2*h-h*h+8*h*t-h*(P+Q)/(5*m)
            mode = y.index(max(y))
            assert sum(x[i]*y[i] for i in range(m) if i != mode) <= P+Q
            count += 1
    print("Grid comparisons", count)


if __name__ == "__main__":
    for k in (2, 3, 4):
        distributions(k)
    for k in (8, 16):
        construction(k)
