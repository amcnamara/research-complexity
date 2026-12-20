"""Exact certificate of drift on all parity classes and orthants.

In homogeneous polynomials the key (i,j) means x^i y^j z^(degree-i-j).
"""
from collections import defaultdict
from itertools import product
from math import gcd


def digits():
    for a, b in product((0, 1), repeat=2):
        for d in (((2, 0, a), (0, 2, b), (0, 0, 1)),
                  ((1, 0, -a), (0, 1, -b), (0, 0, 2))):
            yield d
            yield tuple(zip(*d))


def mul(p, q):
    r = defaultdict(int)
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            r[i+k, j+l] += a*b
    return dict(r)


def norm6(d):
    p = defaultdict(int)
    indices = [(1, 0), (0, 1), (0, 0)]
    for row in d:
        r = dict(zip(indices, row, strict=True))
        for k, a in mul(r, r).items():
            p[k] += a
    return mul(mul(p, p), p)


def apply(d, v):
    return tuple(sum(a*b for a, b in zip(row, v, strict=True)) for row in d)


I = range(3)
IDENTITY = tuple(tuple(int(i == j) for j in I) for i in I)
DIGITS = list(digits())


def drift():
    assert len(DIGITS) == 16 and len(set(DIGITS)) == 14
    assert sorted(DIGITS) == sorted(tuple(zip(*d)) for d in DIGITS)
    gram = [[sum(r[i]*r[j] for d in DIGITS for r in d) for j in I] for i in I]
    assert gram == [[44, 2, 0], [2, 44, 0], [0, 0, 48]]
    powers = [norm6(d) for d in DIGITS]
    count = 0
    for v in list(product((0, 1), repeat=3))[1:]:
        delta = defaultdict(int, {k: 16*(1023-8)*a for k, a in norm6(IDENTITY).items()})
        for d, q in zip(DIGITS, powers, strict=True):
            g = 2 if all(y % 2 == 0 for y in apply(d, v)) else 1
            for k, a in q.items():
                delta[k] -= a * (16//g**4)
        for s, t in product((-1, 1), repeat=2):
            f = {(i, j): a*s**i*t**j for (i, j), a in delta.items()}
            for _ in range(46):
                f = mul(f, {(1, 0): 1, (0, 1): 1, (0, 0): 1})
            assert len(f) == 53*54//2 and min(f.values()) >= 0
            count += len(f)
    print(count, "nonnegative degree-52 coefficients in 28 cases")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y, strict=True))


def neg(x):
    return tuple(-a for a in x)


def cross(x, y):
    return tuple(x[i-2]*y[i-1] - x[i-1]*y[i-2] for i in I)


def rays(q):
    """Integral decomposition by the obtuse superbase reduction."""
    base = [(-1, -1, -1), *IDENTITY]

    def pair(i, j):
        return dot(base[i], apply(q, base[j]))

    pairs = [(i, j) for i in range(4) for j in range(i+1, 4)]
    while True:
        pick = next(((i, j) for i, j in pairs if pair(i, j) > 0), None)
        if pick is None:
            break
        i, j = pick
        v = base[i]
        drop = 2*pair(i, j)
        before = sum(pair(i, i) for i in range(4))
        base = [neg(v) if k == i else b if k == j else add(b, v)
                for k, b in enumerate(base)]
        assert before - sum(pair(i, i) for i in range(4)) == drop
    _, x, y, z = base
    assert abs(dot(x, cross(y, z))) == 1
    dual = [(0, 0, 0), cross(y, z), cross(z, x), cross(x, y)]
    out = []
    for i, j in pairs:
        if pair(i, j):
            w = add(dual[i], neg(dual[j]))
            g = gcd(*w)
            out.append((-pair(i, j)*g*g, tuple(a//g for a in w)))
    assert all(c > 0 and gcd(*v) == 1 for c, v in out)
    assert all(sum(c*v[i]*v[j] for c, v in out) == q[i][j] for i in I for j in I)
    return out


def check_center():
    count = 0
    for v in product(range(-4, 5), repeat=3):
        if gcd(*v) != 1:
            continue
        for sign in [-1, 1]:
            q = [[v[i]**2+v[(i+sign)%3]**2 if i == j else -v[i]*v[j]
                  for j in I] for i in I]
            assert sum(c*dot(w, w)**3 for c, w in rays(q)) <= 8*dot(v, v)**3
            count += 1
    print(count, "forward or reverse central maps, exact integral decompositions")


def residual():
    # Explicit effects for the completion. Scale by 6*1023 to clear fractions.
    def entries(v):
        # Unscaled active outputs plus reset and test.
        outputs = [apply(d, v) for d in DIGITS]
        s = [[sum(w[i]*w[j] for w in outputs) for j in I] for i in I]
        for i in I:
            for j in I:
                s[i][j] += v[i]**2+v[i-1]**2 if i == j else -v[i]*v[j]
        s[2][2] += dot(v, v)+v[2]**2
        # S omits the separately thinned identity, use it here for the rest letter.
        b = [[2048*dot(v, v)*int(i == j)-6*(s[i][j]+v[i]*v[j])
              for j in I] for i in I]
        effects = {}
        for i in I:
            effects[IDENTITY[i]] = b[i][i] - 2*192*dot(v, v)
            for j in range(i):
                for sign in (-1, 1):
                    direction = tuple(int(k == i)+sign*int(k == j) for k in I)
                    effects[direction] = 192*dot(v, v)+sign*b[i][j]
        assert all(sum(value*w[i]*w[j]//dot(w, w) for w, value in effects.items())
                   == b[i][j] for i in I for j in I)
        assert sum(effects.values()) + 6*sum(s[i][i] for i in I) == 6*1023*dot(v, v)
        return effects

    axis = [entries(v) for v in IDENTITY]
    for direction in axis[0]:
        q = [[axis[i][direction] if i == j else
              (entries(add(IDENTITY[i], IDENTITY[j]))[direction]
               - axis[i][direction]-axis[j][direction])//2 for j in I] for i in I]
        rays(q)
    print("nine completion effects, forward normalization and reverse rays")
    assert 20*4 < 81 and 50*81 < 1023*4


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    drift()
    check_center()
    residual()
