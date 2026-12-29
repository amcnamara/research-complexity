"""Physical circuit replay for the finite layout in grid.py."""
from itertools import product
from random import Random
from grid import (cases, p, M, W, R, H, S, BANKS, REPS, MARK, MODE,
                  test_print, offset)


def examples():
    labels = {}
    for side, slot, d in product((0, 1), (0, 1), range(W)):
        for n in range(1, M):
            if n == 1 << d:
                continue
            i, j = (n, 1 << d) if side else (n ^ (1 << d), n)
            for bit, word in enumerate(cases.pair(side, i, j, slot)):
                assert labels.setdefault(word, bit) == bit
    number = len(labels)
    rng = Random(37)
    for b in range(len(BANKS)):
        for mode, selected in [
                (0, [(b, 0, 1), (b, 0, 2)]),
                (1, [(b, 0, 1), (b, 1, 1), ((b+1) % len(BANKS), 3, 0)]),
                (2, [(b, 2, 0), (b, 2, 2)]),
                (0, rng.sample(REPS, 2))]:
            for digits in product((0, 1), repeat=len(selected)):
                word = test_print(mode, selected, digits)
                want = int((all if mode else any)(digits))
                assert labels.setdefault(word, want) == want
    # Bit i of a column corresponds to input i in the insertion order.
    xs = list(labels)
    mask = (1 << len(xs))-1
    raw = [int("".join(bits), 2) for bits in zip(*reversed(xs))]
    answers = int("".join(map(str, reversed(list(labels.values())))), 2)
    return raw + [0, mask], answers, (1 << number)-1


def position(side, j, slot, d):
    return len(p.HEADER) + (side*M+j)*p.BITS + 2 + W*slot + W-1-d


def flag(i):
    return len(p.HEADER) + (i+1)*p.BITS-4


class Circuit:
    def __init__(self, bypass=False):
        self.raw = p.N + 2
        self.graph = []
        self.plain = set()
        self.dirty = set()
        self.root = self.build(bypass)

    def gate(self, op, a, b):
        k = self.raw + len(self.graph)
        self.graph.append((op, a, b))
        if op == "!":
            if a in self.plain:
                self.plain.add(k)
        elif min(a, b) not in (p.N, p.N+1) and max(a, b) not in (p.N, p.N+1):
            self.plain.add(k)
            if a in self.plain or b in self.plain:
                assert a >= self.raw and b >= self.raw
                self.dirty.add(k)
        return k

    def neg(self, a):
        return self.gate("!", a, a)

    def guard(self, a):
        return self.gate("|", a, p.N)

    def safe(self, op, a, b):
        assert a not in self.plain and b not in self.plain
        return self.guard(self.gate(op, a, b))

    def fold(self, op, items, safe=True):
        out, *rest = items
        for x in rest:
            out = (self.safe if safe else self.gate)(op, out, x)
        return out

    def mux(self, choose, a, b):
        x = self.safe("&", choose, a)
        y = self.safe("&", self.neg(choose), b)
        return self.safe("|", x, y)

    def build(self, bypass):
        pair = {u: self.gate("|", offset(u), offset(u)+p.BITS) for u in REPS}
        self.pair_end = self.raw + len(self.graph)
        cols = []
        for b, j in product(range(8), range(S)):
            xs = [self.gate("|", pair[b, i, j], pair[b, i+1, j]) for i in (0, 2)]
            cols.append(self.gate("&", *xs))
        join = self.fold("|", cols, False)
        c = self.gate("&", join, self.neg(join))
        self.clock = c
        rows = [self.fold("|", [p.N if bypass else c] +
                          [pair[b, i, j] for j in range(S)], False)
                for b, i in product(range(8), range(S))]
        self.chain_end = self.raw + len(self.graph)
        assert len(self.graph) == 3*len(REPS)+1
        switch = self.guard(c)
        cols = [self.guard(x) for x in cols]
        rows = [self.guard(x) for x in rows]
        def selected(seq, start):
            return self.fold("&", [self.safe("|", self.neg(flag(start+i)), z)
                                   for i, z in enumerate(seq)])
        inside = self.mux(flag(MODE[1]), selected(cols, 96), self.fold("|", rows))
        grid = self.mux(flag(MODE[0]), selected(rows, 64), inside)
        value = {}
        for key in product(range(2), range(2), range(W)):
            side, slot, d = key
            signals = [position(side, j, slot, d) for j in range(1, M)
                       if d >= R or j not in H]
            if d < R:
                b = BANKS.index(key)
                loc = slice(b*S, (b+1)*S)
                signals.append(self.mux(switch, self.fold("|", cols[loc]),
                                        self.fold("|", rows[loc])))
            value[key] = self.fold("|", signals)
        binary = self.fold("|", [len(p.HEADER)+(M+j)*p.BITS for j in range(1, M)])
        zero = [self.neg(self.fold("|", [value[1, slot, d] for d in range(W)]))
                for slot in range(2)]
        equal = []
        for d in range(W):
            a = self.safe("|", value[0, 0, d], value[0, 1, d])
            b = position(0, 0, 0, d)
            equal.append(self.mux(a, b, self.neg(b)))
        common = self.mux(binary, self.safe("|", *zero), self.fold("&", equal))
        return self.mux(self.safe("&", flag(MARK[0]), flag(MARK[1])), grid, common)

    def order(self, seed):
        # Random topological orders of the physical vertices, with all
        # duplicate ports retained. Only dirty steps can change the root.
        rng = Random(seed)
        todo = []
        left, consumers = {}, {}
        for i, (_, a, b) in enumerate(self.graph, self.raw):
            left[i] = 0
            for parent in (a, b):
                if parent >= self.raw:
                    left[i] += 1
                    consumers.setdefault(parent, []).append(i)
            if not left[i]:
                todo.append(i)
        count = 0
        while todo:
            k = rng.randrange(len(todo))
            todo[k], todo[-1] = todo[-1], todo[k]
            u = todo.pop()
            count += 1
            if u in self.dirty:
                yield u
            for v in consumers.get(u, ()):
                left[v] -= 1
                if left[v] == 0:
                    todo.append(v)
        assert count == len(self.graph)

    def evaluate(self, raw, flips):
        values = raw.copy()
        for k, (op, a, b) in enumerate(self.graph, self.raw):
            v = (raw[-1] ^ values[a]) if op == "!" else (
                values[a] | values[b] if op == "|" else values[a] & values[b])
            values.append(v ^ flips.get(k, 0))
        return values[self.root]


def run():
    raw, answer, common = examples()
    c = Circuit()
    assert c.evaluate(raw, {}) == answer
    for seed in range(5):
        flips = {}
        for g in c.order(seed):
            flips[g] = common
            assert c.evaluate(raw, flips) == answer
        assert set(flips) == c.dirty
    print(f"{common.bit_count()} common and {(raw[-1] ^ common).bit_count()} grid rows, "
          f"{len(c.graph)} gates, {len(c.dirty)} changing steps, five orders")
    # Ordinary row seeds are zero in both designs. With constant seeds,
    # all row chains can now freeze after pairs and before any column.
    d = Circuit(bypass=True)
    assert d.evaluate(raw, {}) == answer
    prefix = {g: common for g in d.dirty if d.clock < g < d.chain_end}
    wrong = d.evaluate(raw, prefix) ^ answer
    assert wrong and not wrong & ~common
    print(f"Removing the dependency changes {wrong.bit_count()} common answers at one prefix")


if __name__ == "__main__":
    run()
