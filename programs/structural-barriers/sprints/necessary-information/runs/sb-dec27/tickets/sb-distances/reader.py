"""Check the easy table with paid bit-parallel gates and a single moving head."""

from dataclasses import dataclass, field
from itertools import product
from random import Random

from finite import easy, parameters, walsh


def decide(w, b):
    m = b*b
    p = 2*m+6*b
    if len(w) != 2*p+m or w[:p] != w[-p:][::-1]:
        return False
    left, right = w[:2*m], w[2*m:p]
    if sum(left) != 1 or sum(right) != 1:
        return False
    i, z = left.index(1), right.index(1)
    u, v = divmod(i//2, b)
    return (sum(w[p:p+m]) ^ easy(b, u, v, z//2) ^ i ^ z) % 2 == 0


def circuit(b, words):
    """Each integer is one wire's values on the test batch."""
    m = b*b
    r, s = parameters(b)
    n = 5*m+12*b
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
    valid, other, cols = field_bits(raw[2*m:2*m+6*b])
    good = gate(good, valid)
    for i in range(2*m+6*b):
        good = gate(good, gate(xor(raw[i], raw[n-1-i])))
    parity = xor(sign, other)
    for x in raw[2*m+6*b:3*m+6*b]:
        parity = xor(parity, x)

    U = [any_bit(rows[u*b:(u+1)*b]) for u in range(b)]
    V = [any_bit(rows[v::b]) for v in range(b)]
    W = cols[2*b:]

    def match(x, y):
        return any_bit(gate(a, d) for a, d in zip(x, y))

    first = any_bit(gate(U[u], W[j]) for u in range(2, 2*s+2) for j in range(b)
                    if (u-2 >= s) ^ walsh((u-2) % r, j//r))
    second = any_bit(gate(V[v], W[j]) for v in range(2*s) for j in range(b)
                     if (v >= s) ^ walsh(v % r, j % r))
    active = gate(any_bit(U[2:2*s+2]), any_bit(V[:2*s]))
    bit = any_bit((match(U, cols[:b]), match(V, cols[b:2*b]),
                   gate(U[0], match(V, W)), gate(active, xor(first, second))))
    answer = gate(good, gate(xor(parity, bit)))
    return [(answer >> i) & 1 for i in range(len(words))], gates


@dataclass
class Cell:
    kind: str
    block: bool = False
    selected_u: bool = False
    special: bool = False
    active_u: bool = False
    active_v: bool = False
    second_half: bool = False
    bit: int = 0
    saved: list = field(default_factory=lambda: [0]*4)
    cursor: bool = False
    counter: bool = False


def prepare(b):
    r, s = parameters(b)
    yield Cell("left")
    for u in range(b):
        yield Cell("start")
        for j in range(b):
            x = u-2
            yield Cell("strip", block=j % r == 0, selected_u=u == j, special=u == 0,
                       active_u=0 <= x < 2*s, active_v=j < 2*s, second_half=j >= s,
                       bit=(x >= s) ^ walsh(x % r, j//r))
        for x, y in product(range(r), repeat=2):
            yield Cell("table", block=y == 0, bit=walsh(x, y))
    yield Cell("right")


class Reject(Exception):
    pass


class Head:
    """The reader uses only the current cell, finite flags and unit motion."""

    def __init__(self, cells, w):
        self.tape = cells
        self.input = iter(w)
        self.pos = self.moves = 0

    @property
    def cell(self):
        return self.tape[self.pos]

    def move(self, d):
        assert abs(d) == 1
        self.pos += d
        self.moves += 1
        assert 0 <= self.pos < len(self.tape)

    def seek(self, d, ok):
        while not ok(self.cell):
            self.move(d)

    def group(self):
        self.seek(-1, lambda a: a.kind == "start")
        self.move(1)

    def read(self, track):
        pair = next(self.input)*2 + next(self.input)
        if pair == 3:
            raise Reject
        self.cell.saved[track] = pair
        return pair

    def check_pair(self, track):
        if self.cell.saved[track] != next(self.input) + 2*next(self.input):
            raise Reject

    def local_table(self):
        # Start at the strip end or on the first table cell.
        self.seek(1, lambda a: a.kind == "table")
        self.cell.cursor = True
        for t in (0, 3):
            self.group()
            self.seek(1, lambda a: a.saved[t])
            while not self.cell.block:
                self.move(-1)
                self.cell.counter = True
                self.seek(1, lambda a: a.cursor)
                self.cell.cursor = False
                self.move(1)
                if t == 0:
                    self.seek(1, lambda a: a.block)
                assert self.cell.kind == "table"
                self.cell.cursor = True
                self.seek(-1, lambda a: a.counter)
                self.cell.counter = False
        self.seek(1, lambda a: a.cursor)
        return self.cell.bit

    def run(self):
        try:
            return self.compute()
        except (Reject, StopIteration):
            return False

    def compute(self):
        seen = False
        while self.cell.kind != "right":
            if self.cell.kind == "strip":
                value = self.read(0)
                if value:
                    if seen:
                        raise Reject
                    seen = True
                    sign = int(value == 1)
                    core = self.cell.active_u and self.cell.active_v
                    flip = self.cell.second_half
            self.move(1)
        if not seen:
            raise Reject
        self.seek(-1, lambda a: a.saved[0])
        self.group()

        need_table = seen = False
        for track in (1, 2, 3):
            self.group()
            while self.cell.kind == "strip":
                value = self.read(track)
                if value:
                    if seen:
                        raise Reject
                    seen = True
                    sign ^= int(value == 1)
                    if track == 1:
                        bit = self.cell.selected_u
                    elif track == 2 or self.cell.special:
                        bit = bool(self.cell.saved[0])
                    elif core:
                        bit = self.cell.bit ^ flip
                        need_table = True
                    else:
                        bit = 0
                self.move(1)
        if not seen:
            raise Reject
        if need_table:
            bit ^= self.local_table()

        self.seek(-1, lambda a: a.kind == "left")
        while self.cell.kind != "right":
            if self.cell.kind == "strip":
                sign ^= next(self.input)
            self.move(1)
        self.seek(-1, lambda a: a.saved[0])
        for track in (3, 2, 1):
            self.seek(1, lambda a: a.kind == "table")
            self.move(-1)
            while self.cell.kind == "strip":
                self.check_pair(track)
                self.move(-1)
        self.seek(1, lambda a: a.kind == "right")
        while self.cell.kind != "left":
            if self.cell.kind == "strip":
                self.check_pair(0)
            self.move(-1)
        return next(self.input, None) is None and sign == bit


def cases(b, rng):
    m = b*b
    p = 2*m + 6*b

    def word(i, z):
        w = bytearray(2*p+m)
        w[i] = w[-1-i] = w[2*m+z] = w[-1-2*m-z] = 1
        for _ in range(4):
            w[p+rng.randrange(m)] ^= 1
        return w

    if b == 10:
        for i, z in product(range(m), range(3*b)):
            yield word(2*i+rng.randrange(2), 2*z+rng.randrange(2))
    for _ in range(64):
        i = rng.randrange(2*m)
        z = rng.randrange(6*b)
        w = word(i, z)
        yield w
        other = w.copy()
        other[p] ^= 1
        yield other
        for k in (i, 2*m+z, (i+1) % (2*m), 2*m+(z+1) % (6*b)):
            bad = w.copy()
            bad[k] ^= 1
            yield bad.copy()
            bad[-1-k] ^= 1
            yield bad


def test(b, rng):
    words = list(cases(b, rng))
    results, gates = circuit(b, words)
    high = accepted = wrong = 0
    cells = list(prepare(b))
    # Start each query with the same tape. The simulator clones writable
    # tracks only by explicitly clearing them between independent runs.
    def run(w):
        nonlocal high
        for a in cells:
            a.cursor = a.counter = False
            if a.kind == "strip":
                a.saved[:] = (0, 0, 0, 0)
        head = Head(cells, w)
        ans = head.run()
        high = max(high, head.moves)
        return ans

    for i, (w, bit) in enumerate(zip(words, results, strict=True)):
        expected = decide(w, b)
        assert expected == bit == run(w), (b, i)
        if expected:
            accepted += 1
            if accepted <= 50:
                for z in (w[:-1], w[:rng.randrange(len(w))], w + b"\x00"):
                    assert not run(z)
                    wrong += 1
    assert accepted >= 64 and sum(results) == accepted
    print(f"b={b} queries={len(words)} accepted={accepted} wrong={wrong} "
          f"paid={gates} prepared={len(cells)} max_moves={high}", flush=True)


if __name__ == "__main__":
    rand = Random(9445)
    for size in (10, 16, 18, 31):
        test(size, rand)
