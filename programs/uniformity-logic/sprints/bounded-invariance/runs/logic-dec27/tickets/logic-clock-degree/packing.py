"""Binary replay for a blank source allowing any joint write and independent stay/right.

Only the driver indexes the input. The control operates on fixed-size blocks.
Run tests.py with assertions enabled.
"""
from dataclasses import dataclass
from math import isqrt, prod

O, U, F, E = range(4)  # old, selected old, fresh side, selected corner
TIMER, HISTORY = range(2)


def width(n):
    return (n - 1).bit_length()


@dataclass(frozen=True)
class Layout:
    c: int
    q: int
    alph: tuple

    def __post_init__(self):
        assert self.c > 0 and self.q > 0 and self.alph and min(self.alph) > 0

    @property
    def k(self):
        return len(self.alph)

    @property
    def Z(self):
        return prod(self.alph)

    @property
    def w(self):
        return self.c * self.q**2

    @property
    def tags(self):
        return 1 + (self.Z << self.k)

    @property
    def widths(self):
        return (self.q, width(self.q), width(self.tags),
                *([width(self.w + 1)] * self.k), width(self.Z**self.w))

    @property
    def p(self):
        return max(3, self.q, isqrt(sum(self.widths) + 2) + 1)

    @property
    def b(self):
        return 3 + max(self.p, sum(self.widths))

    def live(self, role, r):
        return self.c * (self.q**2, self.q**2, self.q*r, r*r)[role]

    def hr(self, t):
        i, u = divmod((t+1).bit_length()-1, self.q)
        return i+1, u+1

    def paid(self, h):
        D = 1 << self.p
        return D + self.b * sum(j*j * D**(j+1) for j in range(1, h+1))

    def size(self, t):
        h, _ = self.hr(t)
        return self.paid(h) + self.b*h*h*(t+1)


def choose(c, alph, rho):
    """Positive rational strictly above the threshold. Use exact integers."""
    a, d = rho.numerator, rho.denominator
    if a <= d or (1 << (a*a)) <= prod(alph)**(c*d*d):
        raise ValueError("insufficient slack")
    q = 1
    while True:
        l = Layout(c, q, alph)
        if l.p * d < q * a:
            return l
        q += 1


class Reject(Exception):
    pass


def require(condition):
    if not condition:
        raise Reject


class Driver:
    def __init__(self, word, layout):
        self.word = word
        self.b = layout.b
        self.lead = self.trail = self.peak = 0  # both just off left marker
        self.first_peak = 0

    def check(self, before):
        gap = self.lead - self.trail
        assert 0 <= gap <= (before + 1).bit_length()**2
        if gap > self.peak:
            self.first_peak, self.peak = self.lead, gap

    def header(self, D):
        self.lead = self.trail = min(D, len(self.word))
        self.check(0)
        require(self.word[:D] == "0"*D)

    def block(self, solo=False):
        pos, lag = self.lead, self.trail
        self.lead = min(pos + self.b, len(self.word))
        if not solo:
            self.trail += self.lead - pos
        self.check(pos)  # includes a partial block ending on the marker
        require(self.lead == pos + self.b)
        new = int(self.word[pos:self.lead], 2)
        if solo:
            return new
        return int(self.word[lag:self.trail], 2), new

    def eof(self):
        return self.lead == len(self.word)


def digits(x, alph):
    for a in alph:
        x, digit = divmod(x, a)
        yield digit
    require(x == 0)


def verify(l, read):
    q, D, fields = l.q, 1 << l.p, l.widths
    k, Z, alph, tags = l.k, l.Z, l.alph, l.tags
    base = 1 << (l.b - 3)

    def split(block):
        header, payload = divmod(block, base)
        kind, role = divmod(header, 4)
        return kind, role, payload

    def zero(role):
        require(read.block(solo=True) == role * base)

    def phase(first, grow):
        carry, full = 1, True
        while True:
            a, b = first
            _, role, x = split(a)
            kind, newrole, y = split(b)
            selected = role & 1
            require(kind == TIMER and newrole == (selected if grow else role))
            if selected and not grow:
                carry, target = divmod(x + carry, D)
                require(y == target)
                full &= y == D-1
            else:
                require(y == 0)
            if selected and grow:
                zero(F)
                zero(F)
            if role == E:
                break
            first = read.block()
        if grow:
            zero(E)
            return False
        return full

    def decode(x, role):
        values = []
        for w in fields:
            x, digit = divmod(x, 1 << w)
            values.append(digit)
        time, u, tag, *offsets, rank = values
        r = u+1
        require(x == 0 and r <= q and tag < tags)
        live = l.live(role, r)
        require(max(offsets) <= live and rank < Z**live)
        require((role & 1) or time == 0)
        return time, r, tag, offsets, rank

    def history(first, initial, r):
        seen = [False] * k
        incoming = [False] * k
        carry, tag, start = 1, None, True
        while True:
            a, b = first
            _, role, x = split(a)
            kind, newrole, y = split(b)
            require(kind == HISTORY and newrole == role)
            time, res, code, marks, rank = decode(y, role)
            if r is None:
                r = res
            if tag is None:
                tag = code
            require(res == r and code == tag)
            if initial:
                oldtime = 0
            else:
                oldtime, _, instruction, oldmarks, oldrank = decode(x, role)
                symbol, move = divmod(instruction - 1, 1 << k)
                write = tuple(digits(symbol, alph))
            if role & 1:
                carry, target = divmod(oldtime + carry, 1 << q)
                require(time == target)
            for col in range(1, l.live(role, r)+1):
                rank, joint = divmod(rank, Z)
                if not initial:
                    oldrank, oldjoint = divmod(oldrank, Z)
                    old = tuple(digits(oldjoint, alph))
                for j, value in enumerate(digits(joint, alph)):
                    mark = marks[j] == col
                    if mark:
                        require(not seen[j])
                        seen[j] = True
                    if initial:
                        require(value == 0 and mark == start)
                    else:
                        here, right = oldmarks[j] == col, (move >> j) & 1
                        require(value == (write[j] if here else old[j]))
                        require(mark == (incoming[j] or (here and not right)))
                        incoming[j] = here and right
                start = False
            if role == E:
                break
            first = read.block()
        require(all(seen) and not any(incoming) and not carry)
        if tag == 0:
            require(time.bit_length() == r and read.eof())
        return r, tag == 0

    read.header(D)
    zero(E)
    lap, full = 0, False
    while True:
        first = read.block()
        if full and lap == D-1:
            if split(first[1])[0] == HISTORY:
                r, stop = history(first, True, None)
                break
            full = phase(first, True)
            lap = 0
        else:
            lap += int(full)
            full = phase(first, False)
    while not stop:
        r, stop = history(read.block(), False, r)
