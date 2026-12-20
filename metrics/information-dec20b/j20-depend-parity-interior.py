"""Outward enclosures for j20-depend-parity-interior.md. No optimization required."""

from decimal import Decimal, localcontext
from functools import lru_cache
from math import isqrt

S = 10**24


class I:
    """Closed interval with endpoints stored as integer multiples of 1/S."""
    __slots__ = ("l", "r")

    def __init__(self, a, b=None):
        self.l = a
        self.r = a if b is None else b
        assert isinstance(a, int) and isinstance(self.r, int) and a <= self.r

    def __repr__(self):
        return f"[{self.l/S:.12g}, {self.r/S:.12g}]"

    def __add__(self, y):
        if type(y) is int:
            return I(self.l + y*S, self.r + y*S)
        return I(self.l+y.l, self.r+y.r)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.r, -self.l)

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return (-self) + y

    def __mul__(self, y):
        if type(y) is int:
            return I(self.l*y, self.r*y) if y >= 0 else -self*(-y)
        w = self.l*y.l, self.l*y.r, self.r*y.l, self.r*y.r
        return I(min(w)//S, -(-max(w)//S))

    __rmul__ = __mul__

    def __truediv__(self, y):
        if type(y) is int:
            assert y > 0
            return I(self.l//y, -(-self.r//y))
        return self * y.inverse()

    def __rtruediv__(self, y):
        return self.inverse() * y

    def inverse(self):
        assert self.l > 0
        return I(S*S//self.r, -(-S*S//self.l))

    def sqrt(self):
        return I(isqrt(S*self.l), isqrt(S*self.r)+1)

    def mid(self):
        return I((self.l+self.r)//2)

    def halves(self):
        x = self.mid().l
        return I(self.l, x), I(x, self.r)


def num(x):
    return I(x*S)


def rat(a, b):
    return num(a)/b


def span(x, y):
    return I(x.l, y.r)


def minimum(*xs):
    return I(min(x.l for x in xs), min(x.r for x in xs))


def maximum(*xs):
    return -minimum(*(-x for x in xs))


@lru_cache(maxsize=65536)
def log_endpoint(n):
    # Decimal.ln is correctly rounded. Conversion and rescaling are exact
    # except for that result. The rounded ln has error < 1/S.
    assert 0 < n < S**2
    with localcontext() as ctx:
        ctx.prec = 56
        return int(Decimal(n).scaleb(-24).ln().scaleb(24))


def log(x):
    return I(log_endpoint(x.l)-2, log_endpoint(x.r)+2)


def h(x):
    if x.l == 0:
        assert x.r <= S//4
        return I(0, h(I(x.r)).r) if x.r else num(0)
    return -x*log(x)


def hb(x):
    return h(x)+h(1-x)


C = log(num(2))
b0 = rat(1, 8)
z = span(rat(107, 1000), rat(108, 1000))
for _ in range(12):
    y = (3+z*z*z*z)/28
    assert z.l <= y.l <= y.r <= z.r
    z = y
q = 1/(32*z)
m0 = z*z*z/32
a = -log(z)*(1+4*z*z*z*(1+z)/(1-z*z*z*z))/2
v = 3*h(q)+h(m0)+4*h(b0/4)+3*a/4
cap = rat(455, 1000)
B = rat(37, 100)


def constants():
    # exp(a-v)+exp(-a-v) < .323
    assert (log(rat(292, 1000))-a+v).l > 0
    assert (log(rat(31, 1000))+a+v).l > 0
    assert (2*C+hb(B)+a*(1-2*B)-v).r < 0
    alpha = 1+log(q)-a+v
    beta = 1+log(b0/4)+a+v
    gamma = a-v-log(m0)-1
    assert min(alpha.l, beta.l, gamma.l) > 0
    assert (alpha/3-beta/4).l > 0
    assert (alpha/3/(alpha/3-beta/4)).r < 5*S
    assert (4*gamma/beta).r < 32*S
    for j in range(370):
        b = I(j*S//1000, (j+1)*S//1000)
        e = 1-b
        k = log(8/(b*b+e*e))-1
        def Z(x):
            return -4*log(x)-6-2*k+maximum(num(0), cap-2*b)/x
        assert (2*Z(e/4)+Z(rat(177, 1000)-b/4)).r < 0
    bits = (2*C+hb(b0)+3*a/4-v)/C
    assert rat(36260687094, 10**11).r < bits.l <= bits.r < rat(36260687095, 10**11).l
    print("m*, a, v, bits", m0, a, v, bits)


def parity(b):
    # Lower bounds at x=0 and x=g/L. Clamp g to L/2.
    e = 1-b
    L = 2*b*e*C
    x, y = e*e/4, b*b
    G = minimum(L/2, h(x)+h(y)-h(x+y))
    if G.l <= 0:
        return num(0)
    # r*(1-r) = G/(2 log(2))
    r = (1-(1-2*G/C).sqrt())/2
    if r.l <= 0:
        return num(0)
    den = hb(b)-hb(r)
    if den.l <= 0:
        return num(0)
    return minimum((L+G/3)/hb(b), (L-G)/den)


def coefficient(b, m):
    if b.l <= S//1000:
        return num(0)
    e = 1-b
    r = I((m/e).l)
    assert 0 < r.l <= S//4
    X = e*C*(1-2*r)/log((1-r)/r)
    Y = 4*maximum(2*m, rat(354, 1000)-b/2)
    c = I(minimum(cap, parity(b), Y, (X+2*b)*Y/(Y+2*b)).l)
    assert 0 <= c.l <= c.r <= cap.l
    return c


def cost(b, m, c, gradient=False):
    e = 1-b
    t = (e-m)/3
    w = 2*b*e
    A = 6*t*(m+t)
    O = 3*b*b/4
    T = A+O
    s = O/T
    if 2*s.r >= S:
        return None
    y = (1-2*s).sqrt()
    r = s/(1+y)
    g = 2*hb(r)
    R = h(m)+3*h(t)-h(e)
    if not gradient:
        F = h(w)+w*3*C+2*b*R+h(T)+T*(log(num(6))+g)
        F += 2*(m*h(m)+3*t*h(t)+b*h(b/4))+2*a*(1-2*b)-2*v
        D = h(b)+2*b*C+h(m)+3*h(t)+a*(1-2*b)-v
        return F-c*D
    gp = log((1-r)/r)/y
    k = log(6/T)-1+g-s*gp
    l = k+gp
    Ft = t*(2*log(t)+1)
    db = 2*(e-b)*(log(8/w)-1)+2*R+2*b*log(t/e)
    db += 2*(t-e)*k+3*b*l/2+2*Ft-b*(2*log(b/4)+1)/2-4*a
    dm = 2*b*log(t/m)+2*k*(t-m)+2*(Ft-m*(2*log(m)+1))
    return db-c*(log(4*t/b)-2*a), dm-c*log(t/m)


def certify():
    # Small triangle at the equality point. Along rays db/dm in [-5,32].
    eps = rat(1, 10**9)
    b = span(b0-5*eps, b0+32*eps)
    m = span(m0, m0+eps)
    c = coefficient(b, m)
    db, dm = cost(b, m, c, True)
    assert (dm+span(num(-5), num(32))*db).r < 0
    print("corner c, derivative", c, dm+span(num(-5), num(32))*db)
    stack = [(span(num(0), B), span(m0+eps, rat(1, 4)), 0)]
    discarded = direct = centered = depth = 0
    while stack:
        b, m, d = stack.pop()
        depth = max(depth, d)
        bl = max(b.l, (b0-5*(m-m0)).l)
        br = min(b.r, (b0+32*(m-m0)).r, (1-4*m).r)
        if bl > br:
            discarded += 1
            continue
        b = I(bl, br)
        c = coefficient(b, m)
        if b.l == 0 or c.l == 0:
            v1 = None if b.l == 0 and 10*b.r >= S else cost(b, m, c)
            if v1 is not None and v1.r < 0:
                direct += 1
                continue
        else:
            grad = cost(b, m, c, True)
            if grad is not None:
                u, t = b.mid(), m.mid()
                v2 = cost(u, t, c)+grad[0]*(b-u)+grad[1]*(m-t)
                if v2.r < 0:
                    centered += 1
                    continue
        assert d < 110, (b, m, c, cost(b.mid(), m.mid(), c))
        if b.r-b.l > m.r-m.l:
            stack.extend((x, m, d+1) for x in b.halves())
        else:
            stack.extend((b, x, d+1) for x in m.halves())
    print("discarded, direct, centered, maximum depth",
          discarded, direct, centered, depth)


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Run with assertions enabled.")
    constants()
    certify()
