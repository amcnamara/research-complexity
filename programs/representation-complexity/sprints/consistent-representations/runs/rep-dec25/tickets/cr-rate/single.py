"""One-block certificate, Python 3.12+. Only the standard library.

Endpoints use integer units of 10^-32. Decimal log and exp are correctly
rounded to 65 significant digits, with one endpoint unit added on each side.
The binary64 scalar inversions only suggest brackets, rechecked below.
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from math import exp
import sys

S = 10**32
getcontext().prec = 65


class Box:
    def __init__(self, a, b=None):
        if b is None:
            a = b = int(Decimal(a) * S)
        self.a, self.b = a, b
        assert a <= b

    def __repr__(self):
        return f"[{Decimal(self.a) / S}, {Decimal(self.b) / S}]"

    def __add__(self, other):
        y = box(other)
        return Box(self.a + y.a, self.b + y.b)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.b, -self.a)

    def __sub__(self, other):
        return self + -box(other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        y = box(other)
        values = [v * w for v in (self.a, self.b) for w in (y.a, y.b)]
        return Box(min(values) // S, -(-max(values) // S))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = box(other)
        assert y.a > 0
        return self * Box(S*S // y.b, -(-S*S // y.a))

    def __rtruediv__(self, other):
        return box(other) / self

    def trans(self, fn):
        a, b = (fn(Decimal(i) / S) for i in (self.a, self.b))
        assert abs(a) < 10**10 and abs(b) < 10**10
        return Box(int(a*S) - 1, int(b*S) + 1)

    def ln(self):
        return self.trans(Decimal.ln)

    def exp(self):
        return self.trans(Decimal.exp)

    def mag(self):
        return max(abs(self.a), abs(self.b))


def box(x):
    return x if isinstance(x, Box) else Box(x)


center = list(map(Box, """
0.29505893282698842 0.075451394645673908 0.093622283215879495
0.088485697251906401 0.14172230008098571
0.24419858058872254 0.03967395908825351 0.05460439206817027
0.0024124801382769461 0.21911530422833939 0.18120602057164459
0.068582621521686968 0.010560042537642152 0.12131343308820809
""".split()))
n = len(center)
sign = [1]*4 + [-1]*4
target = [Box(k)/225 for k in (65, 16, 20, 16, 20, 34, 20, 34)]
A = [0, 1, 2, 1, 3, 4, 3, 4]
C = [5, 6, 7, 6, 8, 9, 10, 9]
D = [5, 6, 7, 6, 10, 9, 8, 9]


def residual(z):
    """Return the 14 equations, interval Jacobian, and log weights."""
    a, c, twin = [[z[j] for j in idx] for idx in (A, C, D)]
    b, d, t = z[-3:]
    w = [x.ln()-s*b/x for x, s in zip(a, sign)]
    out, J = [], []

    def append(v, pairs):
        row = [Box(0)]*n
        for j, deriv in pairs:
            row[j] += deriv
        out.append(v)
        J.append(row)

    for j in (0, 1, 2, 4, 5, 6):
        s, x, y = sign[j], a[j], c[j]
        append(w[j]-y.ln()+s*d/y, [
            (A[j], (1+s*b/x)/x), (C[j], -(1+s*d/y)/y),
            (11, -s/x), (12, s/y)])
    for row, idx in ((a, A), (c, C)):
        append(sum(row)-1, [(j, 1) for j in idx])
        append(sum(s*x.ln() for s, x in zip(sign, row)),
               [(j, s/x) for j, s, x in zip(idx, sign, row)])
    for j in (0, 1, 2, 4):
        y = (c[j]+twin[j])/2
        append(a[j]+t*(y-a[j])-target[j],
               [(A[j], 1-t), (C[j], t/2), (D[j], t/2), (13, y-a[j])])
    assert len(J) == n
    return out, J, w


def inverse(M):
    """Exact rational elimination on point estimates. The estimate need not be exact."""
    tab = [[Fraction(x.a, S) for x in row] + [Fraction(i == j) for j in range(n)]
           for i, row in enumerate(M)]
    for i in range(n):
        k = next(j for j in range(i, n) if tab[j][i])
        tab[i], tab[k] = tab[k], tab[i]
        a = tab[i][i]
        tab[i] = [x/a for x in tab[i]]
        for j in range(n):
            if j != i:
                tab[j] = [x-tab[j][i]*y for x, y in zip(tab[j], tab[i])]
    return [[Box(v*S//1, v*S//1) for v in row[n:]] for row in tab]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def certificate():
    assert sys.flags.optimize == 0
    z = [x + Box(-10**20, 10**20) for x in center]  # radius 10^-12
    F0, J0, _ = residual(center)
    _, J, w = residual(z)
    R = inverse(J0)
    err = max(dot(row, F0).mag() for row in R)
    norm = max(sum((dot(row, col)-int(i == j)).mag()
                   for j, col in enumerate(zip(*J))) for i, row in enumerate(R))
    assert err < 10**18 and norm < S//100
    assert all(0 < x.a <= x.b < S for x in z)
    assert (z[3]-z[11]).a > 0 and (z[4]-z[11]).a > 0
    assert (z[12]-z[8]).a > 0 and min(z[9].a, z[10].a) > z[12].b
    assert z[12].b < Box("0.013").a
    assert w[4].b < w[5].a and dot(sign, w).b < 0
    assert (w[4]-1).exp().a > Box(".060").b
    price = sum(x*(v-x.ln()) for v, x in zip(w, target))/Box(2).ln()
    assert price.a > Box(".0309486942").b and price.b < Box(".0309486945").a
    return w, price


def root_at(w, s, lam, small=False):
    """Enclose positive u solving u exp(s*u) = lam exp(-w)."""
    a, b = (1., 12.) if small else (0., 1.2 if s > 0 else 1.)
    val = lam*(-w).exp()
    point = val.a/S
    for _ in range(60):
        u = (a+b)/2
        if (u*exp(s*u) < point) != small:
            a = u
        else:
            b = u
    lo, hi = Box(str(a-1.e-8)), Box(str(b+1.e-8))
    assert lo.a > 0
    if s < 0:
        assert lo.a > S if small else hi.b < S
    f, g = lo*(s*lo).exp(), hi*(s*hi).exp()
    if small:
        f, g = g, f
    assert f.b < val.a <= val.b < g.a
    return Box(lo.a, hi.b)


def check_small(w):
    # One decreasing (small mass) odd branch at index 4.
    def roots(k):
        return [root_at(w[j], sign[j], Box(k)/10000, j == 4)
                for j in (0, 1, 2, 1, 4, 5, 6, 5)]

    left = roots(130)
    slope = sum(u/(1+sign[i]*u) for i, u in enumerate(left) if i != 4)
    assert slope.b < S
    bins = [0, 0]
    for k in range(130, 600):
        right = roots(k+1)
        us = [Box(min(x.a, y.a), max(x.b, y.b)) for x, y in zip(left, right)]
        contrast = dot(sign, w)+sum(us)
        mass = sum((v+s*u).exp() for v, s, u in zip(w, sign, us))
        if contrast.b < 0:
            bins[0] += 1
        else:
            assert mass.b < S, (k, contrast, mass)
            bins[1] += 1
        left = right
    bound = dot(sign, w)+2+sum(u for i, u in enumerate(left) if i not in (4, 6))
    assert bound.a > 0
    return bins


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions required")
    weights, rate = certificate()
    print("14-variable box maps into its interior. Rate in bits:", rate)
    print("Small branch boxes with negative contrast or subunit mass:", check_small(weights))
