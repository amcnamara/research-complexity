"""Binary two-head control for a concrete source, and separate test encoders.

The source has one blank tape, one state allowing STOP, stay, right, or
legal left. Every cell is blank. A mark records the source head. c = 1.
Run square_tests.py for the checks. Position arithmetic lives in the driver.
"""
from dataclasses import dataclass

P = 3
D = 2**P
B = 6 + P
TIMER, STOP, STAY, RIGHT, LEFT = range(5)


class Reject(Exception):
    pass


def require(test, reason):
    if not test:
        raise Reject(reason)


@dataclass(frozen=True)
class Block:
    end: bool
    flag: bool
    head: bool
    tag: int
    digit: int


def decode(bits):
    x = int(bits, 2)
    return Block(bool(x & 256), bool(x & 128), bool(x & 64), (x >> P) & 7, x % D)


class Heads:
    """Drive b simultaneous bit moves or b leader-only moves, stopping at EOF.

    The first synchronous move off the left marker is implicit. Offsets count
    real bits consumed, so offset n already denotes the right marker. On each
    chunk the largest gap is the last one. Check against even the length seen
    BEFORE the first bit. The assertions, peak and offsets are instrumentation
    only. Fragment tests start mid-protocol and skip the prefix assertion.
    """
    def __init__(self, bits, *, fragment_width=0):
        self.bits = bits
        self.front = self.peak = fragment_width
        self.back = 0
        self.fragment = bool(fragment_width)

    def read(self, n, pair):
        old, new = self.back, self.front
        self.front = min(new + n, len(self.bits))
        if pair:
            self.back += self.front - new
        gap = self.front - self.back
        self.peak = max(self.peak, gap)
        assert 0 <= self.back <= self.front <= len(self.bits)
        if not self.fragment:
            assert self.peak <= (new + 1).bit_length() ** 2
        require(self.front == new + n, "short")
        return self.bits[old:self.back], self.bits[new:self.front]

    def pair(self):
        a, b = self.read(B, True)
        return decode(a), decode(b)

    def extra(self):
        return decode(self.read(B, False)[1])

    def eof(self):
        return self.front == len(self.bits)


def clock_block(end, flag, digit=0):
    return Block(end, flag, False, TIMER, digit)


def advance(heads):
    """One timer row pair. The fixed lap state is handled by verify."""
    carry = 1
    full = True
    while True:
        a, b = heads.pair()
        digit = 0
        if a.flag:
            carry, digit = divmod(a.digit + carry, D)
            full &= digit == D - 1
        require(b == clock_block(a.end, a.flag, digit), "timer")
        if a.end:
            return bool(carry), full


def grow(heads, pair):
    """From an already verified timer end. The first pair has been read."""
    while True:
        a, b = pair
        require(b == clock_block(False, a.flag), "copy")
        if a.flag:
            for _ in range(2):
                require(heads.extra() == clock_block(False, False), "extra")
        if a.end:
            require(heads.extra() == clock_block(True, True), "last")
            return
        pair = heads.pair()


def history(heads, pair):
    """Enter on a pair starting the first history row. No row index."""
    initial = True
    while True:
        action = pair[0].tag
        tag = pair[1].tag
        require(tag in (STOP, STAY, RIGHT, LEFT), "tag")
        carry = 1
        first = True
        previous_old = previous_new = seen = False
        while True:
            a, b = pair
            require(a.end == b.end and a.flag == b.flag, "shape")
            require(b.tag == tag, "choice")
            digit = 0
            if a.flag:
                carry, digit = divmod(carry + (0 if initial else a.digit), 2)
            require(digit == b.digit, "time")
            if initial:
                require(b.head == first, "initial")
            elif action == STAY:
                require(b.head == a.head, "stay")
            elif action == RIGHT:
                require(not (a.end and a.head), "right exit")
                require(b.head == previous_old, "right update")
            else:
                assert action == LEFT
                require(not (first and a.head), "left exit")
                if not first:
                    require(previous_new == a.head, "left update")
                if a.end:
                    require(not b.head, "last mark")
            require(not (seen and b.head), "two marks")
            seen |= b.head
            first = False
            previous_old, previous_new = a.head, b.head
            if a.end:
                require(not carry, "overflow")
                require(seen, "missing mark")
                break
            pair = heads.pair()
        if tag == STOP:
            require(b.digit == 1, "top bit")
            require(heads.eof(), "suffix")
            return
        initial = False
        pair = heads.pair()


def verify(heads):
    """Only this routine and its callees define the finite control."""
    require(heads.read(D, True)[1] == "0" * D, "header")
    require(heads.extra() == clock_block(True, True), "first")
    while True:
        lap = 0
        full = False
        while lap != D - 1 or not full:
            wrap, full = advance(heads)
            if wrap:
                lap += 1
        pair = heads.pair()
        if pair[1].tag == TIMER:
            grow(heads, pair)
        else:
            return history(heads, pair)


# The rest generates input words by closed formulas. No calls from verify.
def height(t):
    return (t + 1).bit_length()


def paid(h):
    return D + B * sum(j*j * D**(j+1) for j in range(1, h+1))


def size(t):
    h = height(t)
    return paid(h) + B * h*h * (t+1)


def row(h, tag, mark, clock):
    # Selected offsets i(2h-i) grow by 2i per new level.
    radix = D if tag == TIMER else 2
    digits = {i*(2*h-i): (clock // radix**i) % radix for i in range(h)}
    return "".join(f"{int(i == h*h-1)}{int(i in digits)}{int(i == mark)}"
                   f"{tag:03b}{digits.get(i, 0):03b}" for i in range(h*h))


def phase(h):
    return "".join(row(h, TIMER, -1, r) for r in range(D**h)) * D


def prefix(h):
    return "0" * D + "".join(phase(j) for j in range(1, h+1))


def trace(h, moves):
    parts = []
    mark = 0
    for time, move in enumerate(moves + (STOP,), 1):
        parts.append(row(h, move, mark, time))
        mark += (move == RIGHT) - (move == LEFT)
    return "".join(parts)
