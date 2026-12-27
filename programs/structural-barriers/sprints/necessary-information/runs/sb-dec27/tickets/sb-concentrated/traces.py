"""Finite stress tests for the binning, replay, and correction interfaces.

The blank path uses local tape steps. The suffix uses direct verdicts and
an iterator. This test does not simulate the cost of the compiled machine.
"""

from collections import Counter
from itertools import groupby, product
from pathlib import Path
from random import Random
from runpy import run_path

parent = Path(__file__).resolve().parents[1] / "sb-profile-access" / "profile.py"
f = run_path(str(parent))
a, m, c = (f[k] for k in ("a", "m", "c"))
A = f["table"]((0, 0, 0, 0), True)
B = f["table"]((1, 2, 2, 1), True)
q = 8
P = 1 << (4*c).bit_length()
N = 5*m + 4*c
ONE = b"\x01"


class PathHead:
    """Zero branch only. Digits 0,1,2 encode zero, one, highest one.
    Marks H, L, R are home, left turnaround and end of outward scan.
    Position and move counters are instrumentation, never read by zero().
    """

    def __init__(self, mixed):
        self.mixed = mixed
        self.phase = 0
        self.moves = self.pos = 0
        self.tape = {0: "H", -m: "L", m: "R"}
        # Two disjoint digit tracks for the two countdowns in a mixed run.
        for phase in ([0, 2] if mixed else [0]):
            width = a if mixed else a+2
            self.tape[width, phase] = 2

    def step(self, direction):
        assert abs(direction) == 1
        self.moves += 1
        self.pos += direction

    def tag(self):
        return self.tape.get(self.pos)

    def digit(self):
        return self.tape.get((self.pos, self.phase), 0)

    def write(self, value):
        self.tape[self.pos, self.phase] = value

    def countdown(self):
        assert self.tag() == "H"
        last = self.digit() == 2
        while self.digit() == 0:
            self.write(1)
            self.step(1)
        high = self.digit() == 2
        self.write(0)
        if high and not last:
            self.step(-1)
            self.write(2)
        while self.tag() != "H":
            self.step(-1)
        return last

    def zero(self):
        if self.phase in (0, 2):
            if self.countdown() and self.mixed:
                self.phase += 1
                self.step(1)
        elif self.tag() != "R":
            self.step(1)
        else:
            # A long pause. Return through home, overshoot and reverse.
            self.phase += 1
            while self.tag() != "L":
                self.step(-1)
            while self.tag() != "H":
                self.step(1)

    def translated(self):
        """Exact copy centered at the current head, with no move history."""
        out = PathHead(self.mixed)
        out.phase = self.phase
        out.tape = {(i[0]-self.pos, i[1]) if isinstance(i, tuple) else i-self.pos: v
                    for i, v in self.tape.items()}
        return out

    def same_configuration(self, other):
        return self.phase == other.phase and self.translated().tape == other.translated().tape


def layout(interleaved):
    # A token is twice the signed index plus a copy bit.
    rng = Random(81)
    names, rows, earlier = [], [], []
    for first in range(0, m, 8):
        later = []
        for i in range(first, first+8):
            x = int(f"{i:06b}"[::-1], 2) ^ 13 if interleaved else i
            names.append(x)
            flip = rng.randrange(2)
            for s in (flip, 1-flip):
                token = 4*x + 2*s + rng.randrange(2)
                rows.append(token)
                earlier.append(True)
                if interleaved:
                    later.append(token ^ 1)
                else:
                    rows.append(token ^ 1)
                    earlier.append(False)
        rng.shuffle(later)
        rows.extend(later)
        earlier.extend([False]*len(later))
    cols = list(range(4*c))
    rng.shuffle(cols)
    assert sorted(rows) == list(range(4*m))
    assert [t//4 for t, e in zip(rows, earlier) if e] == [x for x in names for _ in range(2)]
    return rows, earlier, names, cols


def correction(record, z):
    centers, changed, flip, errors = record
    if not changed or z not in f["active"]:
        return 0
    j = z - f["active"].start
    return (f["bit"](centers[flip], j) ^ f["bit"](centers[1 ^ flip], j)
            ^ ((0, z) in errors) ^ ((1, z) in errors))


def prepare(mixed, interleaved, H):
    rows, earlier, names, cols = layout(interleaved)
    end = max(i for i, e in enumerate(earlier) if e)
    # In these small examples make finite records in enumeration order.
    def renamed(table):
        return [f["vec"](lambda i: f["bit"](col, names[i])) for col in table]
    U, V = renamed(A), renamed(B)
    descriptions = {start//q: list(f["describe"](U, V, start, start+q))
                    for start in range(0, m, q)}
    h = PathHead(mixed)
    trace, busy = [], Counter()
    for j in range(end+1):
        if earlier[j]:
            busy[h.pos] += 1
        trace.append((j, h.moves, h.translated()))
        if j < end:
            h.zero()
    strips = []
    skipped = maximum = late_only = 0
    previous = -1
    for number, events in groupby(trace, key=lambda t: (t[0]+t[1])//H):
        group = list(events)
        skipped += number - previous - 1
        previous = number
        p, moves, start = group[0]
        flags = earlier[p:p+len(group)]
        e = sum(earlier[:p])
        blocks = {rank//(2*q): descriptions[rank//(2*q)] for rank in range(e, e+sum(flags))}
        assert len(blocks) <= 2 + H//q
        late_only += not blocks
        strips.append((p, e, flags, blocks))
        # Independently replay every prefix from the same immutable snapshot.
        for j, total, expected in group:
            h = start.translated()
            for _ in range(j-p):
                h.zero()
            assert h.same_configuration(expected) and h.moves == total-moves
            assert j-p+h.moves < H
            maximum = max(maximum, j-p+h.moves)
            if earlier[j]:
                rank = (e + sum(flags[:j-p]))//2
                assert names[rank] == rows[j]//4
                rec = blocks[rank//q][rank % q]
                for z in range(c):
                    assert correction(rec, z) == f["bit"](A[z] ^ B[z], names[rank])
    assert len(strips) <= 1+(4*m+trace[-1][1])//H
    assert max(busy.values()) >= m if mixed else max(busy.values()) == 2*m
    if mixed:
        assert skipped > 0 and len(busy) > 1
    print("mixed, interleaved, H, hits at busiest cell, moves, groups, empty bins,"
          " late-only, max replay", mixed, interleaved, H, max(busy.values()),
          trace[-1][1], len(strips), skipped, late_only, maximum)
    return rows, cols, strips


def decision(T, rows, cols, word):
    # Reference evaluator. Check length first and compare the two copies.
    if len(word) != N:
        return False
    answer = []
    for part, order in ((word[:4*m], rows), (word[4*m:-m], cols)):
        if part.count(ONE) != 2:
            return False
        x, y = order[part.index(ONE)], order[part.rindex(ONE)]
        if x ^ y != 1:
            return False
        answer.append(x//2)
    r, z = answer
    return (sum(word[-m:]) ^ r ^ z ^ f["bit"](T[z//2], r//2)) % 2 == 0


def wrapper(rows, cols, strips, word):
    # The equality at the join was tested above. Use a finite source
    # evaluator with an absorbing rejection on the first excess symbol.
    stream = iter(word)
    for p, e, flags, blocks in strips:
        for u, earlier in enumerate(flags):
            held = next(stream, None)
            if held is None:
                return False
            if held:
                if not earlier:
                    return False
                row = (e + sum(flags[:u]))//2
                rec = blocks[row//q][row % q]
                supplied = bytearray(p+u)
                slot = (p+u) % P
                ones = delta = 0
                while True:
                    future = next(stream, None)
                    if future is None:
                        supplied.append(held ^ delta)
                        return decision(A, rows, cols, supplied)
                    if held and ones < 3:
                        ones += 1
                        if ones == 3:
                            offset = (slot - (4*m % P)) % P
                            if offset < len(cols):
                                delta = correction(rec, cols[offset]//4)
                    supplied.append(held)
                    if len(supplied) > N:
                        return False
                    slot = (slot+1) % P
                    held = future
    return False


def check(mixed, interleaved, H):
    rows, cols, strips = prepare(mixed, interleaved, H)
    yes = no = malformed = 0

    def test(word, truth):
        assert decision(B, rows, cols, word) == truth
        assert wrapper(rows, cols, strips, word) == truth

    def build(r, z):
        word = bytearray(N)
        for copy in range(2):
            word[rows.index(2*r+copy)] = 1
            word[4*m+cols.index(2*z+copy)] = 1
        # Give the last bit each parity value. Include many other ones.
        for i in range(1, m):
            word[-1-i] = (r+z+i) % 2
        return word

    for r, z in product(range(2*m), range(2*c)):
        word = build(r, z)
        bit = f["bit"](B[z//2], r//2) ^ (r & 1) ^ (z & 1)
        word[-1] = bit ^ (sum(word[-m:]) % 2)
        test(word, True)
        yes += 1
        word[-1] ^= 1
        test(word, False)
        no += 1

    for r, z in ((rows[0]//2, cols[0]//2), (rows[-1]//2, cols[-1]//2), (5, 19)):
        word = build(r, z)
        word[-1] = int(not decision(B, rows, cols, word))
        test(word, True)
        for i in range(4*m+4*c):
            word[i] ^= 1
            test(word, False)
            malformed += 1
            word[i] ^= 1
        for i in range(N):
            test(word[:i], False)
            test(word + bytes(i+1), False)
            malformed += 2
        test(word + bytes(100_000), False)
        malformed += 1
    for bad in (bytearray(N), bytearray([1])*N):
        test(bad, False)
        malformed += 1
    print("positives, parity failures, malformed tests", yes, no, malformed)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    counts = list(f["profile"](A))
    assert counts == list(f["profile"](B))
    assert sum(u != v for u, v in zip(A, B)) == a
    print("named sets (base and doubled counts)", len(counts))
    for mixed, interleaved in product((False, True), repeat=2):
        check(mixed, interleaved, 17)
        # Every request begins a group. Also test one unsplit group.
        prepare(mixed, interleaved, 1)
        prepare(mixed, interleaved, 51)
        if not mixed:
            prepare(mixed, interleaved, 32*m)
