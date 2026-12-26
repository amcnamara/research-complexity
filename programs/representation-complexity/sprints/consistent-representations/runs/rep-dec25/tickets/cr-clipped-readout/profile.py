"""High precision checks for the single-coordinate rotation splitting."""
from decimal import Decimal as D, getcontext
from functools import lru_cache
from itertools import product

getcontext().prec = 194
ZERO, ONE = D(0), D(1)


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col))
                       for col in zip(*b)) for row in a)


def rot(t):
    # Rotation sending e1 to e1 cos(t) + e2 sin(t).
    c = u = ONE
    s = v = t
    for i in range(2, 500, 2):
        u *= -t*t/(i*(i-1))
        v *= -t*t/(i*(i+1))
        c += u
        s += v
        if max(abs(u), abs(v)) < D("1e-197"):
            break
    return ((c, -s, ZERO), (s, c, ZERO), (ZERO, ZERO, ONE))


def tilt(v, sign):
    w = sign*(ONE-v*v).sqrt()
    return ((ONE, ZERO, ZERO), (ZERO, v, -w), (ZERO, w, v))


@lru_cache(None)
def jump(k):
    j = 2*k+1
    a = 1 / (2 - D(2)**(ONE/j))
    b = 1-2*a
    assert abs(2*a**j+b**j) < D("1e-187")
    return a, b


def compose(k, t, v):
    if k == 1:
        a = mul(mul(tilt(v, 1), rot(t/4)), tilt(v, -1))
        b = mul(mul(tilt(v, -1), rot(t/2)), tilt(v, 1))
    else:
        x, y = jump(k-1)
        a = compose(k-1, x*t, v)
        b = compose(k-1, y*t, v)
    return mul(mul(a, b), a)


def error(a, b):
    return max(abs(u-v) for x, y in zip(a, b) for u, v in zip(x, y))


def test():
    # Test b/20 without the large floor in the asymptotic horizon.
    b = 400
    alpha = D(2)**(-(9*b//200))
    price = D(2)**b
    count = 32*9*3**10
    assert count == 17006112 < 20000000
    print("slots", count)
    factors = [(D(x)/16, D(y)/16) for x, y in product((-13, 10), (-6, 11))]
    total = rot(ZERO)
    angle = ZERO
    terms = []
    for u, v in factors:
        a = compose(11, u*alpha, v)
        terms.append(a)
        err = price*error(a, rot(alpha*u*v))
        assert err < D("1e-8")
    for _ in range(8):
        for a, (u, v) in zip(terms, factors):
            total = mul(a, total)
            angle += alpha*u*v
    print("scaled 32-pair error", "%.5g" % float(price*error(total, rot(angle))))
    assert price*error(total, rot(angle)) < D("1e-6")
    for k in (1, 2, 4, 7, 11):
        u, v = factors[0]
        t = u / 256
        e = [error(compose(k, t/vs, v), rot(t*v/vs)) for vs in (1, 2)]
        ratio = e[0]/e[1]
        target = D(2)**(2*k+1)
        print("order", 2*k, "ratio / predicted", "%.8f" % float(ratio/target))
        assert abs(ratio/target-1) < D("0.01")


if __name__ == "__main__":
    test()
