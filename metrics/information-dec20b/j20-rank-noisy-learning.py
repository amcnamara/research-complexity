"""Exact short-basis and word tests, plus floating-point Choi diagnostics."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, factorial
import numpy as np


def norm(x):
    return sum(map(abs, x))


def combine(cs, xs):
    return tuple(sum(c*x[j] for c, x in zip(cs, xs)) for j in range(len(xs[0])))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def mul(c, x):
    return tuple(c*a for a in x)


def inverse(a):
    n = len(a)
    rows = [list(row)+[F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        u = next((k for k in range(i, n) if rows[k][i]), None)
        if u is None:
            return None
        rows[i], rows[u] = rows[u], rows[i]
        rows[i] = mul(1/rows[i][i], rows[i])
        for j in range(n):
            if j != i:
                rows[j] = sub(rows[j], mul(rows[j][i], rows[i]))
    return [row[n:] for row in rows]


def projector(E):
    """l1 best fit at an arrangement vertex with k tight coordinates."""
    if not E:
        return lambda z: (norm(z), (), z)
    charts = []
    for J in combinations(range(len(E[0])), len(E)):
        inv = inverse([[e[j] for e in E] for j in J])
        if inv is not None:
            charts.append((J, inv))

    def nearest(z):
        candidates = []
        for J, inv in charts:
            a = tuple(sum(p*z[j] for p, j in zip(row, J)) for row in inv)
            r = sub(z, combine(a, E))
            candidates.append((norm(r), a, r))
        return min(candidates)
    return nearest


def greedy(x, As, n):
    assert norm(x) == 1
    D, q = len(x), len(As)
    E, W, H = [x], [F(1)], [F(1)]
    charts = [projector([])]
    while len(E) < D:
        k = len(E)
        charts.append(projector(E))
        pivots = []
        for i, e in enumerate(E):
            vals = [mul(W[i], combine(e, a)) for a in As]
            for signs in product((-1, 1), repeat=q):
                w, cs, r = charts[k](combine(signs, vals))
                pivots.append((w, i, cs, r))
        w, i, cs, r = max(pivots)
        assert 0 < w <= W[-1]
        cost = H[i] + sum(abs(a)*h/u for a, h, u in zip(cs, H, W))
        assert cost <= 5**k
        E.append(mul(1/w, r))
        W.append(w)
        H.append(cost)
    layer, last, terminal = [x], None, []
    for t in range(n+1):
        assert sum(map(norm, layer)) <= 1
        R = [sum(chart(y)[0] for y in layer) for chart in charts]
        terminal.append(sum(abs(sum(y)) for y in layer))
        if last is not None:
            for k in range(1, D):
                rhs = sum(2**(k-j)*last[j]/W[j] for j in range(k))
                assert R[k] <= last[k]+D*W[k]*rhs
                assert R[k] <= W[k]*(4*D*t)**k
        last = R
        if t < n:
            layer = [combine(y, a) for y in layer for a in As]
    for e, w, c in zip(E, W, H):
        assert abs(sum(e))*w <= c*max(terminal[:D])
    return W, n*(D-1)


def coins(h, t, obs=False):
    tau = F(obs, 100)
    return [tau/2+(1-tau)*t*j for j in range(h+1)]


def mix(h, t, n, obs=False):
    p = coins(h, t, obs)
    return [[sum(F(comb(h, j), 2**(h-1))*p[j]**l*(1-p[j])**(n-l)
                 for j in range(b, h+1, 2)) for l in range(n+1)] for b in range(2)]


def coin_tests():
    checks = 0
    for h in (1, 3, 5, 7):
        for n in (2*h, 4*h, 17):
            for t in (F(1, 2*n*h), F(1, 20*n*h), F(1, 2**40*n*h)):
                for l in range(h):
                    a, b = mix(h, t, l)
                    assert a == b
                a, b = mix(h, t, h)
                tv = sum(comb(h, i)*abs(x-y) for i, (x, y) in enumerate(zip(a, b)))/2
                assert tv == factorial(h)*t**h
                a, b = mix(h, t, n)
                assert a[0]-b[0] >= (n*t)**h/2**(2*h)
                a, b = mix(h, t, h, True)
                assert min(a+b) >= F(1, 200)**h
                chi = sum(comb(h, i)*(x-y)**2/y for i, (x, y) in enumerate(zip(a, b)))
                assert 0 < chi <= 2**h*200**h*(factorial(h)*t**h)**2
                checks += 1
    return checks


def grid():
    rng = np.random.default_rng(123)
    d, q = 2, 2
    for i in range(60):
        a = rng.normal(size=(4, 2))+1j*rng.normal(size=(4, 2))
        v = np.linalg.qr(a)[0]
        js = [np.outer(k.T.ravel(), k.T.ravel().conj()) for k in (v[:2], v[2:])]
        M = 2**(8+i % 14)
        gamma = 2*q*q*d**4/M
        rr = []
        for j in js:
            z = j*(1-gamma)+np.eye(4)*gamma/(q*d)
            rr.append(np.round(M*z)/M)
        rr[-1][1::2, 1::2] = np.eye(d)-rr[0][1::2, 1::2]-sum(z[::2, ::2] for z in rr)
        assert np.allclose(sum(z[::2, ::2]+z[1::2, 1::2] for z in rr), np.eye(d))
        assert min(np.linalg.eigvalsh(z)[0] for z in rr) >= 0
        assert max(np.max(abs(a-b)) for a, b in zip(js, rr)) <= (2*q*d+4*q*q*d**5)/M
    return i+1


if __name__ == "__main__":
    count = 0
    for bits in (4, 32, 128):
        p = coins(3, F(1, 2**bits))
        As = [[[F(i == j)*(x if a else 1-x) for j in range(4)]
               for i, x in enumerate(p)] for a in range(2)]
        w, c = greedy(tuple(F((-1)**i*comb(3, i), 8) for i in range(4)), As, 6)
        assert w[-1] <= 64*F(1, 2**bits)**3
        count += c
    # Noncommuting three-letter transitions with a nearly inaccessible label.
    for bits in (4, 128):
        t = F(1, 2**bits)
        As = [[[F(1, 3)-t if j == (i+a) % 3 else t if j == (i+a+1) % 3 else F(0)
                for j in range(3)] for i in range(3)] for a in range(3)]
        As[0][0][0] -= t
        As[1][0][1] += t
        x = (F(1, 2), F(-1, 2), F(0))
        assert combine(combine(x, As[0]), As[1]) != combine(combine(x, As[1]), As[0])
        count += greedy(x, As, 5)[1]
    print("triangular steps", count, "coin comparisons", coin_tests(), "Choi controls", grid())
