"""Arithmetic superset for one progression. No inner machine is run.

instantiate Cover(c, d, L, x, h, residue, X, order=True) for full orders,
or omit order for quotients. intervals() produces sorted, inclusive pairs.
contains() queries exactly that cover without preprocessing an X-block.
"""
from dataclasses import dataclass
from math import gcd, isqrt

from pure import Pure


def polynomial(z, d, L):
    return (1+L*(z**d+2*z-1))**2


def modulus(d, L):
    return gcd(*(polynomial(z, d, L)-(1-L)**2 for z in range(2*d+1)))


def framed(n):
    """All two-frame indices of at most n bits. Include empty payloads."""
    for e in range((n-3)//2+1):
        for m in range((n-3-2*e)//2+1):
            fixed = 2*e+2*m+3
            first = ((1 << (e+1))-1) << (e+1)
            second = ((1 << m)-1) << (m+1)
            for code in range(1 << (e+m)):
                left, right = divmod(code, 1 << m)
                body = ((first+left) << (2*m+1)) + second+right
                for a in range(n-fixed+1):
                    yield ((body+1) << a)-1


def sums(n, d, L, t, cap):
    """Enumerate ordered tuples with repetitions, using a stack of iterators."""
    if t == 0:
        yield 0
        return
    stack = [(0, framed(n))]
    while stack:
        total, it = stack[-1]
        j = next(it, None)
        if j is None:
            stack.pop()
            continue
        new = total + polynomial(j+2, d, L)
        if new <= cap:
            if len(stack) == t:
                yield new
            else:
                stack.append((new, framed(n)))


def shape(n, a):
    if n <= 0:
        return False
    w = (isqrt(4*n+a*a)-a)//2
    return w >= 1 and w*(w+a) == n


def merge(intervals):
    pair = None
    for l, r in sorted(intervals):
        if pair is not None and l <= pair[1]+1:
            pair = pair[0], max(pair[1], r)
        else:
            if pair is not None:
                yield pair
            pair = l, r
    if pair is not None:
        yield pair


@dataclass(frozen=True)
class Profile:
    c: int
    d: int
    L: int
    x: int
    h: int
    residue: int

    def __post_init__(self):
        if not (self.d >= 2 and self.L > 4*self.c and self.L % 2 and
                0 <= self.h < self.c and 1-self.c <= self.x < self.c and
                0 <= self.residue < self.g):
            raise ValueError("parameters outside the ledger")

    @property
    def g(self):
        return modulus(self.d, self.L)

    @property
    def budget(self):
        return 2*(self.c-1+self.x)+1

    def cap(self):
        """Necessary pure counts only. -1 means that no count fits."""
        best = -1
        for i in (-1, 0, 1, 2):
            v = self.h-self.c*i
            q = (self.residue+i) % self.L
            left = 2*v+q
            if (1 <= q <= self.budget and left >= 1 and
                    v+q-1+(left == 2) <= self.c-1+self.x):
                best = max(best, q)
            if i in (0, 1):
                for extra in range(1, 63181):
                    u = (q-extra) % self.L
                    left = 2*v+u
                    if u <= self.budget and left >= 1 and v+u+(left == 2) <= self.x:
                        best = max(best, u)
        return best

    def compatible(self):
        f, g = (1-self.L)**2, self.g
        for i in (0, 1):
            v = self.h-self.c*i
            for s in range(max(0, -2*v), self.x-v+1):
                for a in (0, 1, 2):
                    if v+s+(a == 2)+(2*v+s+1 == 2) > self.x:
                        continue
                    need = (self.residue+i-s*f) % g
                    if any(w*(w+a) % g == need for w in range(g)):
                        yield i, s, a


class Cover:
    def __init__(self, c, d, L, x, h, residue, X, order=False):
        if X <= 0:
            raise ValueError("positive block endpoint required")
        self.profile = p = Profile(c, d, L, x, h, residue)
        self.g = p.g
        self.X = X
        self.scale, self.off = (2*c, 2*h) if order else (1, 0)
        self.lo = max(0, (X-self.off+self.scale-1)//self.scale)
        self.hi = (2*X-1-self.off)//self.scale
        self.mixed = tuple(p.compatible())
        if any(s >= 2*d for _, s, _ in self.mixed):
            raise ValueError("outside the sparse progression hypothesis")
        self.q = p.cap()
        self.pure = Pure(X, d, L, max(self.q, 0))

    def shifts(self, s):
        return sums(self.pure.n, self.profile.d, self.profile.L, s, 2*self.X+2)

    def contains(self, value):
        m, rem = divmod(value-self.off, self.scale)
        if rem or not self.lo <= m <= self.hi or m % self.g != self.profile.residue:
            return False
        if m < 2 or self.q >= 0 and self.pure.contains(m):
            return True
        return any(shape(m+i-z, a) for i, s, a in self.mixed for z in self.shifts(s))

    def raw(self):
        yield 0, 1
        if self.q >= 0:
            yield from self.pure.intervals()
        yield from self.mixed_points()

    def mixed_points(self):
        for i, s, a in self.mixed:
            for z in self.shifts(s):
                for w in range(1, isqrt(max(0, self.hi+i-z))+1):
                    m = z+w*(w+a)-i
                    if m > self.hi:
                        break
                    if m >= self.lo:
                        yield m, m

    def selected(self):
        for l, r in self.raw():
            start = max(self.lo, l)
            start += (self.profile.residue-start) % self.g
            for m in range(start, min(self.hi, r)+1, self.g):
                value = self.scale*m+self.off
                yield value, value

    def intervals(self):
        yield from merge(self.selected())
