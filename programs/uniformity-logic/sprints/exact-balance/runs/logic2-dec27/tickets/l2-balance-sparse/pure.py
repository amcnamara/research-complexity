"""The pure cover. All sizes are integers. X sets an upper bound 2X on M."""
from dataclasses import dataclass


def weight(z, p, limit):
    """Base 2**p digit sum, with early exit if it exceeds limit."""
    result = 0
    while z and result <= limit:
        j = (z.bit_length()-1)//p*p
        digit = z >> j
        result += digit
        z -= digit << j
    return result


def light_in(lo, hi, p, r, q):
    """Does [lo,hi] contain an integer with a light low block of r digits?"""
    assert 0 <= lo <= hi
    bits = p*r
    if lo >> bits != hi >> bits:  # the next block begins with a zero residue
        return True
    mask = (1 << bits)-1
    a, b = lo & mask, hi & mask
    if weight(a, p, q) <= q:
        return True
    if a == b:
        return False
    j = ((a ^ b).bit_length()-1)//p
    # Keep the common prefix, raise the first differing digit of a by one,
    # and take all subsequent digits zero. No carry leaves that digit.
    return weight(a >> (p*j), p, q)+1 <= q


def lights(p, r, q):
    """All residues of weight at most q, each once, in increasing order."""
    # Add units from high positions down. Every subtree at position i
    # fills only digits at i or lower, so the traversal is ordered.
    yield 0
    stack = [(0, r-1, 0, q, 0)]
    while stack:
        z, last, run, left, pos = stack.pop()
        if not left or pos > last:
            continue
        stack.append((z, last, run, left, pos+1))
        count = run+1 if pos == last else 1
        if count < (1 << p):
            w = z+(1 << (p*pos))
            yield w
            stack.append((w, pos, count, left-1, 0))


def bands(top, unit, p, r, q, radius):
    """Inclusive intervals, possibly overlapping, up to top-1."""
    b = 1 << (p*r)
    largest = (top-1)//unit + radius
    for high in range(largest//b+1):
        for low in lights(p, r, q):
            z = high*b+low
            if z > largest:
                break
            yield max(0, unit*(z-radius)), min(top, unit*(z+radius+1))-1


def scales(n, p, q):
    """Empty means use a full cover. Avoid building a huge constant needlessly."""
    factor = 4*p
    denom = 1
    for _ in range(2*q+1):
        denom *= factor
        if denom > n:
            return
    r = n//denom
    for _ in range(2*q+1):
        yield r
        r *= factor


@dataclass(frozen=True)
class Pure:
    X: int
    d: int
    L: int
    q: int

    @property
    def p(self):
        return 2*self.d

    @property
    def n(self):
        return ((2*self.X+2).bit_length()+self.p-1)//self.p

    @property
    def radius(self):
        coeff = (self.p+8) << (self.p-1)
        return self.q*(coeff+self.p+1)+63182

    def units(self):
        for r in scales(self.n, self.p, self.q):
            yield r, self.L**2 << (self.p*(self.n-2*r))

    def contains(self, m):
        if not 0 <= m < 2*self.X:
            return False
        empty = True
        for r, unit in self.units():
            empty = False
            k = m//unit
            if light_in(max(0, k-self.radius), k+self.radius, self.p, r, self.q):
                return True
        return empty

    def intervals(self):
        top = 2*self.X
        if self.n < (4*self.p) or not next(self.units(), None):
            yield 0, top-1
            return
        for r, unit in self.units():
            if 2*self.radius+1 >= 1 << (self.p*r):
                yield 0, top-1
                return
            yield from bands(top, unit, self.p, r, self.q, self.radius)
