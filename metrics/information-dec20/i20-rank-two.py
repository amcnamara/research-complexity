"""Exact controls on the stationary Hankel example, scaled by 64."""

from fractions import Fraction as F
from itertools import product

I = range(3)
BASIS = tuple(tuple(F(i == j) for i in I) for j in I)
ONE = (F(1), F(0), F(1))
OMEGA = (F(1, 2), F(0), F(1, 2))


def state(t, sign=1):
    return F(t), F(sign), F(1)/t


def effect(t, sign=-1):
    return F(1)/t, F(sign), F(t)


def pair(x, y):
    return x[0]*y[0]+2*x[1]*y[1]+x[2]*y[2]


def scale(a, x):
    return tuple(a*y for y in x)


def positive(x):
    return min(x[0], x[2], x[0]*x[2]-x[1]*x[1]) >= 0


def op(label, v):
    name, s = label
    x, y, z = v
    if name == "R":
        return scale((x+z)/2, state(1, s))
    if name == "P":
        return scale(pair(v, effect(1, s)), OMEGA)
    if name == "T":
        a = x/4+z
        return 4*a, s*5*y/4, a/4
    if name == "rest":
        return (32*(x+z)-F(89, 4)*x-10*z, F(0),
                32*(x+z)-F(17, 8)*x-F(83, 4)*z)
    t = {"I": F(1), "D": F(8), "B": F(1, 8)}[name]
    return t*x, s*y, z/t


def adj(label, v):
    x, y, z = (pair(v, op(label, e)) for e in BASIS)
    return x, y/2, z


def run(v, word):
    for label in word:
        v = op(label, v)
    return v


def controls():
    labels = list(product("IRPDTB", (1, -1))) + [("rest", 0)]
    for v in BASIS:
        assert tuple(map(sum, zip(*(op(l, v) for l in labels)))) == scale(64*(v[0]+v[2]), OMEGA)
        for w in BASIS:
            assert all(pair(w, op(l, v)) == pair(adj(l, w), v) for l in labels)
    for m, sign in product(range(-10, 11), (1, -1)):
        t = F(8)**m
        for base in (1, 4):
            assert all(positive(op(l, state(t*base, sign))) for l in labels)
        for base in (1, 2):
            assert all(positive(adj(l, effect(t*base, sign))) for l in labels)
    print("13 maps, 117 adjoint checks, 2184 PSD images")


def windows(m):
    identity, up, down = ("I", 1), ("D", 1), ("B", 1)
    grid = range(m+1)
    for i, j in product(grid, repeat=2):
        prefix = [("R", 1)] + [up]*i + [identity]*(m-i)
        suffix = [down]*j + [identity]*(m-j) + [("P", -1)]
        assert run(OMEGA, prefix) == scale(F(1, 2), state(8**i))
        e = ONE
        for label in reversed(suffix):
            e = adj(label, e)
        assert e == effect(8**j)
        middle = [down]*i + [("T", 1)] + [up]*j + [identity]*(2*m-i-j)
        assert len(prefix+middle+suffix) == 4*m+3
        assert pair(run(state(2*8**i), middle), effect(4*8**j)) == F(-1, 2)
        for h, k in product(grid, repeat=2):
            assert pair(run(state(8**h), middle), effect(8**k)) >= 0
    print((m+1)**4, "actual pairings,", (m+1)**2, "negative extensions")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    controls()
    windows(6)
