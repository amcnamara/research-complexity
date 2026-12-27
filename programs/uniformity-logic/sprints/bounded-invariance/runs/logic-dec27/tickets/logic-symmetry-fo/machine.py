"""Translate a finite transition table into one three-name FO sentence.

The machine has a positive number of two-sided tapes. State names are
integers, tape symbols range from 0 (blank) to alphabet-1, and a step
reads all heads before writing and moving simultaneously. Acceptance
means reaching a designated state, including at time zero.
"""

from dataclasses import dataclass

from grid import Grid, dom, some_from, union


@dataclass(frozen=True)
class Step:
    source: int
    read: tuple
    write: tuple
    move: tuple
    target: int


@dataclass(frozen=True)
class Machine:
    tapes: int
    alphabet: int
    initial: int
    accepting: tuple
    steps: tuple

    def __post_init__(self):
        if self.tapes < 1 or self.alphabet < 1:
            raise ValueError("nonpositive number of tapes or symbols")
        if len(set(self.accepting)) != len(self.accepting):
            raise ValueError("duplicate accepting state")
        for step in self.steps:
            if any(len(x) != self.tapes for x in (step.read, step.write, step.move)):
                raise ValueError("inconsistent number of tapes")
            if any(x not in range(self.alphabet) for x in step.read + step.write):
                raise ValueError("invalid symbol")
            if any(x not in (-1, 0, 1) for x in step.move):
                raise ValueError("invalid move")


def field_width(n):
    return max(1, (n-1).bit_length())


class History(Grid):
    """History(m).text() emits the sentence independently of the cutoff."""

    def __init__(self, m):
        sources = tuple(step.source for step in m.steps) + m.accepting
        r, u = field_width(m.alphabet), field_width(len(sources))
        super().__init__(7 + m.tapes*(r+1) + u)
        a, h, v = self.cells, self.horizontal, self.vertical
        left, right, top, bottom, origin, west, east = self.bit[:7]
        fields = iter(self.bit[7:])

        def field(why, count):
            bits = [next(fields) for _ in range(field_width(count))]
            values = []
            for value in range(count):
                match = a
                for j, bit in enumerate(bits):
                    match = (match & bit) if (value >> j) & 1 else (match - bit)
                values.append(match)
            self.subset(why, a, union(values))
            return values

        tracks = [(field("valid symbol", m.alphabet), next(fields))
                  for _ in range(m.tapes)]
        tags = field("valid tag", len(sources))
        assert next(fields, None) is None

        # Width from two moving markers, independent of any actual head moves.
        self.unique("origin", top & origin)
        self.same("origin column", origin @ v, v @ origin)
        for mark, border, look in [(west, left, h), (east, right, ~h)]:
            self.same("initial markers", top & mark, top & origin)
            self.same("advance markers", some_from(v, mark),
                      (a - bottom) & some_from(look, mark))
            self.same("arrival", border & mark, border & bottom)

        def source(state):
            return union(tag for s, tag in zip(sources, tags) if s == state)

        self.subset("initial state", top, source(m.initial))
        self.same("stop", bottom, union(tags[len(m.steps):]))
        for tag in tags:
            self.same("one tag per row", tag @ h, h @ tag)
        for symbols, head in tracks:
            self.subset("blank", top, symbols[0])
            self.same("initial head", top & head, top & origin)

        for tag, step in zip(tags, m.steps):
            self.subset("state link", tag @ v, v @ source(step.target))
            for d, (symbols, head) in enumerate(tracks):
                self.subset("read", tag & head, symbols[step.read[d]])
                self.subset("write", tag & head, some_from(v, symbols[step.write[d]]))
                for symbol in symbols:
                    self.subset("copy", (tag - head) & symbol, some_from(v, symbol))
                move = step.move[d]
                travel = {1: h, -1: ~h, 0: a}[move]
                self.subset("head in bounds", tag & head, dom(travel))
                self.same("next head", tag & some_from(v, head),
                          tag & some_from(~travel, head))

    def size(self, time):
        if time < 0:
            raise ValueError("negative time")
        return self.width * (time + 1) * (2*time + 1)
