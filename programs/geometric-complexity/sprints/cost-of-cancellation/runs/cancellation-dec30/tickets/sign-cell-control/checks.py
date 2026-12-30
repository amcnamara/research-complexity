"""Exact replay for the repeated bipartite allocation control. Python 3.12+."""
from itertools import product
from math import sumprod
from random import Random

SIGNS = (-1, 1)


def folded(row, n, u, x, bound, weight):
    """Half of a scalar factorization. A dot product gives 4 times its value."""
    assert abs(u) <= n and abs(x) <= bound
    for s, t in product(SIGNS, repeat=2):
        z = 2*u + (s*t if row else 0)
        scale = (bound + s*x)*weight if row else bound + t*x
        for c in (0, *(1 << k for k in range(n.bit_length(), 0, -1))):
            gap = z-c if row else c-z
            yield scale*max(0, gap)
            yield scale*max(0, -gap)
            z = abs(z-c)
        assert (z == 1 if row else z in (0, 2))


# Signs name entries of four flattened quadrants, numbered in reading order.
LEFT = ((1, 4), (3, 4), (1,), (4,), (1, 2), (3, -1), (2, -4))
RIGHT = ((1, 4), (1,), (2, -4), (3, -1), (4,), (1, 2), (3, 4))
TEST = ((1, 4), (3, -4), (2, 4), (1, 3), (2, -1), (4,), (1,))
EXTRA = ((1, -4), (2, 4), (3, 1), (1, -2), (3, -4), (2,), (3,))


def apply(m, n, forms):
    k = n//2
    blocks = [tuple(m[(a*k+i)*n + b*k+j] for i in range(k) for j in range(k))
              for a, b in product(range(2), repeat=2)]
    for form in forms:
        yield tuple(sum(v[r-1] if r > 0 else -v[-r-1] for r in form)
                    for v in zip(*blocks))


def tree(row, n, m, input_matrix):
    if n == 1:
        yield m[0], input_matrix[0], 1
        return
    for z, x in zip(apply(m, n, RIGHT), apply(input_matrix, n, LEFT if row else TEST)):
        yield from tree(row, n//2, z, x)
    level_weight = 7**(n.bit_length()-2)
    for z, scale in zip(apply(m, n, EXTRA), (1, 1, 1, 1, 1, 3, 3)):
        for u in z:
            yield u, 0, scale*level_weight


def pad(m, w, n):
    return tuple(m[i*w+j] if j < w and i*w+j < len(m) else 0
                 for i in range(n) for j in range(n))


def parameters(shape):
    t, p, q, num, den = shape
    assert 0 < num < den
    d = (max(t, p, q)-1).bit_length()
    n = 1 << d
    # The replay scales all actual prices by den.
    return n, 1+t*n+n*n*7**d, (den+num)*p*q+den


def totals(shape, sigma, a):
    t, p, q, num, den = shape
    x = [den + num*v for v in sigma]
    left = [(1-a[i*p+l])*sum(x[l*q:l*q+q]) for i in range(t) for l in range(p)]
    right = [sum(a[i*p+l]*x[l*q+j] for l in range(p)) for i in range(t) for j in range(q)]
    return x, left, right


def vector(shape, row, signs, data):
    """A row only sees sigma,A. A corner column only sees tau,(y,S,R)."""
    t, p, q, num, den = shape
    n, budget, penalty = parameters(shape)
    weights = [den + num*v for v in signs]
    if row:
        a = data
        _, left, right = totals(shape, signs, a)
        yield from (4*(penalty-sum(weights)), 4*penalty)
        yield from (4*v for v in weights+left+right)
        for v in signs:
            for s in SIGNS:
                yield 8*budget*num*(s == v)
        for bit in a:
            yield 4*(1-bit)
            yield 4*bit
        matrix = pad(a, p, n)
        on = 1
    else:
        y, S, R = data
        count = sum(y)
        on, off = int(count == 1), int(count != 1)
        yield from (off, off*((count-1)**2-1))
        yield from (off*(1-u*v) for u in S for v in R)
        yield from (off*i*u for i in y for u in S)
        yield from (off*i*v for i in y for v in R)
        for v in signs:
            for s in SIGNS:
                yield off*(1-s*v)
        for bit in y:
            for l in range(p):
                z = weights[l*q:l*q+q]
                yield on*bit*S[l]*(sum(z)-sumprod(z, R))
                yield on*bit*(1-S[l])*sumprod(z, R)
        matrix = pad([u*v for u in y for v in R], q, n)

    # S(1-R), minus A*S, and A paired with y*R respectively.
    def records():
        for k, u in enumerate(signs):
            yield u, 1 if row else S[k//q]*(1-R[k%q]), 1, 1
        for l in range(p):
            z = signs[l*q:l*q+q]
            for i in range(t):
                yield sum(z), -a[i*p+l] if row else y[i]*S[l], 1, 1
            for k in range(1, n):
                u = sum((-1)**((k & j).bit_count()) * v for j, v in enumerate(z))
                yield u, 0, 1, t
        for u, x, w in tree(row, n, pad(signs, q, n), matrix):
            yield u, x, n, w

    for u, x, bound, w in records():
        for v in folded(row, n, u, x, bound, w):
            yield v*(num if row else on)


def reference(shape, sigma, a, tau, word, mass=1):
    """Evaluate the original linear score and the box. tau/mass can be interior."""
    t, p, q, num, den = shape
    _, budget, P = parameters(shape)
    x, left, right = totals(shape, sigma, a)
    y, S, R = word
    score = P*(1-(sum(y)-1)**2) + sumprod(x, [u*v for u in S for v in R])
    score -= sumprod(left, [u*v for u in y for v in S])
    score -= sumprod(right, [u*v for u in y for v in R])
    gap = 2*budget*num*(mass*p*q-sumprod(sigma, tau))
    assert P >= score and gap >= 0
    return 4*((P-score)*mass+gap)


def checked(*args):
    vec = tuple(vector(*args))
    assert min(vec) >= 0
    return vec

def all_cases():
    shape = (2, 2, 2, 3, 5)
    bits = list(product((0, 1), repeat=2))
    corners = list(product(SIGNS, repeat=4))
    words = list(product(bits, repeat=3))
    # Materialize the row and column lists separately, once.
    rows = [(s, a, checked(shape, True, s, a)) for s in corners
            for a in product((0, 1), repeat=4)]
    columns = {(z, w): checked(shape, False, z, w) for z in corners for w in words}
    ties = 0
    flips = 0
    for (z, w), g in columns.items():
        for s, a, f in rows:
            value = sumprod(f, g)
            assert value == reference(shape, s, a, z, w)
            ties += value == 0
            flips += sumprod(s, z) == 2 and reference(shape, s, a, s, w) > 0
    assert ties and flips
    print("corner table", len(rows), len(columns), "width", len(rows[0][2]),
          "ties", ties, "one flip with losing word", flips)

    # One interior point, two distinct decompositions. Each column can be fixed
    # by either decomposition without looking at the row.
    tests = 0
    for w in words:
        for z in (corners[0], corners[5]):
            g = tuple(x+y for x, y in zip(columns[z, w], columns[tuple(-v for v in z), w]))
            for s, a, f in rows:
                assert sumprod(f, g) == reference(shape, s, a, (0,)*4, w, 2)
                tests += 1
    print("center entries across two decompositions", tests)

    # Opposite single signs on the same losing word and at the same translate.
    w = ((1, 0), (1, 0), (0, 1))
    a, z = (0,)*4, corners[0]
    values = []
    for s in (z, (1, -1, -1, -1)):
        values.append(sumprod(checked(shape, True, s, a), columns[z, w]))
    _, budget, _ = parameters(shape)
    assert values == [4*(5-3), 4*((5+3)+4*budget*3)]
    print("fixed losing column, scaled by 20", values)


def further_checks():
    rng = Random(7741)
    for n in (1, 2, 4, 8):
        # Exhaust scalar inputs, including both endpoint weights.
        pairs = list(product(range(-n, n+1), repeat=2))
        f = {p: tuple(folded(True, n, *p, n, 1)) for p in pairs}
        g = {p: tuple(folded(False, n, *p, n, 1)) for p in pairs}
        for u, x in pairs:
            for v, y in pairs:
                assert sumprod(f[u, x], g[v, y]) == 4*(n*n*(u-v)**2+x*y*(u-v))
        # Recover every Gram entry by polarization, including all mixed pairs.
        d = n.bit_length()-1
        basis = [tuple(int(i == j) for j in range(n*n)) for i in range(n*n)]
        readings = [list(tree(True, n, z, (0,)*(n*n))) for z in basis]
        assert len(readings[0]) == 7**d+7*(7**d-4**d)//3
        for i, vi in enumerate(readings):
            for j, vj in enumerate(readings):
                assert sum(u*v*w for (u, _, w), (v, _, _) in zip(vi, vj)) == 7**d*(i == j)
        if n == 2:
            # The uncompleted seven readings have a nonzero mixed entry.
            assert sum(u*v for (u, _, _), (v, _, _) in
                       zip(readings[0][:7], readings[3][:7])) == 1
        print("side", n, "scalar cases", len(pairs)**2, "Gram entries", n**4)

    for shape in ((1, 1, 1, 1, 2), (3, 2, 4, 1, 11), (2, 5, 3, 100, 101)):
        t, p, q, _, _ = shape
        def bits(k):
            return tuple(rng.randrange(2) for _ in range(k))
        def signs():
            return tuple(rng.choice(SIGNS) for _ in range(p*q))
        for trial in range(40):
            a, s, z, v = bits(t*p), signs(), signs(), signs()
            y = bits(t) if trial % 2 else tuple(int(i == trial % t) for i in range(t))
            w = (y, bits(p), bits(q))
            f = checked(shape, True, s, a)
            g = checked(shape, False, z, w)
            h = checked(shape, False, v, w)
            mix = tuple(2*x+3*y for x, y in zip(z, v))
            assert 2*sumprod(f, g)+3*sumprod(f, h) == reference(shape, s, a, mix, w, 5)
        print("mixed entries", shape, 40)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    all_cases()
    further_checks()
