"""Compare the source and the grouped feed from row scan to next column bit.

Use the published single-head emulator and countdown. No numerical position,
length or movement total is available inside the procedures.
"""

from dataclasses import replace
from itertools import product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sb-live-copy"))
from motion import Cell, Head, Reject, decrement  # noqa: E402


def order(a, seed):
    n = (1 << (a-1)) - 1
    s = n//2
    rng = Random(seed)
    tail = [b for _ in range(n-s) for b in rng.sample([0, 1], 2)]
    return [1, 0] + [1]*s + [0]*s + tail


def prepare(a, mask):
    groups = 1 << (a-1).bit_length()
    r = groups.bit_length()-1
    width = (1 << a)//groups
    tape = []
    for i in range(groups):
        tape.append(Cell("left"))
        tape.extend(Cell("row", x) for x in mask[i*width:(i+1)*width])
        # Local number of remaining slots has two low zero bits. Its
        # high r bits count regions strictly following this region.
        tape.extend((Cell("base"), Cell("bit"), Cell("bit")))
        tape.extend(Cell("pending") for _ in range(a-r))
        tape.extend(Cell("bit", ((groups-1-i) >> j) & 1) for j in range(r))
        tape.append(Cell("right"))
    return tape + [Cell("end")]


class Monitor(Head):
    def __init__(self, tape, stream):
        super().__init__([replace(c) for c in tape], 0, stream)
        self.trace = []
        self.side = self.checked = self.virtual = 0

    def step(self, d):
        self.trace.append(d)
        super().step(d)

    def trip(self, d):
        self.side += 1
        super().step(d)

    def check_zero(self):
        self.checked += 1
        self.zero()

    def bit(self, fill=False):
        b = 0 if fill else next(self.stream, None)
        if b is None:
            raise Reject
        self.trace.append(("read", b))
        return b

    def countdown_bit(self, grouped):
        self.virtual += 1
        if self.bit(grouped):
            raise Reject


# Control procedures start here. A cell's used flag marks the detour
# origin or a scratch tally. The source is suspended during the detour.
def visit(h):
    h.cell.used = True
    h.trip(1)
    while h.cell.kind != "end":
        if h.cell.kind == "row" and h.cell.bit:
            for _ in range(4):
                h.check_zero()
        h.trip(1)
    while not h.cell.used:
        h.trip(-1)
    h.cell.used = False


def seek(h, direction, kind):
    while h.cell.kind != kind:
        h.step(direction)


def init_counter(h):
    h.step(1)
    while h.cell.kind == "row":
        h.cell.used = True
        h.step(1)
    assert h.cell.kind == "base"
    while True:
        h.step(1)
        while h.cell.kind == "bit":
            h.step(1)
        if h.cell.kind == "right":
            break
        seek(h, -1, "left")
        odd = False
        h.step(1)
        while h.cell.kind == "row":
            if h.cell.used:
                h.cell.used = odd
                odd = not odd
            h.step(1)
        seek(h, 1, "pending")
        h.cell.kind = "bit"
        h.cell.bit = int(odd)
        seek(h, -1, "base")
    # Mark the most significant one, or the base if all zero.
    h.step(-1)
    while h.cell.kind != "base" and not h.cell.bit:
        h.step(-1)
    h.cell.top = True
    seek(h, -1, "base")


def run(h, grouped):
    sign = None
    while sign is None:
        while h.cell.kind != "row":
            if h.cell.kind == "end":
                raise Reject
            h.step(1)
        inserted = grouped and not h.cell.bit
        for j in range(2):
            b = h.bit(inserted)
            if b != h.bit(inserted) or (b and sign is not None):
                raise Reject
            if b:
                sign = j
        if sign is None:
            h.step(1)
    if grouped:
        visit(h)
    init_counter(h)
    while not h.cell.top:
        h.countdown_bit(grouped)
        decrement(h)
    return sign, h.bit()


# External checks. Compare every source displacement and fresh request,
# the exit position, all tape cells and the next bit at the boundary.
def check(a):
    mask = order(a, a+74)
    tape = prepare(a, mask)
    live = [i for i, flag in enumerate(mask) if flag]
    selected = live if a <= 7 else sorted(set(live[:2]+live[-2:]+[live[len(live)//2]]))
    tested = max_source = max_total = 0
    for q, sign, next_bit in product(selected, range(2), range(2)):
        raw = [0]*(4*len(mask))
        i = 4*q + 2*sign
        raw[i] = raw[i+1] = 1
        prefix = [raw[4*j+k] for j in live for k in range(4)]
        full = Monitor(tape, raw + [next_bit])
        grouped = Monitor(tape, prefix + [next_bit])
        assert run(full, False) == run(grouped, True) == (sign, next_bit)
        assert full.end() and grouped.end()
        assert full.trace == grouped.trace and full.tape == grouped.tape
        assert full.pos == grouped.pos
        assert full.virtual == grouped.virtual == 4*(len(mask)-1-q)
        assert grouped.checked == 4*sum(mask[q+1:])
        where = [i for i, c in enumerate(tape) if c.kind == "row"][q]
        assert grouped.side == 2*(len(tape)-1-where)
        assert grouped.moves == full.moves + grouped.side
        max_source = max(max_source, full.moves)
        max_total = max(max_total, grouped.moves)
        tested += 1
    return tested, max_source, max_total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("a, tests, max source moves, max grouped moves through first column bit")
    for a in (3, 4, 5, 6, 7, 8, 10, 12):
        print(a, *check(a))
