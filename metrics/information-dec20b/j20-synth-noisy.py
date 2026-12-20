"""Exact arithmetic checks on noisy count laws. No reconstruction of visible words."""
from fractions import Fraction as F
from math import comb


def binom(n, p):
    return [comb(n, i)*p**i*(1-p)**(n-i) for i in range(n+1)]


def through(n, q):
    # Columns of the count channel. Signed q implements the inverse.
    cols = []
    for k in range(n+1):
        v = [F(0)]*(n+1)
        for i, x in enumerate(binom(k, 1-q)):
            for j, y in enumerate(binom(n-k, q)):
                v[i+j] += x*y
        cols.append(v)
    return cols


def apply(cols, w):
    return [sum(x*p for x, p in zip(row, w)) for row in zip(*cols)]


def inverses():
    checks = 0
    for n in range(1, 11):
        for q in (F(0), F(1, 4), F(49, 100), F(9, 10)):
            cols = through(n, q)
            inv = through(n, -q/(1-2*q))
            for j, col in enumerate(inv):
                assert apply(cols, col) == [int(k == j) for k in range(n+1)]
                assert sum(map(abs, col)) == abs(1-2*q)**(-n)
                checks += 1
    return checks


def chi(w, null):
    return sum((u-v)**2/v for u, v in zip(w, null))


def delete(n=40, h=3, deg=3):
    p = F(1, 4)
    u = binom(n, p)
    tilt = [F(h*(k % h == 0)-1, 2) for k in range(n+1)]
    # Projection onto the symmetric biased product polynomials by degree.
    def row(j):
        return [sum(comb(k, a)*comb(n-k, j-a)*(1-p)**a*(-p)**(j-a)
                    for a in range(j+1)) for k in range(n+1)]

    def inner(x, y):
        return sum(a*b*c for a, b, c in zip(x, y, u))

    g = tilt[:]
    for j in range(deg+1):
        v = row(j)
        c = inner(g, v)/inner(v, v)
        g = [x-c*y for x, y in zip(g, v)]
    assert all(inner(g, row(j)) == 0 for j in range(deg+1))
    w = [x*(1+y) for x, y in zip(u, g)]
    assert min(w) > 0 and sum(w) == 1
    assert sum(w[::h])-sum(u[::h]) > F(3, 10)
    a = F(3, 4)
    b = 1-2*p
    alt = [x*(1+a*(-1)**j)/(1+a*b**n) for j, x in enumerate(u)]
    for q in (F(0), F(1, 16), F(1, 4), F(49, 100), F(1, 2), F(3, 4)):
        v = q+(1-2*q)*p
        cols = through(n, q)
        null = binom(n, v)
        assert apply(cols, u) == null
        t = (1-2*q)**2*p*(1-p)/(v*(1-v))
        assert chi(apply(cols, w), null) <= inner(g, g)*t**(deg+1)
        z = 1-4*p*(1-p)*q*(1-q)/(v*(1-v))
        assert chi(apply(cols, alt), null) == a*a*(z**n-b**(2*n))/(1+a*b**n)**2
    return max(abs(a-b) for a, b in zip(g, tilt))


def packets():
    # Exact mean law over independently drawn representatives within each packet.
    u = binom(31, F(1, 4))
    for h in (2, 3, 5, 8):
        masses = [sum(u[i:i+h]) for i in range(0, len(u), h)]
        collision = sum(v*v for v in masses)
        assert collision <= max(masses) <= h*max(u)
        joint = [[(p*q if i//h != j//h else p*masses[i//h]*(i == j))
                  for j, q in enumerate(u)] for i, p in enumerate(u)]
        assert [sum(row) for row in joint] == u
        assert sum(sum(row) for row in joint) == 1
        assert sum(abs(joint[i][j]-p*q) for i, p in enumerate(u)
                   for j, q in enumerate(u))/2 <= collision
    return 4


if __name__ == "__main__":
    print("inverted columns", inverses(), "packet laws", packets())
    print("max low-degree correction", float(delete()))
