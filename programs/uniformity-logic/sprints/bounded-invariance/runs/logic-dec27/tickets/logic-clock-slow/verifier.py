"""A binary specialization of the halving construction.

One blank tape, one state allowing stay, right or STOP, multiplier 1.
Four-bit blocks. D=4. Any fixed positive depth of iterated bit lengths.
Only Heads has access to offsets, word length and monitoring assertions.
"""
X, V, U, END = range(4)
D = 4
B = 4
LAPS = D**3
HEADER = "0" * LAPS


class Reject(Exception):
    pass


def require(test, message):
    if not test:
        raise Reject(message)


class Heads:
    """Offsets count bits already crossed. The first joint move off the
    left marker is implicit. Offset m is on the right marker. At most one
    chunk is read per call, in bit order. On EOF stop both immediately.
    Each peak is compared even to the cap BEFORE the chunk. Fragment tests
    use the physical old row as context, omitting the timers and this check.
    """
    def __init__(self, bits, depth=1, old=0):
        self.bits = bits
        self.depth = depth
        self.lead = self.peak = old
        self.rear = 0
        self.fragment = old != 0

    def header(self):
        n = min(len(HEADER), len(self.bits))
        self.lead = self.rear = n
        require(self.bits[:n] == HEADER, "header")
        self.check_gap()

    def check_gap(self):
        gap = self.lead - self.rear
        assert 0 <= gap and self.lead <= len(self.bits)
        h = (self.lead + 1).bit_length()
        f = h
        for _ in range(self.depth):
            f = f.bit_length()
        assert gap <= h*f
        self.peak = max(self.peak, gap)

    def pair(self):
        # A joint chunk preserves the gap, also on partial reads.
        i, j = self.rear, self.lead
        if j+B > len(self.bits):
            self.rear += len(self.bits)-j
            self.lead = len(self.bits)
            raise Reject("short pair")
        self.rear += B
        self.lead += B
        return int(self.bits[i:i+B], 2), int(self.bits[j:j+B], 2)

    def extra(self):
        j = self.lead
        self.lead = min(j+B, len(self.bits))
        gap = self.lead-self.rear
        self.peak = max(self.peak, gap)
        if not self.fragment:
            h = (j + 1).bit_length()
            f = h
            for _ in range(self.depth):
                f = f.bit_length()
            assert gap <= h*f
        require(self.lead == j+B, "short insert")
        return int(self.bits[j:j+B], 2)

    def eof(self):
        return self.lead == len(self.bits)


def timer(heads):
    """Called after the zero row at any level. The lap is a fixed state."""
    lap = 0
    full = False
    while not (lap == LAPS-1 and full):
        carry, full = 1, True
        while True:
            a, b = heads.pair()
            shape, x = divmod(a, D)
            digit = 0
            if shape != X:
                carry, digit = divmod(x+carry, D)
                full &= digit == D-1
            require(b == shape*D + digit, "timer")
            if shape == END:
                break
        lap += carry


def plan(heads, first_pair, depth):
    """Old timer, then consecutive equal-width planning rows. Each first
    round gets a virtual token. At END ignore parity if output is empty.
    """
    rise = True
    pair = first_pair
    for stage in range(depth):
        first = True
        while True:
            odd = first
            kept = marked_one = False
            while True:
                if pair is None:
                    pair = heads.pair()
                a, b = pair
                pair = None
                shape = a // D
                selected = shape >= U
                if first:
                    active = selected if stage == 0 else not (a & 1)
                    marked = False
                else:
                    active = bool(a & 2)
                    marked = not (a & 1)
                    if selected and not marked and not marked_one:
                        marked_one = marked = True
                keep = odd and active
                odd ^= active
                kept |= keep
                # Planning payload: active flag, complemented tally bit.
                require(b == D*shape + 2*keep + (not marked), "plan")
                if shape == END:
                    break
            require(first or marked_one, "no tally slot")
            if not kept:
                break
            rise &= not odd
            first = False
    return rise


def grow(heads, rise):
    """All insertions are determined by the old checked planning row."""
    skipped = False
    while True:
        a, b = heads.pair()
        shape = a // D
        require(b == D*min(shape, U), "copy")
        if shape >= U:
            if rise:
                require(heads.extra() == 0, "rise insert")
            if not (a & 1):
                if skipped:
                    require(heads.extra() == 0, "tally insert")
                skipped = True
        if shape == END:
            require(skipped, "no mark")
            require(heads.extra() == V*D, "append V")
            require(heads.extra() == END*D, "append END")
            return


def history(heads, pair):
    """Groups 0,1,2,3,4 mean unselected, U0, U1, END0, END1. The
    remainder mod 3 means absent, continue, or STOP at the one head.
    V and X need no distinction after the switch. A continuation can
    legally choose either stay or right, certified by the new mark.
    """
    initial = True
    while True:
        first = True
        previous = False
        seen = stop = False
        carry = 1
        while True:
            a, b = pair
            if initial:
                shape = a // D
                selected, end = shape >= U, shape == END
                old_mark, digit = False, 0
            else:
                group, tag = divmod(a, 3)
                selected, end = group > 0, group >= 3
                old_mark, digit = tag != 0, int(group in (2, 4))
            expected = 0
            if selected:
                carry, digit = divmod(digit+carry, 2)
                expected = 1 + 2*end + digit
            group, tag = divmod(b, 3)
            require(group == expected, "shape or time")
            if initial:
                require((tag != 0) == first, "initial")
            if tag:
                require(not seen, "two heads")
                require(initial or old_mark or previous, "motion")
                seen, stop = True, tag == 2
            previous = old_mark
            first = False
            if end:
                require(not carry, "overflow")
                require(seen, "missing head")
                break
            pair = heads.pair()
        if stop:
            require(digit == 1, "top bit")
            require(heads.eof(), "suffix")
            return
        initial = False
        pair = heads.pair()


def verify(heads, depth=1):
    """The loop over depth can be unrolled. No unbounded control state."""
    heads.header()
    require(heads.extra() == END*D, "first")
    while True:
        timer(heads)
        pair = heads.pair()
        # First U or END is retained in the first halving, with no tally,
        # giving 11 or 15. Initial history starts with 7, 8, 13 or 14.
        if pair[1] in (11, 15):
            grow(heads, plan(heads, pair, depth))
        else:
            return history(heads, pair)
