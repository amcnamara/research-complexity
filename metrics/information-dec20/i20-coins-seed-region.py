"""Rational verification of a two-letter improvement with free event answers."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from itertools import product


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __add__(self, other):
        if not isinstance(other, Interval):
            other = Interval(other, other)
        return Interval(self.lo+other.lo, self.hi+other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, f):
        return Interval(min(self.lo*f, self.hi*f), max(self.lo*f, self.hi*f))

    __rmul__ = __mul__

    def bits(self):
        d = ln(F(2))
        assert self.lo > 0 and d.lo > 0
        return Interval(self.lo/d.hi, self.hi/d.lo)


def series(x):
    # x in [1, 2]. Bound the positive remainder by a geometric sum.
    assert F(1) <= x <= 2
    y = (x-1)/(x+1)
    lo = sum(2*y**(2*i+1)/(2*i+1) for i in range(24))
    return Interval(lo, lo + 2*y**49/(49*(1-y*y)))


@cache
def ln(x):
    assert isinstance(x, F) and x > 0
    k = 0
    while x > 2:
        x /= 2
        k += 1
    while x < 1:
        x *= 2
        k -= 1
    return series(x)+k*series(F(2))


def entropy(row):
    assert sum(row) == 1 and min(row) >= 0
    return -sum(p*ln(p) for p in row if p)


theta, delta, tau = F(1, 5), F(3, 50), F(8, 5)
w = F(1, 4)
p = w-theta*delta
e = 4*theta*delta
c = -8*delta+16*theta*delta**2
a = 2*delta
b = 4*delta*(1-e)/(1-2*e)
half = F(1, 2)
assert abs(c) <= 1 and 0 <= a <= b <= half and 0 <= 2*e <= 1

signs = (-1, 1)
indices = (2, 3, 4)
reports = signs+indices
states = tuple(product(signs, indices))


def target(x, z):
    s, i = x
    if z in signs:
        return p if z == -s else 1-p-e
    return F(0) if z == i else e/2


def questions():
    for pattern in product(range(2), repeat=5):
        probs = [sum(target(x, z)*bit for z, bit in zip(reports, pattern))
                 for x in states]
        blank = 2*max(0, max(probs)-half)
        assert 0 <= blank <= 1
        assert all(0 <= 2*v-blank <= 1 for v in probs)


def reveal(x, z):
    s, i = x
    if z in signs:
        return 1-2*e if z == s else F(0)
    return F(0) if z == i else e


def blank(u, x, z, v):
    # x is the OTHER input, z its report and v this blank's report.
    if v not in signs:
        return F(0)
    return half+u*x[0]*v*(a if z in indices else b)


def response(u, x, y, z, v):
    rr = reveal(x, z)*reveal(y, v)
    rb = reveal(x, z)*blank(u, x, z, v)
    br = reveal(y, v)*blank(u, y, v, z)
    bb = (1+c*u*z*v)/4 if z in signs and v in signs else F(0)
    return (rr+rb+br+bb)/4


def pair():
    count = 0
    by_sign = {}
    for x, y in product(states, repeat=2):
        mixture = {zv: F(0) for zv in product(reports, repeat=2)}
        for u in signs:
            t = u*x[0]*y[0]
            row = {zv: response(u, x, y, *zv) for zv in mixture}
            assert sum(row.values()) == 1 and min(row.values()) >= 0
            assert sum(v for (z, _), v in row.items() if z == -x[0]) == w-delta*t
            assert row[-x[0], -y[0]] == w*w+t*c/16
            assert sum(v for (z, h), v in row.items()
                       if z == -x[0] and h in indices) == e*(w-delta*t)
            assert by_sign.setdefault(t, sorted(row.values())) == sorted(row.values())
            for zv in row:
                mixture[zv] += (1+t*theta)/2*row[zv]
        for (z, v), weight in mixture.items():
            assert weight == target(x, z)*target(y, v)
            count += 1
    print("Product target entries:", count)
    return sum((1+t*theta)/2*entropy(row) for t, row in by_sign.items())


def H(v):
    return entropy([v, 1-v-e, e/2, e/2])


if __name__ == "__main__":
    questions()
    print("Event answers:", 32*len(states))
    conditional = pair()
    aux = entropy([(1+theta)/2, (1-theta)/2])
    rate = F(3, 8)*(ln(F(2))-aux)+H(p)-half*conditional
    lam = ln(F(3))+tau-ln((1-w)/(1-w-e))
    lower = H(p)-H(w)+(w-p)*lam
    # Missing-index entropy case and derivative margin.
    fm_bound = 1/(3*(1+tau+tau**2/2+tau**3/6))
    assert (half*ln(F(3, 2))+ln(F(4, 3))-w*tau).lo > fm_bound
    assert 16 > 6*tau**2
    assert lower.lo > F(18805, 10**6) and rate.hi < F(17195, 10**6)
    assert lower.bits().lo > F(271, 10000) and rate.bits().hi < F(249, 10000)
    for name, bound in (("One-letter lower", lower), ("Pair upper", rate)):
        assert bound.hi-bound.lo < F(1, 10**18)
        print(name, float(bound.lo), "nats,", float(bound.bits().lo), "bits")
