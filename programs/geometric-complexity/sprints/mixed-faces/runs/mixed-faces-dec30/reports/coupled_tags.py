"""Finite checks of the two tag obstructions. Only integer and rational arithmetic."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from random import Random


def transpose(a):
    return list(zip(*a))


def mul(a, b):
    return [[sum(x*y for x, y in zip(u, v)) for v in transpose(b)] for u in a]


def plus(a, b, scale=1):
    return [[x + scale*y for x, y in zip(u, v)] for u, v in zip(a, b)]


def pivots():
    # Nonidentity minor and a full coupling in the visible equation.
    rng = Random(215151)
    def sample(m, n):
        return [[rng.randrange(-3, 4) for _ in range(n)] for _ in range(m)]

    checked = 0
    for _ in range(300):
        v = sample(2, 2)
        (a, b), (c, d) = v
        det = a*d-b*c
        if not det:
            continue
        w = [[Q(d, det), Q(-b, det)], [Q(-c, det), Q(a, det)]]
        u = sample(3, 2)
        code = [[rng.randrange(2) for _ in range(5)] for _ in range(8)]
        B, D = [row[:2] for row in code], [row[2:] for row in code]
        x = v + mul(u, v)
        lock = mul(code, x)
        assert plus(mul(lock, w), mul(D, u), -1) == B
        checked += 1
    return checked


def corners():
    # Arbitrary affine term, with a two-dimensional subspace at k=3.
    rng = Random(123)
    cube = list(product((0, 1), repeat=3))
    trials = 0
    for _ in range(20):
        f = [[rng.randrange(-1, 2) for _ in range(7)] for _ in range(9)]
        def read(x, y):
            return tuple(x[i]*y[j]+sum(a*b for a, b in zip(row, x+y+(1,)))
                         for (i, j), row in zip(product(range(3), repeat=2), f))

        vals = {(x, y): read(x, y) for x, y in product(cube, repeat=2)}
        # Keep forms modulo the span of the first and last coordinate axes.
        baseline = vals[cube[0], cube[0]][1:-1]
        hits = sum(v[1:-1] == baseline for v in vals.values())
        flat = boxes = 0
        for x, y, u, v in product(cube, repeat=4):
            diff = tuple(a-b-c+d for a, b, c, d in
                         zip(vals[x, y], vals[u, y], vals[x, v], vals[u, v]))
            assert diff == tuple((xi-ui)*(yj-vj) for xi, ui in zip(x, u)
                                 for yj, vj in zip(y, v))
            flat += int(not any(diff[1:-1]))
            boxes += int(all(vals[pair][1:-1] == baseline
                             for pair in ((x, y), (u, y), (x, v), (u, v))))
            trials += 1
        assert hits**4 <= boxes*len(cube)**4 and boxes <= flat
    return trials


def rank_two(d):
    return any(a*y != b*x for (a, b), (x, y) in product(d, repeat=2))


def families():
    # Two labels, four reserved positions in each bank, one free position.
    # Each subspace uses the derivative at its own binary code, with a
    # pure mixed error at tag pair (0,0) and at the free-free pair.
    codes = list(product(tuple(product((0, 1), repeat=2)), repeat=4))
    targets = [(codes[i], codes[j]) for i, j in
               ((0, 0), (255, 255), (83, 134), (57, 222))]
    misses = [0]*len(targets)
    simultaneous = 0
    for A, B in product(codes, repeat=2):
        ok = True
        for i, (P, R) in enumerate(targets):
            da = plus(A, P, -1)
            db = plus(B, R, -1)
            # With weight change (t,-t), the residual of the tag square
            # divided by t is da[:,0]*db[:,0]^T - da[:,1]*db[:,1]^T.
            mass = all(a*x == b*y for u, (a, b) in enumerate(da)
                       for v, (x, y) in enumerate(db) if u or v)
            free = not rank_two(da) or not rank_two(db)
            misses[i] += int(mass or free)
            ok &= not (mass or free)
        simultaneous += int(ok)
    assert all(0 < x < len(codes)**2 for x in misses)
    assert simultaneous and len(codes)**2 - simultaneous <= sum(misses)
    return len(codes)**2, misses, simultaneous


def arithmetic():
    for n in range(64, 2049, 11):
        d = n // 64
        assert comb(3*n+d, d)**4 <= 2**n
    for m in range(512, 20000):
        r, k = m//512, m-m//512
        assert 4*(2*r*r+2*r) <= k*k
        assert 16*r+4-2*k+m <= -32
        assert 16+32*r-12*k+m <= -32


if __name__ == "__main__":
    print("pivot recoveries", pivots())
    print("four-corner checks", corners())
    print("tag pairs, failures per space, common successes", families())
    arithmetic()
    print("coefficient and union bounds passed")
