"""One-head simulation for the repeated member. Run from the ticket directory.

The simulator supplies a one-way stream with permanent end marker and a
work head. Only the simulator and external checks can see numerical positions,
move totals, preparation parameters or tapes as arrays.
"""

from dataclasses import dataclass, replace
from itertools import product


@dataclass(slots=True)
class Cell:
    kind: str
    bit: int = 0
    saved: tuple = (0, 0)
    flag: bool = False


def binary(x, width):
    return tuple(map(int, format(x, f"0{width}b")))


def prepare(g, z, ell, data):
    tape = [Cell("left")]
    for r in range(1 << g):
        tape.append(Cell("region"))
        for j in range(1 << z):
            tape.append(Cell("block"))
            tape.extend(Cell("high", b) for b in binary((r << z) + j, g + z))
            tape.extend(Cell("row") for _ in data)
        for v, row in enumerate(data):
            tape.append(Cell("record", flag=True))
            tape.extend(Cell("low", b) for b in binary(v, ell) + (0,) + row)
        tape.append(Cell("end"))
    return tape + [Cell("right")]


class Reject(Exception):
    pass


class Head:
    def __init__(self, prepared, word):
        self.tape = [replace(c) for c in prepared]
        self.pos = self.moves = 0
        self.input = iter(word)

    @property
    def cell(self):
        return self.tape[self.pos]

    def move(self, direction):
        assert direction in (-1, 1)
        self.pos += direction
        self.moves += 1
        assert 0 <= self.pos < len(self.tape)

    def read(self):
        bit = next(self.input, None)
        if bit is None:
            raise Reject
        return bit

    def at_end(self):
        return next(self.input, None) is None


# Finite control starts here. Seeking is a sequence of unit moves.
def seek(h, step, kind, marked=False):
    while h.cell.kind != kind or (marked and not h.cell.flag):
        h.move(step)


def save_pair(h, sign):
    x, y = h.read(), h.read()
    h.cell.saved = x, y
    if x + y > 1 or ((x or y) and sign is not None):
        raise Reject
    return y if x or y else sign


def check_copy(h):
    x, y = h.cell.saved
    if h.read() != y or h.read() != x:
        raise Reject


def thin_region(h):
    while True:
        seek(h, -1, "region")
        odd = False
        while h.cell.kind != "record":
            if h.cell.kind == "row" and h.cell.flag:
                h.cell.flag = odd
                odd = not odd
            h.move(1)
        rank_odd, count = False, 0
        while h.cell.kind != "end":
            if h.cell.kind == "record" and h.cell.flag:
                h.cell.flag = rank_odd == odd
                if h.cell.flag:
                    count = min(2, count + 1)
                rank_odd = not rank_odd
            h.move(1)
        if count == 1:
            return


def control(h):
    alpha = None
    while h.cell.kind != "right":
        if h.cell.kind == "row":
            alpha = save_pair(h, alpha)
        h.move(1)
    if alpha is None:
        raise Reject
    while h.cell.kind != "row" or h.cell.saved == (0, 0):
        h.move(-1)
    h.move(-1)
    while h.cell.kind == "row":
        h.cell.flag = True
        h.move(-1)
    seek(h, -1, "block")
    h.cell.flag = True
    thin_region(h)

    seek(h, -1, "block", True)
    beta, entry = None, 0
    h.move(1)
    while h.cell.kind == "high":
        beta = save_pair(h, beta)
        if h.cell.saved != (0, 0):
            entry = h.cell.bit
        h.move(1)
    seek(h, 1, "record", True)
    h.move(1)
    while h.cell.kind == "low":
        beta = save_pair(h, beta)
        if h.cell.saved != (0, 0):
            entry = h.cell.bit
        h.move(1)
    if beta is None:
        raise Reject

    seek(h, -1, "left")
    parity = 0
    while h.cell.kind != "right":
        if h.cell.kind == "row":
            parity ^= h.read()
        h.move(1)

    seek(h, -1, "block", True)
    seek(h, 1, "record", True)
    h.move(1)
    while h.cell.kind == "low":
        h.move(1)
    h.move(-1)
    while h.cell.kind == "low":
        check_copy(h)
        h.move(-1)
    seek(h, -1, "block", True)
    seek(h, 1, "row")
    h.move(-1)
    while h.cell.kind == "high":
        check_copy(h)
        h.move(-1)
    seek(h, 1, "right")
    while h.cell.kind != "left":
        if h.cell.kind == "row":
            check_copy(h)
        h.move(-1)
    return h.at_end() and parity == (alpha ^ beta ^ entry)
# End of finite control.


def spec(word, table):
    m, c = len(table), len(table[0])
    if len(word) != 5 * m + 4 * c:
        return False
    i, j = word[:2*m], word[2*m:2*(m+c)]
    y = word[2*(m+c):2*(m+c)+m]
    if sum(i) != 1 or sum(j) != 1 or word[-2*(m+c):] != (i + j)[::-1]:
        return False
    x, alpha = divmod(i.index(1), 2)
    z, beta = divmod(j.index(1), 2)
    return sum(y) % 2 == (table[x][z] ^ alpha ^ beta)


def circuit(a, ell, table, words, repeat):
    """One bit per word on each wire. The gate primitives and field checks
    follow sb-distances/reader.py at 7bc7b7b47. All wires use physical slots.
    """
    m, c = len(table), len(table[0])
    n = 5*m + 4*c
    assert all(len(w) == n for w in words)
    mask = (1 << len(words)) - 1
    raw = [sum(x << k for k, x in enumerate(bits)) for bits in zip(*words)]
    gates = 1  # shared zero

    def gate(x, y=None, *, disjunction=False):
        nonlocal gates
        gates += 1
        if y is None:
            return mask ^ x
        return (x | y) if disjunction else (x & y)

    def xor(x, y):
        return gate(gate(x, y, disjunction=True), gate(gate(x, y)))

    def any_bit(xs):
        v = 0
        for x in xs:
            v = gate(v, x, disjunction=True)
        return v

    def field_bits(xs):
        once = twice = 0
        for x in xs:
            twice = gate(twice, gate(once, x), disjunction=True)
            once = gate(once, x, disjunction=True)
        return (gate(once, gate(twice)), any_bit(xs[1::2]),
                [gate(x, y, disjunction=True) for x, y in zip(xs[::2], xs[1::2])])

    good, sign, rows = field_bits(raw[:2*m])
    valid, other, cols = field_bits(raw[2*m:2*m+2*c])
    good = gate(good, valid)
    for i in range(2*m+2*c):
        good = gate(good, gate(xor(raw[i], raw[n-1-i])))
    parity = xor(sign, other)
    for x in raw[2*m+2*c:3*m+2*c]:
        parity = xor(parity, x)

    level = rows
    digits = []
    while len(level) > 1:
        digits.append(any_bit(level[1::2]))
        level = [gate(x, y, disjunction=True) for x, y in zip(level[::2], level[1::2])]
    checks = any_bit(gate(x, y) for x, y in zip(reversed(digits), cols[:a]))
    selectors = cols[a+1:]
    if repeat:
        h = 1 << ell
        local = [any_bit(rows[i::h]) for i in range(h)]
        bit = any_bit(gate(wire, sel) for i, wire in enumerate(local)
                      for j, sel in enumerate(selectors) if table[i][a + 1 + j])
    else:
        groups = []
        for start in range(0, len(selectors), a):
            group = [0]
            for sel in selectors[start:start+a]:
                group += [gate(x, sel, disjunction=True) for x in group]
            groups.append(group)

        def row_bit(row):
            data = row[a+1:]
            return any_bit(group[sum(b << i for i, b in enumerate(data[j*a:(j+1)*a]))]
                           for j, group in enumerate(groups))

        bit = any_bit(gate(sel, row_bit(row)) for sel, row in zip(rows, table))
    entry = gate(checks, bit, disjunction=True)
    answer = gate(good, gate(xor(parity, entry)))
    assert [(answer >> i) & 1 for i in range(len(words))] == [spec(w, table) for w in words]
    return gates


def hot(size, index):
    return (0,) * index + (1,) + (0,) * (size - 1 - index)


def test(g, z, ell, w):
    a = g + z + ell
    m, c = 1 << a, a + 1 + w
    h = 1 << ell
    assert w <= h
    data = [tuple(int((v - i) % h < 3) for i in range(w)) for v in range(h)]
    table = [binary(x, a) + (0,) + data[x % len(data)] for x in range(m)]
    tape = prepare(g, z, ell, data)
    region = (len(tape) - 2) // (1 << g)
    calls = maximum = 0
    batch = []

    def run(word):
        nonlocal calls, maximum
        h = Head(tape, word)
        try:
            actual = control(h)
        except Reject:
            actual = False
        assert actual == spec(word, table), word
        assert h.moves <= 12 * len(tape) + 2 * ell * region
        if len(word) == 5*m + 4*c:
            batch.append(word)
        calls += 1
        maximum = max(maximum, h.moves)
        return actual

    for r, s in product(range(2 * m), range(2 * c)):
        prefix = hot(2 * m, r) + hot(2 * c, s)
        tail = tuple((r + s + v) % 2 for v in range(m - 1))
        pair = [prefix + (p,) + tail + prefix[::-1] for p in range(2)]
        assert sum(map(run, pair)) == 1

    good = next(word for word in pair if spec(word, table))
    for i in range(len(good)):
        assert not run(good[:i])
        assert not run(good[:i] + (1 - good[i],) + good[i+1:])
    for extra in ((0,), (1,), good):
        assert not run(good + extra)
    # Corrupt the addresses together with their copies.
    for length, before, after in ((2*m, (), prefix[2*m:]), (2*c, prefix[:2*m], ())):
        for invalid in ((0,) * length, (1, 1) + (0,) * (length - 2),
                        (1,) + (0,) * (length - 2) + (1,)):
            bad = before + invalid + after
            assert not run(bad + (0,) * m + bad[::-1])
    easy = circuit(a, ell, table, batch, True)
    varied = [binary(x, a) + (0,) + data[(x + x // h) % h] for x in range(m)]
    general = circuit(a, ell, varied, batch, False)
    print(f"m={m} c={c}: {calls} words, {len(tape)} cells, max {maximum} moves, "
          f"{len(batch)} same-length, {easy} repeated and {general} general gates")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    test(1, 1, 3, 3)
    test(2, 1, 4, 10)
