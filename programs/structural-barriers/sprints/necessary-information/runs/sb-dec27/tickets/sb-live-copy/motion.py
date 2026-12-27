"""Unit moves of the quotient strip, narrow countdown and explicit label list."""

from dataclasses import dataclass
from itertools import chain, repeat
from random import Random


@dataclass(slots=True)
class Cell:
    kind: str
    bit: int = 0
    top: bool = False
    used: bool = False


class Reject(Exception):
    pass


class Head:
    """Only the emulator and preparation know positions and move totals."""

    def __init__(self, tape, start, stream):
        self.tape = tape
        self.pos = self.low = self.high = start
        self.stream = iter(stream)
        self.moves = 0

    @property
    def cell(self):
        return self.tape[self.pos]

    def step(self, d):
        assert d in (-1, 1)
        self.moves += 1
        self.pos += d
        assert 0 <= self.pos < len(self.tape)
        self.low = min(self.pos, self.low)
        self.high = max(self.pos, self.high)

    def zero(self):
        if next(self.stream, None) != 0:
            raise Reject

    def end(self):
        return next(self.stream, None) is None


def counter(width, v):
    assert v.bit_length() <= width
    return [Cell("base", top=(v == 0))] + [
        Cell("bit", (v >> j) & 1, j+1 == v.bit_length()) for j in range(width)
    ]


# Fixed control procedures. A top mark on the base indicates zero.
def decrement(h):
    assert h.cell.kind == "base" and not h.cell.top
    h.step(1)
    while h.cell.bit == 0:
        assert h.cell.kind == "bit"
        h.cell.bit = 1
        h.step(1)
    h.cell.bit = 0
    if h.cell.top:
        h.cell.top = False
        h.step(-1)
        h.cell.top = True
    while h.cell.kind != "base":
        h.step(-1)


def gap(h):
    while not h.cell.top:
        h.step(-1)
        while h.cell.kind == "strip":
            h.zero()
            h.step(-1)
        while h.cell.kind != "base":
            h.step(1)
        decrement(h)
    h.step(1)
    while h.cell.kind == "bit":
        h.step(1)
    while h.cell.kind == "tail":
        h.zero()
        h.step(1)


def fetch(h):
    # A separate track could overlap the counter. Here they are disjoint.
    h.step(1)
    while h.cell.kind == "bit" or h.cell.used:
        h.step(1)
    assert h.cell.kind == "label"
    b = h.cell.bit
    h.cell.used = True
    while h.cell.kind != "base":
        h.step(-1)
    return b


def countdown(h, with_list):
    while not h.cell.top:
        if not with_list or fetch(h):
            h.zero()
        decrement(h)


# End of control. Tests below may inspect all coordinates.
def gap_test(n, d, stream):
    b = n.bit_length()
    quotient, remainder = divmod(d, b)
    cells = ([Cell("left")] + [Cell("strip") for _ in range(b)]
             + counter(b, quotient) + [Cell("tail") for _ in range(remainder)]
             + [Cell("right")])
    h = Head(cells, b+1, stream)
    try:
        gap(h)
        accepted = h.end()
    except Reject:
        accepted = False
    assert h.moves <= 5*d + 3*b + 3
    return accepted, h.moves


def test_gaps():
    tests = 0
    for n in (7, 31, 255, 65535):
        lengths = set(range(min(n, 255)+1)) | {n, n-1, n//2}
        for d in sorted(lengths):
            ok, moves = gap_test(n, d, repeat(0, d))
            assert ok
            assert not gap_test(n, d, repeat(0, d+1))[0]
            tests += 2
            if d:
                assert not gap_test(n, d, repeat(0, d-1))[0]
                tests += 1
                for i in set((0, d//2, d-1)):
                    bad = chain(repeat(0, i), [1], repeat(0, d-i-1))
                    assert not gap_test(n, d, bad)[0]
                    tests += 1
        print("gap bound n, last length, moves", n, d, moves)
    print("gap inputs checked", tests)


def test_countdown():
    print("groups, bits, source span, source moves, literal simulation moves")
    for N in (7, 15, 31, 63, 127, 255):
        q = 8*N
        width = q.bit_length()
        original = Head(counter(width, q), 0, repeat(0, q))
        countdown(original, False)
        assert original.end() and original.moves <= 4*q
        rng = Random(N)
        H = [rng.randrange(2) for _ in range(N)]
        labels = [b for v in H for b in [v]*4 + [1-v]*4]
        tape = counter(width, q) + [Cell("label", b) for b in labels]
        sim = Head(tape, 0, repeat(0, 4*N))
        countdown(sim, True)
        assert sim.end() and all(c.used for c in tape if c.kind == "label")
        assert sim.moves == original.moves + 2*q*width + q*(q+1)
        assert [c.bit for c in tape if c.kind == "label"][::8] == H
        print(N, q, original.high-original.low+1, original.moves, sim.moves)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test_gaps()
    test_countdown()
