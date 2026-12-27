"""Count the one-sided head moves and stationary transitions of the polynomial timer.
The observer supplies the unique stopping choice. The tapes have no length register.
"""
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Cell:
    frozen: int
    work: int
    high: bool = False


class Tape:
    def __init__(self):
        self.cells = defaultdict(lambda: None)
        self.pos = self.peak = self.ticks = 0
        self.cells[0] = "L"
        self.step(0)

    def step(self, delta):
        assert delta in (-1, 0, 1)
        self.pos += delta
        self.peak = max(self.pos, self.peak)
        self.ticks += 1
        assert self.pos >= 0

    def read(self):
        return self.cells[self.pos]

    def put(self, cell, delta):
        self.cells[self.pos] = cell
        self.step(delta)

    def home(self, short):
        assert self.read() == "L"
        self.step(0)
        if not short:
            self.step(0)
            self.step(0)

    def increment(self):
        assert self.read() == "L"
        self.step(1)
        while self.read() is not None and self.read().work == 1:
            self.put(Cell(0, 0), 1)
        wider = self.read() is None
        self.put(Cell(1, 1), -1)
        while self.read() != "L":
            self.step(-1)
        self.home(wider)

    def restore(self):
        assert self.read() == "L"
        self.step(1)
        while self.read() is not None:
            if self.read().frozen:
                self.step(0)
                self.step(0)
            self.step(1)
        self.step(-1)
        high = True
        while self.read() != "L":
            b = self.read().frozen
            self.put(Cell(b, b, high), -1)
            high = False
        self.step(0)

    def decrement(self):
        assert self.read() == "L"
        self.step(1)
        while not self.read().work:
            self.put(Cell(self.read().frozen, 1), 1)
        short = self.read().high
        self.put(Cell(self.read().frozen, 0), -1)
        flag = short
        while self.read() != "L":
            self.put(Cell(self.read().frozen, 1, flag), -1)
            flag = False
        self.home(short)
        return flag  # top one cleared with no lower cell

    def inspect(self, n, original):
        """Outside the clock. Check contents and head location at home."""
        assert self.pos == 0
        h = original.bit_length()
        assert self.peak+1 == h+2
        for i in range(h):
            assert self.cells[i+1] == Cell((original >> i) & 1, (n >> i) & 1,
                                           i+1 == n.bit_length())
        assert self.cells[h+1] is None


def prepare(n):
    a = Tape()
    for _ in range(n):
        a.increment()
    a.restore()  # stop instead of taking another increment
    assert a.ticks == 7*n+4
    a.inspect(n, n)
    return a


def drain(a, n, check):
    """No numerical loop test. Termination is a bit of finite control."""
    start = a.ticks
    left = n
    while True:
        last = a.decrement()
        left -= 1
        assert last == (left == 0)
        if check:
            a.inspect(left, n)
        yield
        if last:
            break
    a.restore()
    assert a.ticks-start == 7*n+3
    a.inspect(n, n)


def launch(n, r):
    # Each tape was prepared in lockstep. Charge the common prefix once.
    tapes = [prepare(n) for _ in range(r)]
    start = tapes[0].ticks

    def levels(i):
        for _ in drain(tapes[i], n, False):
            if i+1 < r:
                levels(i+1)

    levels(0)
    total = start + sum(a.ticks-start for a in tapes)
    formula = 7*n+4 + (7*n+3)*sum(n**i for i in range(r))
    assert total == formula and total-start >= n**r
    if r % 2 == 0:
        # Here m = n-2 and L(m) = bit_length(n-1).
        assert (r//2)**2*(n-1).bit_length()**2 <= (total+1).bit_length()**2
    return total


if __name__ == "__main__":
    assert __debug__
    cases = set(range(1, 130))
    cases.update(2**k+i for i in (-1, 0, 1) for k in range(8, 14))
    for n in sorted(cases):
        t = prepare(n)
        assert sum(1 for _ in drain(t, n, True)) == n
    print("full setup and drain counts", len(cases), "largest operand", max(cases))
    nested = 0
    for r in range(1, 5):
        prev = 0
        for n in range(2, 14):
            value = launch(n, r)
            assert value > prev
            prev = value
            nested += 1
    print("nested clocks", nested, "m = 0 at depth two", launch(2, 2))
