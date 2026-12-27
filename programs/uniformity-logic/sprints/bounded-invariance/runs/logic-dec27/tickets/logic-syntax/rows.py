"""Finite-control history checker and adverse cases. Run with Python 3.12+.

The only input operations in the compiled program are front(), pair(),
and at_end(). The separate driver records physical positions and peak lag.
Track j has tape alphabet range(radix), blank 0, two infinite directions.
"""
from itertools import product
from math import isqrt
from typing import NamedTuple


class Rule(NamedTuple):
    source: str
    read: tuple
    write: tuple
    moves: tuple
    target: str


class Cell(NamedTuple):
    tag: Rule | str  # A string is STOP in that accepting state.
    symbols: tuple
    heads: int


class Reject(Exception):
    pass


def require(condition):
    if not condition:
        raise Reject


def source(tag):
    return tag.source if isinstance(tag, Rule) else tag


class Heads:
    """Both heads have left the left marker together. Never advance past EOF."""
    def __init__(self, bits, codes):
        self.bits = bits
        self.codes = codes
        self.width = (len(codes) - 1).bit_length()
        self.left = self.right = self.peak = 0

    def at_end(self):
        return self.right == len(self.bits)

    def block(self, tandem):
        a = b = 0
        for _ in range(self.width):
            require(not self.at_end())
            if tandem:
                a = 2 * a + int(self.bits[self.left])
                self.left += 1
            b = 2 * b + int(self.bits[self.right])
            self.right += 1
            self.peak = max(self.peak, self.right - self.left)
        require(max(a, b) < len(self.codes))
        return self.codes[a], self.codes[b]

    def front(self):
        return self.block(False)[1]

    def pair(self):
        return self.block(True)


def compile_rows(start, final, rules, tracks, radix):
    """Return a binary block alphabet and a fixed finite-control program."""
    blank = (0,) * tracks
    full = (1 << tracks) - 1
    codes = (None,) + tuple(Cell(*xyz) for xyz in product(
        (*rules, *sorted(final)), product(range(radix), repeat=tracks), range(full+1)))
    outside = Cell("", blank, 0)  # Only symbols and marks are used.

    def inspect(cell, tag, seen):
        require(cell is not None and cell.tag == tag)
        require(not (cell.heads & seen))
        if isinstance(tag, Rule):
            for j in range(tracks):
                if cell.heads >> j & 1:
                    require(tag.read[j] == cell.symbols[j])
        return seen | cell.heads

    def compare(rule, left, center, right, new):
        for j, move in enumerate(rule.moves):
            from_cell = (right, center, left)[move + 1]
            require(((from_cell.heads ^ new.heads) >> j & 1) == 0)
            written = rule.write[j] if center.heads >> j & 1 else center.symbols[j]
            require(new.symbols[j] == written)

    def check(tape):
        first = tape.front()
        require(first is not None and source(first.tag) == start)
        require(first.symbols == blank and first.heads == full)
        tag = first.tag
        inspect(first, tag, 0)
        require(tape.front() is None)
        while isinstance(tag, Rule):
            # Old row is already validated and will be reread identically.
            pending = tape.front()  # left extension
            require(pending is not None and source(pending.tag) == tag.target)
            nxt = pending.tag
            seen = inspect(pending, nxt, 0)
            left = center = outside
            while True:
                old, new = tape.pair()
                seen = inspect(new, nxt, seen)
                if old is None:  # paired with right extension
                    compare(tag, left, center, outside, pending)
                    compare(tag, center, outside, outside, new)
                    break
                compare(tag, left, center, old, pending)
                left, center, pending = center, old, new
            require(seen == full and tape.front() is None)
            tag = nxt
        require(tape.at_end())

    def run(bits):
        tape = Heads(bits, codes)
        try:
            check(tape)
        except Reject:
            return False, tape.peak
        return True, tape.peak

    return codes, run


def controls():
    # Two possible choices on the middle row. Both marks move outwards,
    # but exactly one of the two distant scanned cells must get a 1.
    z = (0, 0)
    move = (-1, 1)
    split = Rule("s", z, z, move, "m")
    a = Rule("m", z, (1, 0), move, "a")
    b = Rule("m", z, (0, 1), move, "b")
    wrong = Rule("m", (0, 1), z, move, "b")
    codes, run = compile_rows("s", {"s", "m", "a", "b"}, [split, a, b, wrong], 2, 2)
    width = (len(codes) - 1).bit_length()
    code = {c: format(i, f"0{width}b") for i, c in enumerate(codes)}
    pack = lambda cells: "".join(code[c] for c in cells)
    initial = [Cell(split, z, 3), None]

    def middle(tag):
        return [Cell(tag, z, h) for h in (1, 0, 2)] + [None]

    def last(tag, x, y):
        return [Cell(tag, z, 1), Cell(tag, (x, 0), 0), Cell(tag, z, 0),
                Cell(tag, (0, y), 0), Cell(tag, z, 2), None]

    cases = [[Cell("s", z, 3), None], initial + middle("m"),
             initial + middle(a) + last("a", 1, 0),
             initial + middle(b) + last("b", 0, 1)]
    good = {pack(cells) for cells in cases}
    checks = 0

    def test(bits):
        nonlocal checks
        accepted, peak = run(bits)
        assert accepted == (bits in good), (accepted, bits)
        assert peak <= 2 * width * (isqrt(len(bits)) + 1)
        checks += 1

    for t, cells in zip([0, 1, 2, 2], cases, strict=True):
        word = pack(cells)
        assert len(word) == width * (t+1) * (t+2)
        assert run(word) == (True, 2 * width * (t+1))
        print(f"t={t} bits={len(word)} peak={run(word)[1]}")
        for i in range(len(word)):
            test(word[:i])
            test(word[:i] + str(1 - int(word[i])) + word[i+1:])
        for suffix in ("", "0", "1", code[None], word):
            test(word + suffix)
        # Substitute every block, including unused codes, at every slot.
        for pos in range(0, len(word), width):
            for alt in range(1 << width):
                test(word[:pos] + format(alt, f"0{width}b") + word[pos+width:])

    full = cases[2]
    mixed = middle(a)[:2] + middle(b)[2:]
    for bad in (
        initial + mixed + last("a", 1, 1),  # mixed annotations and writes
        initial + middle(a) + last("a", 1, 1),  # consistent tag, mixed writes
        initial + middle(a) + last("b", 1, 0),  # incorrect next state
        initial + middle(wrong) + last("b", 0, 0),  # illegal read at right mark
        initial + middle("m") + last("a", 1, 0),  # stop too early
        initial + middle(a),  # go at EOF
        initial + middle(a) + [None] + last("a", 1, 0),
        full[:4] + full[5:],  # middle too short
        full[:9] + full[3:4] + full[9:],  # final too long
        full[:3] + full[-3:],  # t=2 squeezed into the t=1 budget
    ):
        assert pack(bad) not in good
        test(pack(bad))

    # A separate machine first accepts after one stationary step.
    r = Rule("i", (0,), (0,), (0,), "f")
    tiny, check = compile_rows("i", {"f"}, [r], 1, 1)
    expected = (Cell(r, (0,), 1), None, Cell("f", (0,), 0),
                Cell("f", (0,), 1), Cell("f", (0,), 0), None)
    only = "".join(format(tiny.index(c), "03b") for c in expected)
    assert check(only) == (True, 12) and len(only) == 18
    # Check every binary input through the old (time-zero) bound and
    # every syntactically aligned one-step row with the correct initial row.
    for n in range(7):
        for bits in product("01", repeat=n):
            assert not check("".join(bits))[0]
            checks += 1
    for blocks in product(range(8), repeat=4):
        bits = only[:6] + "".join(format(c, "03b") for c in blocks)
        answer, peak = check(bits)
        assert answer == (bits == only) and peak <= 12
        checks += 1
    print(f"{checks} checker calls in adverse and substitution tests")


if __name__ == "__main__":
    controls()
