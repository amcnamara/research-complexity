"""Small exact adversarial checks for the approximate measurement bound."""

from fractions import Fraction as Q
from itertools import combinations, product

from probes import directions, dot, masks


def norm1(xs):
    return sum(map(abs, xs))


def plus(x, y, scale=1):
    return tuple(a + scale*b for a, b in zip(x, y, strict=True))


def e(j, n):
    return tuple(int(i == j) for i in range(n))


def projected(u, t):
    d = dot(t, t)
    return plus(u, t, -Q(dot(t, u), d)) if d else u


def one_measurement():
    # Six prices, two blocks, all allowed mask pairs. Check the condition
    # on a whole line b+lambda*u by testing every absolute-value breakpoint
    # and the slope at infinity. Between breakpoints the test is linear.
    R = 16 * 6 * 2 * 3
    charges = hits = 0
    for m, l in product(masks(3), repeat=2):
        basis = [v+(0,)*3 for v in directions(m)] + [(0,)*3+v for v in directions(l)]

        def restrict(a):
            return tuple(dot(a, b) for b in basis)

        for u in ((3, 4, 6, 5, 5, 5), (1, 1, 1, 0, 0, 0), (R, R+1, R, 1, 1, 1)):
            t = restrict(u)
            tests = []
            for p in (m.index(1), 3+l.index(1)):
                changes = [(0,)*6, u, (2, 4, -1, 0, 0, 3)]
                changes += [plus(e(i, 6), e(j, 6), s) for i, j in combinations(range(6), 2)
                            for s in (-1, 1)]
                for b in changes:
                    v = restrict(b)
                    cuts = {Q(0)} | {-Q(a, c) for a, c in zip(v, t) if c}
                    if u[p]:
                        cuts.add(-Q(b[p], u[p]))
                    if abs(u[p]) > R*norm1(t) or any(
                        abs(b[p]+c*u[p]) > R*norm1(plus(v, t, c)) for c in cuts
                    ):
                        hits += 1
                    else:
                        tests.append((p, b))
            for p, b in tests:
                # The correction realizes pivot evaluation on span(u).
                coeff = Q(u[p], norm1(t)) if norm1(t) else Q(0)
                z = e(p, 6)
                for c, w in zip(t, basis):
                    assert abs(coeff) <= R
                    z = plus(z, w, -coeff*((c > 0)-(c < 0)))
                assert dot(u, z) == 0
                v = restrict(b)
                testsum = 0
                for j in range(4):
                    y = (Q(0),)*6
                    for d, w in zip(projected(e(j, 4), t), basis):
                        y = plus(y, w, Q(d, 4))
                    assert dot(y, u) == 0
                    testsum += abs(dot(y, b))
                assert 4*testsum == norm1(projected(v, t))
                assert abs(dot(z, b)) <= 2*R*4*testsum
                charges += 1
    assert hits and charges
    print("line tests:", hits, "hits and", charges, "misses with exact projected charges")


def labels():
    # Tiny one-dimensional translated mesh with both signs shifted, one graph.
    # Verify that the retained centers never wrap after a sign move.
    R, K, C = 2, 32, 32
    w = (Q(4, 3), Q(-7, 5))

    def center(index, a):
        return (index + dot(w, a)) % (2*C) - C

    kept = wrapped = 0
    for a in product(range(1, K+1), repeat=2):
        for index in range(2*C):
            x = center(index, a)
            good = -C+2*R <= x < C-2*R
            kept += good
            for s in product((-1, 1), repeat=2):
                new = plus(a, s)
                assert all(0 <= q <= K+1 for q in new)
                if center(index, new) != x+dot(w, s):
                    assert not good
                    wrapped += 1
    assert wrapped and kept == (2*C-4*R)*K*K
    assert (K+2)**2*7 <= 8*K*K
    print("translated mesh:", kept, "safe labels,", wrapped, "actual wraps among discarded ones")


def det(x, y):
    return x[0]*y[1] - x[1]*y[0]


def reconstruction():
    R = 16 * 6 * 2 * 3
    # The naive sum kills both pivots. One instance has nearly opposite
    # vectors. Another has arbitrarily large off-block pivot coefficients.
    for divisor, a in product((R, 10**30), (1, 10**20)):
        d = Q(1, divisor)
        x = (1, 1, 1, -a, d, 0)
        y = (-1, -1+d, -1, 1, 0, d)
        assert not plus(x, y)[0]
        cols = list(zip(x, y))
        i, j = max(combinations(range(6), 2), key=lambda ij: abs(det(cols[ij[0]], cols[ij[1]])))
        den = det(cols[i], cols[j])
        assert den
        for c, b in product(range(1, 4), repeat=2):
            v = tuple(c*l + b*r for l, r in cols)
            if min(abs(v[0]), abs(v[3])) >= Q(1, 2):
                break
        else:
            raise AssertionError("no simultaneous pivots")
        ideal = (v[0],)*3 + (v[3], 0, 0)
        for k, col in enumerate(cols):
            alpha = Q(det(col, cols[j]), den)
            beta = Q(det(cols[i], col), den)
            assert abs(alpha) <= 1 and abs(beta) <= 1
            predicted = alpha*ideal[i] + beta*ideal[j]
            assert abs(predicted - ideal[k]) < Q(1, 4)
            assert (abs(predicted) > Q(1, 4)) == bool(ideal[k])
    print("maximum determinant reconstruction survives all four ill-conditioned tests")


if __name__ == "__main__":
    one_measurement()
    labels()
    reconstruction()
