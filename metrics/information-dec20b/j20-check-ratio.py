"""Stress the signed ratio action directly on integer two-test tables."""
from itertools import product

ZERO = (5, 1, 1, 4)
ONE = (1, 3, 3, 2)
ROWS = (6, 5, 4, 5)
R7 = (-7, 14, 10, -1)
I = (1, 0, 0, 1)


def mul(m, n):
    a,b,c,d = m
    e,f,g,h = n
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def apply(m, u, v):
    a,b,c,d = m
    return a*u+b*v, c*u+d*v


def det(m):
    a,b,c,d = m
    return a*d-b*c


def check(prefix, child, suffix, prior):
    u,v = prior
    a,c = apply(mul(ONE, ZERO), u, v)
    b,d = apply(mul(ZERO, ONE), u, v)
    assert a*d-b*c == -32*u*u-120*u*v-44*v*v <= -32*(u+v)**2
    left = mul(mul(ROWS,suffix),child)
    right = mul(ONE, mul(prefix, (a,b,c,d)))
    t0 = mul(left, right)
    assert min(t0) > 0 and det(t0)
    previous = t0
    for j in range(1,101):
        right = mul(R7, right)
        table = mul(left, right)
        assert det(table) == (-133)**j*det(t0)
        if j > 1:
            assert table == tuple(133*x-8*y for x,y in zip(older,previous))
        if min(table) < 0:
            return j
        older, previous = previous, table
    raise AssertionError("expected finite contradiction for these controls")


if __name__ == "__main__":
    assert mul(R7, ONE) == tuple(7*x for x in ZERO)
    words = [I]
    for _ in range(3):
        words = [I]+[mul(m,w) for m in (ZERO,ONE) for w in words]
    priors = [(0,1),(1,0),(1,1),(2,3),(3,2)]
    hits = [check(*args) for args in product(words,words,words,priors)]
    print("controls",len(hits),"first negative range",min(hits),max(hits))
