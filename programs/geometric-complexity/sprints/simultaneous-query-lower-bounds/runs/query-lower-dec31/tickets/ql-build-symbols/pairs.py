"""Rational checks of the joint-support charge with noncommuting output weights."""

from fractions import Fraction as F
from itertools import product


def mean(items):
    items = tuple(items)
    return sum(items, F(0)) / len(items)


def test(t):
    # Two bases. The second rotates by a rational orthogonal matrix.
    v = ((1, 0), (0, 1), (F(3, 5), F(4, 5)), (F(-4, 5), F(3, 5)))
    K = 8
    cube = tuple(range(32))
    letters = {}
    # Addresses use three bits, amplitudes use two other bits.
    for x in cube:
        a, b, c = (x >> i & 1 for i in range(3))
        letters[x] = (a*b, a + 2*c, a*b + 2*c, b ^ c)
    cells = {(h, letters[x][h]) for h in range(4) for x in cube}
    event = {i: {x for x in cube if letters[x][i[0]] == i[1]} for i in cells}
    prob = {i: F(len(event[i]), len(cube)) for i in cells}
    assert len(set(prob.values())) >= 3
    r = {}
    weights = {}
    for x in cube:
        r[x] = tuple(t if (x >> (3 + h//2) & 1) == h%2 else -1 for h in range(4))
        def entry(i, j):
            return int(i == j) + sum(F(2*r[x][h]**2, 1+t*t)*v[h][i]*v[h][j]
                                     for h in range(4))/K
        a, b, c = entry(0, 0), entry(1, 0), entry(1, 1)
        det = a*c - b*b
        assert det > 0 and a > 0
        weights[x] = c/det, -b/det, a/det
    def pair(x, i, j):
        a, b, c = weights[x]
        l, m = v[i[0]]
        h, k = v[j[0]]
        return r[x][i[0]]*r[x][j[0]]*(l*h*a + (l*k+m*h)*b + m*k*c)
    def commutes(x, y):
        a, b, c = weights[x]
        d, e, f = weights[y]
        return (a-c)*e == (d-f)*b
    assert not commutes(0, 8)
    assert mean(a+c for a, b, c in weights.values()) >= F(1, 2)
    mass = {i: prob[i]*mean(pair(x, i, i) for x in event[i]) for i in cells}
    assert all(m > 0 for m in mass.values())
    # Even the trace suffices to upper bound the frame operator in this control.
    for x in cube:
        assert sum(prob[i]*pair(x, i, i)/mass[i] for i in cells if x in event[i]) <= K
    z, joint, cost = {}, {}, F(0)
    for i, j in product(cells, repeat=2):
        if i == j:
            continue
        S = event[i] & event[j]
        joint[i, j] = F(len(S), len(cube))
        z[i, j] = sum((pair(x, i, j)**2 for x in S), F(0))/len(cube)/mass[i]/mass[j]
        gram = (sum((pair(x, i, j) for x in S), F(0))/len(cube))**2/mass[i]/mass[j]
        assert gram <= joint[i, j]*z[i, j]
        cost += gram
    charge = {i: max(joint[i, j]/(prob[i]+prob[j]) for j in cells if j != i)
              for i in cells}
    for i in cells:
        assert sum(prob[j]*z[i, j] for j in cells if i != j) <= K
    overlap = sum(joint[i, j]*z[i, j] for i, j in joint)
    assert 0 < cost <= overlap <= 2*K*sum(charge.values())
    return len(z)


def singular_control():
    # Four outputs. One full event with columns e1, x e1, e2.
    # The diagonal stationarity equations have a common positive weight
    # in each output direction. Bracket the roots using exact rationals.
    K = F(3, 2)
    for bits in (8, 80, 800):
        eps = F(1, 2**bits)
        def derivative_eq(w, d):
            return K*(1-w)*(w+eps) - d*w
        # Each equation has exactly one positive root by the sign of
        # the product of the roots. The first direction collapses.
        assert derivative_eq(0, 2) > 0 > derivative_eq(3*eps, 2)
        assert derivative_eq(F(1, 3), 1) > 0 > derivative_eq(F(1, 3) + 2*eps, 1)
        # The uncompressed frame contribution of the disappearing columns
        # is bounded away from zero. Keep only the second direction.
        assert K*(1-3*eps) > 1
        assert F(1, 3)/(F(1, 3)+eps) > 1-3*eps
    print("rank loss from three to one, regularizers 2^-8, 2^-80, 2^-800")


if __name__ == "__main__":
    print("ordered cell comparisons", sum(test(t) for t in (2, 17, 2**128)))
    singular_control()
