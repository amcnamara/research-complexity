"""One permutation per binary seed, as in walk.md. No table or group enumeration."""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-density"))
from generators import degree, perm, SIDE_MIN, special


def multiply(h, x, y):
    """Recursive quadratic tower, h a power of two, trace-one element 2^(h-1)."""
    if h == 1:
        return x & y
    m = h//2
    mask = (1 << m)-1
    a, b = x & mask, x >> m
    c, d = y & mask, y >> m
    ac = multiply(m, a, c)
    bd = multiply(m, b, d)
    low = ac ^ multiply(m, bd, 1 << (m-1))
    high = ac ^ multiply(m, a ^ b, c ^ d)
    return low ^ (high << m)


def translation(length, h, seed):
    """AGHP powering construction. The first position uses x^0."""
    x, y = divmod(seed, 1 << h)
    v = 1
    out = 0
    for i in range(length):
        out |= ((v & y).bit_count() & 1) << i
        v = multiply(h, v, x)
    return out


def base(u):
    """Bits per base letter and the integer J with operator norm <= 1 - 1/J."""
    d = degree(u)
    c = d.bit_length()
    n0 = special(SIDE_MIN)
    # The finite initial list has words of length at most u^3 by adjacent sorting.
    B = u**3 if u < n0 else 2*n0**3
    return c, 8*d*(1 << (2*c))*B**2


@dataclass(frozen=True)
class Layout:
    c: int           # bits per base letter
    length: int      # base letters per coordinate
    width: int       # number of coordinates
    h: int           # translation field dimension, zero for direct powers
    rounds: int      # cycles through all coordinates

    @property
    def initial(self):
        return self.c*self.length*self.width

    @property
    def bits(self):
        return self.initial+2*self.h*self.width*self.rounds

    def letters(self, seed):
        """Unused high bits only repeat a complete list."""
        stride = self.c*self.length
        state = seed & ((1 << self.initial)-1)
        seed >>= self.initial
        for _ in range(self.rounds):
            for i in range(self.width):
                coordinate = state >> (stride*i)
                for _ in range(self.length):
                    yield coordinate & ((1 << self.c)-1)
                    coordinate >>= self.c
                if self.h:
                    seed, index = divmod(seed, 1 << (2*self.h))
                    state ^= translation(self.initial, self.h, index)


def wide_layout(c, J, s, h, rounds):
    return Layout(c, J*h, s, h, rounds)


def wide_bound(plan):
    s, h = plan.width, plan.h
    assert h >= 1 and s >= 2
    # 'length' steps must give a norm <= 2^(-h) per coordinate.
    lam = Q(plan.initial, 1 << h)
    if lam >= 1:
        return Q(1)
    return min(Q(1), ((1 + s + s*(s-1)//2)*lam**(s-1))**plan.rounds)


def schedule(c, J, q):
    """A computed bound for every q. The much larger wide regime is asymptotic."""
    direct = Layout(c, q//c, 1, 0, 1)
    simple_error = Q(J-1, J)**direct.length
    best = None
    s = 2
    while True:
        h = 1 << (s*s.bit_length()-1).bit_length()
        rounds = (q-c*J*s*h)//(2*s*h)
        if rounds < s:
            break
        best = wide_layout(c, J, s, h, rounds)
        s += 1
    if best is not None:
        err = wide_bound(best)
        if err < simple_error:
            return best, err
    return direct, simple_error


@lru_cache(maxsize=128)
def recipe(u, q):
    return schedule(*base(u), q)


def seed_perm(u, q, seed):
    """Product of the operators in chronological order, new factors on the left."""
    assert 0 <= seed < 1 << q
    layout, _ = recipe(u, q)
    d = degree(u)
    p = tuple(range(u))
    for i in layout.letters(seed):
        if i < d:
            a = perm(u, i)
            p = tuple(a[x] for x in p)
    return p
