"""Exact controls for joint TV on two overlapping hexagons."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial, prod

# Shared edge, then two paths, each with its last edge the chord.
edges = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 0),
         (0, 3), (3, 3), (3, 4), (4, 4), (4, 0)]
C = [(-1, -1)] + [(s, 0) for s in (1, -1, 1, -1, 1)] + [
    (0, s) for s in (1, -1, 1, -1, 1)]
A = [[F(i == s) for s, t in edges] for i in range(5)] + [
    [F(j == t) for s, t in edges] for j in range(1, 5)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def solve(matrix, rhs):
    rows = [row+[b] for row, b in zip(matrix, rhs, strict=True)]
    for k in range(len(rows)):
        pivot = rows[k][k]
        assert pivot > 0
        rows[k] = [v/pivot for v in rows[k]]
        for j in range(len(rows)):
            if j != k:
                rows[j] = [a-rows[j][k]*b for a, b in zip(rows[j], rows[k])]
    return [row[-1] for row in rows]


def residuals(t):
    p = [F(x, sum(t)) for x in t]

    def inner(x, y):
        return sum(w*a*b for w, a, b in zip(p, x, y, strict=True))

    # Fit each raw chord indicator against margins. No cycle matrix in fit.
    gram = [[inner(a, b) for b in A] for a in A]
    res = []
    for ix in (5, 10):
        y = [F(i == ix) for i in range(11)]
        fit = solve(gram, [inner(a, y) for a in A])
        res.append([v-dot(fit, col) for v, col in zip(y, zip(*A))])
    V = [[inner(a, b) for b in res] for a in res]
    R = [[sum(row[i]*row[j]/w for row, w in zip(C, p))
          for j in range(2)] for i in range(2)]
    for i in range(2):
        assert all(inner(res[i], a) == 0 for a in A)
        for j in range(2):
            assert dot(R[i], V[j]) == (i == j)
            assert dot(res[i], [row[j] for row in C]) == (i == j)
    assert V[1][0] == V[0][1] < 0
    return V


def tv(P, Q):
    return sum(abs(P.get(z, 0)-Q.get(z, 0)) for z in P.keys() | Q.keys())/2


def marginal(P, axis):
    out = defaultdict(F)
    for z, p in P.items():
        out[z[axis]] += p
    return out


def skew(m):
    return [s*m for s in [1, 1, 2, 3, 1, 2, 2, 4, 1, 3, 5]]


def check(m):
    t = skew(m)
    raw = {}
    # Chord displacements go from -min(positive path entries) to
    # min(negative path entries), additionally x+y <= shared count.
    for x in range(-m, m+1):
        for y in range(-m, 3*m+1):
            u = [a+i*x+j*y for a, (i, j) in zip(t, C)]
            if min(u) < 0:
                continue
            assert all(dot(r, u) == dot(r, t) for r in A)
            raw[x, y] = prod(F(a**b, factorial(b)) for a, b in zip(t, u))
    mass = sum(raw.values())
    P = {z: w/mass for z, w in raw.items()}
    Q = {(x, y): p for (x, y), p in P.items() if (x-y) % 3 == 0}
    hit = sum(Q.values())
    Q = {z: q/hit for z, q in Q.items()}
    assert tv(P, Q) == 1-hit
    for i in range(2):
        def move(z, step):
            return (z[0]+i*step, z[1]+(1-i)*step)

        assert tv(Q, {move(z, 1): v for z, v in Q.items()}) == 1
        # Row marginal controlled by translation in the other direction.
        loss = sum(tv(P, {move(z, l): v for z, v in P.items()}) for l in (-1, 1))
        err = tv(marginal(P, i), marginal(Q, i))
        assert abs(hit-F(1, 3)) <= loss/3 and 3*hit*err <= loss
        # Verify signed primitive including evaluations outside the support.
        for step in (1, 2, 5):
            psi = lambda z: F(z in Q)
            f = lambda z: sum(psi(move(z, a)) for a in range(step))
            for z in P:
                assert f(move(z, 1))-f(z) == psi(move(z, step))-psi(z)
    print(m, len(P), *(round(float(v), 7) for v in
          [tv(P, Q)] + [tv(marginal(P, j), marginal(Q, j)) for j in range(2)]))


if __name__ == "__main__":
    assert residuals([1]*11)[0] == [F(6, 385), -F(1, 385)]
    print("skew residual covariance", residuals(skew(1)))
    print("multiplier, cells, joint TV, marginal TV on each chord")
    for multiple in (1, 3, 7, 12, 20):
        check(multiple)
