"""Exact two-broadcast experiment. Run with python3.13 -B."""
from fractions import Fraction as F
from itertools import product


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def mul(r, a):
    return tuple(r * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def outer(a):
    x, y = a
    return (x*x, x*y, x*y, y*y)


def step(p, direction):
    # Reference masses 1/3 and 2/3. Each row is positive and the
    # likelihood ratios are at most 3/2 < exp(1/2).
    v = (mul(F(1, 5), direction), mul(F(-1, 10), direction))
    q = (F(1, 3), F(2, 3))
    assert add(mul(q[0], v[0]), mul(q[1], v[1])) == (0, 0)
    r = [1 + dot(p, row) for row in v]
    w = [r[i] * q[i] for i in range(2)]
    assert sum(w) == 1
    z = list(map(outer, v))
    mu = add(mul(w[0], z[0]), mul(w[1], z[1]))
    gram = add(mul(q[0], z[0]), mul(q[1], z[1]))
    return w, r, z, mu, gram


def run(p, g):
    paths = {}
    first = {}
    second = cross = selected = mass = F(0)
    for y in product(range(2), repeat=4):
        # Only two public bits. The two middle users see the same first bit.
        a = y[0]
        b = a ^ y[1] ^ y[2]
        channels = [(1, 0), (1-a, a), (a, 1), (1-b, 1 if a else -1)]
        prob = F(1)
        gs = hess = dev = (F(0),) * 4
        for obs, chan in zip(y, channels, strict=True):
            w, r, z, mu, gram = step(p, chan)
            prob *= w[obs]
            gs = add(gs, mul(F(1, 4), gram))
            hess = add(hess, mul(1/(4*r[obs]**2), z[obs]))
            dev = add(dev, mul(F(1, 4), add(z[obs], mul(-1, mu))))
        assert paths.setdefault((a, b), gs) == gs
        # Use the adjugate of I+G. The direction's omitted scale cancels.
        t, u, _, v = add(gs, (1, 0, 0, 1))
        e = ((v*g[0] - u*g[1]), (t*g[1] - u*g[0]))
        aa = outer(e)
        norm = dot(aa, add(gs, (1, 0, 0, 1)))
        lhs, err = dot(aa, hess)/norm, dot(aa, dev)/norm
        assert lhs <= 8 + 4*err
        mass += prob
        first[a, b] = first.get((a, b), 0) + prob * dev[0]
        selected += prob * err
        second += prob * dot(dev, dev)
        cross += prob * lhs
    assert mass == 1 and len(paths) == 4
    assert sum(first.values()) == 0 and any(first.values())
    assert second <= F(2**2, 4) and cross <= 8 + 4*selected
    return selected


if __name__ == "__main__":
    drifts = [run((F(i, 6), F(j, 6)), (F(a, 16), F(b, 16)))
              for i in range(7) for j in range(7-i)
              for a, b in product(range(2, 5), repeat=2)]
    assert any(drifts)
    print(len(drifts), "cases,", 16*len(drifts), "transcripts,",
          sum(x != 0 for x in drifts), "nonzero selected drifts")
    print("first selected drift", drifts[0])
