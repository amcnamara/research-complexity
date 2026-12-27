"""Compare two implementations of the SAME completion with direct evaluation."""

from dataclasses import dataclass, replace
from itertools import product
from random import Random

from checks import address, bits, chart, complete, decide, valid_word


@dataclass
class Cell:
    kind: str
    data: int = 0
    pair: int = 0
    cursor: bool = False


def prepare(b, D, records):
    tape = [Cell("left")]
    block = []
    for i, record in enumerate(records):
        block.append(Cell("row"))
        block.extend(Cell("coefficient", x) for x in record)
        if len(block) >= b or i+1 == len(records):
            assert len(block) <= 3*b
            tape.append(Cell("start"))
            tape.extend(Cell("column" if j < b else "tail", x)
                        for j, x in enumerate(D))
            tape.extend(block)
            tape.append(Cell("stop"))
            block = []
    tape.append(Cell("right"))
    return tape


class Reject(Exception):
    pass


class Head:
    """Only the harness uses the index and move counter."""

    def __init__(self, tape):
        self._cells = list(map(replace, tape))
        self._index = 0
        self.moves = 0

    @property
    def here(self):
        return self._cells[self._index]

    def step(self, d):
        assert d in (-1, 1)
        self._index += d
        self.moves += 1
        assert 0 <= self._index < len(self._cells)

    def seek(self, d, predicate):
        while not predicate(self.here):
            self.step(d)


def machine(h, query):
    """One pass. All loops use current cell and bounded flags. No length input."""
    stream = iter(query)

    def take():
        bit = next(stream, None)
        if bit is None:
            raise Reject
        return bit

    def save_pair(seen):
        pair = 2*take() + take()
        if pair == 3 or (pair and seen):
            raise Reject
        h.here.pair = pair
        return seen or pair

    def compare():
        if take() + 2*take() != h.here.pair:
            raise Reject

    def to_selected():
        h.seek(-1, lambda x: x.kind == "row" and x.pair)
        h.seek(-1, lambda x: x.kind == "start")
        h.step(1)

    try:
        ri = 0
        while h.here.kind != "right":
            if h.here.kind == "row":
                ri = save_pair(ri)
            h.step(1)
        if not ri:
            raise Reject
        to_selected()
        cj = 0
        while h.here.kind == "column":
            cj = save_pair(cj)
            h.here.cursor = bool(h.here.pair)
            h.step(1)
        if not cj:
            raise Reject
        parity = (ri ^ cj) & 1
        h.seek(1, lambda x: x.kind == "row" and x.pair)
        h.step(1)
        while h.here.kind == "coefficient":
            coefficient = h.here.data
            h.here.cursor = True
            h.step(-1)
            h.seek(-1, lambda x: x.cursor)
            assert h.here.kind in ("column", "tail")
            parity ^= coefficient & h.here.data
            h.here.cursor = False
            h.step(1)
            if h.here.kind in ("column", "tail"):
                h.here.cursor = True
                h.step(1)
            h.seek(1, lambda x: x.cursor)
            assert h.here.kind == "coefficient"
            h.here.cursor = False
            h.step(1)
        h.seek(-1, lambda x: x.kind == "left")
        while h.here.kind != "right":
            if h.here.kind == "row":
                parity ^= take()
            h.step(1)
        to_selected()
        h.seek(1, lambda x: x.kind == "tail")
        h.step(-1)
        while h.here.kind == "column":
            compare()
            h.step(-1)
        h.seek(1, lambda x: x.kind == "right")
        while h.here.kind != "left":
            if h.here.kind == "row":
                compare()
            h.step(-1)
        return not parity and next(stream, None) is None
    except Reject:
        return False


class Gates:
    """Paid AND/OR/NOT/constant DAG. Evaluate a batch with Python integers."""

    def __init__(self, n):
        self.n = n
        self.gates = []
        self.zero = self.add("zero", 0, 0)

    def add(self, name, x, y):
        out = self.n + len(self.gates)
        assert 0 <= x < out and 0 <= y < out
        self.gates.append((name, x, y))
        return out

    def both(self, x, y):
        return self.add("and", x, y)

    def either(self, x, y):
        return self.add("or", x, y)

    def flip(self, x):
        return self.add("not", x, x)

    def xor(self, x, y):
        return self.both(self.either(x, y), self.flip(self.both(x, y)))

    def merge(self, signals, op):
        out = self.zero
        for x in signals:
            out = op(out, x)
        return out

    def field(self, wires):
        seen = double = self.zero
        for x in wires:
            double = self.either(double, self.both(seen, x))
            seen = self.either(seen, x)
        good = self.both(seen, self.flip(double))
        sign = self.merge(wires[1::2], self.either)
        base = [self.either(x, y) for x, y in zip(wires[::2], wires[1::2])]
        return good, sign, base

    def run(self, words):
        assert all(len(w) == self.n for w in words)
        values = [sum(bit << i for i, bit in enumerate(col)) for col in zip(*words)]
        mask = (1 << len(words)) - 1
        for kind, a, b in self.gates:
            x, y = values[a], values[b]
            if kind == "and":
                value = x & y
            elif kind == "or":
                value = x | y
            elif kind == "not":
                value = mask ^ x
            else:
                assert kind == "zero"
                value = 0
            values.append(value)
        return bits(values[-1], len(words))


def circuit(b, D, records):
    m = len(records)
    p, n = 2*m + 2*b, 5*m + 4*b
    g = Gates(n)
    ok, ri, rows = g.field(range(2*m))
    valid, cj, cols = g.field(range(2*m, p))
    ok = g.both(ok, valid)
    for a in range(p):
        ok = g.both(ok, g.flip(g.xor(a, n-1-a)))
    H = [g.merge((v for j, v in enumerate(cols) if D[j+h]), g.either)
         for h in range(2*b)]
    w = max(1, b.bit_length()-1)
    bank = []
    for j in range(0, 2*b, w):
        chunk = [g.zero]
        for v in H[j:j+w]:
            chunk += [g.xor(v, root) for root in chunk]
        bank.append(chunk)
    result = g.zero
    for row, c in zip(rows, records):
        value = g.zero
        for j in range(0, len(c), w):
            pick = sum(x << h for h, x in enumerate(c[j:j+w]))
            value = g.xor(value, bank[j//w][pick])
        result = g.either(result, g.both(row, value))
    odd = g.merge([ri, cj, result, *range(p, p+m)], g.xor)
    g.both(ok, g.flip(odd))
    return g


def cases(rng, A, b):
    m = len(A)
    n = 5*m + 4*b
    if b == 1:
        yield from product(range(2), repeat=n)
        return
    for i, j in product(range(2*m), range(2*b)):
        y = bits(rng.getrandbits(m), m)
        query = valid_word(address(i, 2*m), address(j, 2*b), y)
        yield query
        pivot = 2*m + 2*b
        yield query[:pivot] + (1-y[0],) + query[pivot+1:]
    # Exercise late copy mismatches, parity flips and both one-hot checks.
    for _ in range(24):
        i, j = rng.randrange(2*m), rng.randrange(2*b)
        y = bits((A[i//2] >> (j//2) ^ i ^ j) & 1, m)
        I, J = address(i, 2*m), address(j, 2*b)
        query = valid_word(I, J, y)
        assert decide(A, b, query)
        yield query
        for a in [rng.randrange(n), i, j+2*m, n-1-i, n-1-2*m-j]:
            yield query[:a] + (1-query[a],) + query[a+1:]
        yield valid_word((0,)*(2*m), J, y)
        yield valid_word(I, (1,)*(2*b), y)
        yield bits(rng.getrandbits(n), n)


def run():
    rng = Random(5031)
    totals = [0, 0, 0]
    for b in (1, 2, 3, 5, 8):
        m = b*b
        bank = [(D, chart(b, D)) for D in range(1 << (3*b-1))] if b <= 3 else [
            (D, chart(b, D)) for D in (rng.getrandbits(3*b-1) for _ in range(4))]
        for weight in (0, 1, 4):
            spec = []
            for _ in range(m):
                mask = sum((rng.randrange(4) < weight) << j for j in range(b))
                spec.append((mask, rng.getrandbits(b) & mask))
            A, D, records = complete(b, spec, bank)
            for row, (mask, val) in zip(A, spec):
                assert row & mask == val
            s = sum(mask.bit_count() for mask, _ in spec)
            g = circuit(b, D, records)
            tape = prepare(b, D, records)
            assert len(tape) <= 50*(m+s)
            assert len(g.gates) <= 140*m + 8*s//max(1, b.bit_length()-1)
            queries = list(cases(rng, A, b))
            answers = g.run(queries)
            farthest = 0
            for query, answer in zip(queries, answers, strict=True):
                head = Head(tape)
                assert machine(head, query) == answer == decide(A, b, query)
                assert head.moves <= 12*len(tape) + 40*m
                farthest = max(farthest, head.moves)
                totals[0] += 1
                totals[1] += answer
            valid = next(q for q, a in zip(queries, answers) if a)
            for wrong in [valid[:t] for t in range(len(valid))] + [valid+(x,) for x in (0,1)]:
                assert not machine(Head(tape), wrong)
                totals[2] += 1
            print(f"b={b} s={s} gates={len(g.gates)} cells={len(tape)} max moves={farthest}")
    print(f"comparisons={totals[0]} accepts={totals[1]} wrong lengths={totals[2]}")


if __name__ == "__main__":
    run()
