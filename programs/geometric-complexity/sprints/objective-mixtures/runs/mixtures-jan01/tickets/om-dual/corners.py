"""Exact guard, correction, and signed midpoint checks on a three-coordinate slice."""

from fractions import Fraction as Q
from itertools import product

from tie import center, dot, masks, residual, star, target, words, zero


h = 3
corners = list(product((-1, 1), repeat=h))
X = {corners[0], corners[-1]}
Y = set(corners)-X
coeff = {x: residual(x) for x in words}
K = max(sum(v) for v in coeff.values())+2
M = K+8*h+1
step = Q(1, 10000)
cost = Q(1, 8)


def mark(q, outer):
    return (not outer and q in Y) or (outer and q in X)


def check_region():
    # The other pair coordinates are fixed except the last. The control
    # uses a slice of the mixture image; the proof uses all d-1 coordinates.
    grid = (0, Q(1, 2), Q(31, 32), 1, Q(33, 32), 3)
    counts = [0, 0, 0]
    tuned = set()
    for v in product(sorted({d*s for d in grid for s in (-1, 1)}), repeat=h):
        y = center.copy()
        for i, z in enumerate(v):
            y[i] += step*z
            y[-1] -= step*z
        assert min(y) > 0 and sum(y) == 1
        w = max(map(abs, v))
        L = sum(map(abs, v))
        old = h-1+M*(w-1)
        H = max(old, L, 2*L-h)
        if v in corners:
            assert H == L == 2*L-h > old
        near = H-(2*L-h) < cost
        S = tuple(1 if a >= 0 else -1 for a in v)
        if near:
            assert min(map(abs, v)) > Q(1, 2)
        f = near and S in X
        counts[0 if not near else (1 if f else 2)] += 1
        for outer in (False, True):
            scale = 2 if outer else 1
            gap = H-(2*L-h if outer else L)
            assert gap >= 0
            for q in corners:
                loss = H-(scale*dot(v, q)-h*outer)
                if w > 2:
                    assert loss >= K
                extra = cost*int(mark(q, outer) and f != outer)
                assert 0 <= extra <= loss
                assert extra == 0 or loss >= Q(1, 8)
                weights = [2*scale*abs(a) for a in v]
                unit = int(extra > 0 and near)
                if unit:
                    assert (q in X) != (S in X) and min(weights) > 1
                D = sum(a != b for a, b in zip(S, q))
                shifted = D-cost if unit else 0
                slack = gap-(extra if not near else 0)
                local = sum(z-unit for z, a, b in zip(weights, S, q) if a != b)
                assert min(shifted, slack, local) >= 0
                assert local + shifted + slack + extra == loss
                if w <= 2 and loss == 0:
                    assert extra == 0
        if v in corners or w == 0 or v == (3, 0, 0):
            tuned.add(v)
            for x in words:
                raw = dot([target(x, A) for A in masks], y)
                R = dot(coeff[x], y)
                assert R+int(x == star) == raw
                radius = 2*h*step if w <= 2 else 1
                for q in corners:
                    correction = cost*int(q in Y)
                    reserve = 0 if w <= 2 else K-correction
                    base = dot(coeff[x], center)-radius*sum(coeff[x])+reserve
                    assert base >= 0
                    paid = base+dot(coeff[x], [radius+a-b for a, b in zip(y, center)])
                    assert paid == R+reserve
                    if w > 2:
                        assert paid+int(x == star)+correction-K == raw
    print("ordinary, near X, near Y", counts, "residual rows", len(tuned)*len(words))


def check_signed():
    for s in X:
        a, b, d = s
        v = {(-a, b, d): 1, (a, -b, d): 1, (-a, -b, d): -1}
        assert v.keys() <= Y and sum(v.values()) == 1
        assert all(sum(r*q[i] for q, r in v.items()) == s[i] for i in range(h))
        # Extra translation-only factors include every coordinate slack.
        assert all(sum(r*(1+sign*q[i]) for q, r in v.items()) >= 0
                   for sign in (-1, 1) for i in range(h))
        assert sum(r*(h-dot(s, q)) for q, r in v.items()) == 0
        for c in (cost, Q(1, 1000000)):
            z = {(zero, q, False): Q(r, 4) for q, r in v.items()}
            z[star, s, False] = -c/4
            z[zero, s, False] = (1+c)/4
            z[zero, s, True] = Q(1, 2)
            assert sum(z.values()) == 1
            payments = [sum(w*(int(x == star)+c*int(mark(q, o) and o == j))
                            for (x, q, o), w in z.items()) for j in (False, True)]
            assert payments == [0, c/4]
            loss = sum(w*(int(x == star)+(1+o)*(h-dot(s, q)))
                       for (x, q, o), w in z.items())
            assert loss == -c/4
            assert sum(w*(K-c*int(not o and q in Y)) for (x, q, o), w in z.items()) >= 0
            # Check the signed translation average as an affine reading.
            for t in corners:
                avg = sum(w*((1+o)*dot(t, q)-o*h) for (_, q, o), w in z.items())
                assert avg == Q(3*dot(t, s)-h, 2)
            print("signed mixture", s, "loss", loss)


if __name__ == "__main__":
    check_region()
    check_signed()
