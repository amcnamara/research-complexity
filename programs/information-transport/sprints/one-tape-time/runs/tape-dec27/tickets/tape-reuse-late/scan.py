"""Head-by-head replay of the unary late-shift controls. Python 3.10+."""

from itertools import product
from typing import NamedTuple


class Cell(NamedTuple):
    x: int = 0
    y: int = 0
    anchor: bool = False
    pending: bool = False


class Abort(Exception):
    """This path does not certify either bit."""


class Tape:
    def __init__(self, word):
        self.word = word
        self.cursor = self.head = self.steps = self.moves = 0
        self.work = {}

    @property
    def bit(self):
        return self.word[self.cursor] if self.cursor < len(self.word) else None

    @property
    def cell(self):
        return self.work.get(self.head, "_")

    def step(self, direction=0, read=False, write=None):
        assert direction in (-1, 0, 1)
        if read and self.bit is None:
            raise Abort
        if write is not None:
            self.work[self.head] = write
        self.steps += 1
        self.moves += abs(direction)
        self.head += direction
        self.cursor += read

    def require(self, bit):
        if self.bit != bit:
            raise Abort

    def first(self):
        while self.cell != "L":
            self.step(-1)
        self.step(1)

    def find_anchor(self):
        while not isinstance(self.cell, Cell) or not self.cell.anchor:
            self.step(-1)

    def header(self):
        self.require("1")
        self.step(1, write="L")
        while self.bit == "1":
            self.step(1, read=True, write=Cell())
        self.require("0")
        self.step(read=True, write="R")

    def data_bit(self):
        if self.bit is None:
            raise Abort
        return int(self.bit)

    def align(self, mode, branch):
        if mode == "early":
            while self.bit == "1":
                self.step(-1, read=True)
                if self.cell == "L":
                    raise Abort
            self.require("0")
            self.step(-1, read=True)
        else:
            # External enumeration of branch decisions. On tape the machine
            # chooses "continue left" or "stop" each time, with no counter.
            for _ in range(branch):
                self.step(-1)
                if self.cell == "L":
                    raise Abort
            self.step(-1)
        if self.cell == "L":
            raise Abort
        self.step(write=self.cell._replace(anchor=True))

        self.first()
        while self.cell != "R":
            self.step(1, read=True, write=self.cell._replace(x=self.data_bit()))
        self.find_anchor()
        self.step(1)
        while True:
            if self.cell == "R":
                self.first()
            stop = self.cell.anchor
            self.step(0 if stop else 1, read=True,
                      write=self.cell._replace(y=self.data_bit()))
            if stop:
                return

    def selector(self, exact):
        self.step(1)
        while self.cell != "R":
            self.require("1")
            self.step(1, read=True)
        self.find_anchor()
        while self.bit == "1":
            if exact:
                raise Abort
            self.step(-1, read=True)
            if self.cell == "L":
                raise Abort
            self.step(write=self.cell._replace(pending=True))
        self.require("0")
        self.step(read=True)
        self.require(None)

    def delayed(self):
        self.require(None)
        while True:
            self.first()
            while self.cell != "R" and not self.cell.pending:
                self.step(1)
            if self.cell == "R":
                break
            self.step(write=self.cell._replace(pending=False))
            self.first()
            carry = self.cell.y
            while self.cell != "R":
                self.step(1)
            self.step(-1)
            while self.cell != "L":
                new = self.cell._replace(y=carry)
                carry = self.cell.y
                self.step(-1, write=new)
        self.step(-1)
        parity = 0
        while self.cell != "L":
            parity ^= self.cell.x & self.cell.y
            self.step(-1)
        return parity

    def one_hot(self):
        self.first()
        seen = False
        while self.cell != "R":
            x = self.data_bit()
            if x and seen:
                raise Abort
            seen |= bool(x)
            self.step(1, read=True, write=self.cell._replace(x=x))
        if not seen:
            raise Abort
        self.first()
        while self.cell != "R":
            self.step(1, read=True, write=self.cell._replace(y=self.data_bit()))
        self.step(-1)
        while not self.cell.x:
            self.step(-1)
        while self.bit == "1":
            self.step(1, read=True)
            if self.cell == "R":
                self.first()
            if self.cell.x:
                raise Abort
        self.require("0")
        self.step(read=True)
        self.require(None)
        return self.cell.y


def run(word, mode, branch=0):
    tape = Tape(word)
    assert mode in ("early", "exact", "menu", "late", "hot")
    assert not branch or mode in ("exact", "menu")
    try:
        tape.header()
        if mode == "hot":
            value = tape.one_hot()
        else:
            tape.align(mode, branch)
            if mode != "early":
                tape.selector(mode == "exact")
            value = tape.delayed()
    except Abort:
        value = None
    assert tape.moves <= tape.steps
    return value, tape.steps


def reference(word, early):
    m = word.find("0")
    if m < 1:
        return None
    data = word[m+1:]
    field = data[:-2*m] if early else data[2*m:]
    xy = data[-2*m:] if early else data[:2*m]
    s = len(field)-1
    if len(xy) != 2*m or not 0 <= s < m or field != "1"*s + "0":
        return None
    bit = sum(int(xy[i]) * int(xy[m+(i+s) % m]) for i in range(m)) % 2
    return bit, s, xy[:m].count("1") == 1


def test_word(word):
    n = len(word)
    for mode in ("early", "hot", "late", "exact", "menu"):
        ref = reference(word, mode == "early")
        choices = range(max(1, word.find("0")+2)) if mode in ("exact", "menu") else [0]
        for t in choices:
            bit, cost = run(word, mode, t)
            ok = ref is not None
            if ok:
                value, s, hot = ref
                ok = {"hot": hot, "exact": t == s, "menu": t <= s}.get(mode, True)
            assert bit == (value if ok else None), (word, mode, t)
            residual = s-t if ok and mode in ("menu", "late") else 0
            assert cost <= 20*(n+1)*(1+residual), (word, mode, t, cost)


def menu_ranks(m):
    # A fixed menu of B realizable anchors, balanced over all m shifts.
    for b in range(1, m+1):
        starts = [j*m//b for j in range(b+1)]
        residuals = sorted(r for i, j in zip(starts, starts[1:]) for r in range(j-i))
        assert residuals == [k//b for k in range(m)]


if __name__ == "__main__":
    for n in range(12):
        for data in product("01", repeat=n):
            test_word("".join(data))
    print("all binary words through length 11")
    for m in range(1, 5):
        prefix = "1"*m + "0"
        for data in product("01", repeat=2*m):
            for s in range(m):
                field = "1"*s + "0"
                test_word(prefix + "".join(data) + field)
                test_word(prefix + field + "".join(data))
    print("both placements, all data through m=4")
    for m in range(1, 121):
        menu_ranks(m)
    print("balanced menus through m=120")
