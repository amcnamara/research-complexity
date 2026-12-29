"""Replay the new list settings. Only the reduced clock and guard choices
of this printed template are enumerated. No search on individual graphs.
"""
from itertools import product
from pathlib import Path
from random import Random
from subprocess import check_output
from types import ModuleType

ROOT = Path(__file__).resolve().parents[8]
PINS = Path(__file__).resolve().parent.parent / "bit-shared-crossings/pins.py"
PIN = "a88b85e1895c63454c88bb560c146370e79d0ade"
source = check_output(["git", "show", PIN+":"+str(PINS.relative_to(ROOT))], cwd=ROOT)
assert source == PINS.read_bytes()
pins = ModuleType("pins")
exec(compile(source, str(PINS), "exec"), vars(pins))
zero = pins.const(0)
one = pins.const(1)


def rule(i, j, table="0001"):
    return (pins.pair(i, j, table) if i < j else
            pins.pair(j, i, table[0]+table[2]+table[1]+table[3]))


class Print:
    # Internal vertex coordinates use zero-based indices. Names in the
    # actual print are one-based, including the aligned block starts.
    def __init__(self, m, r, literals, answers, *, joint=False):
        self.m, self.r = m, r
        self.d, self.L = len(literals), len(answers)
        assert 1 <= self.d <= 5 and self.L == self.d+1
        self.lit, self.labels = literals, answers
        self.D = 1 << r
        self.base = (80//self.D+1)*self.D
        self.end = self.base+11*self.D
        assert self.end-1 <= m
        self.rows = [j for j in range(80, m) if not self.base <= j+1 < self.end]
        self.vars = list(product(self.rows, range(2), range(r)))
        self.n = len(self.vars)
        self.ts = list(range(1, self.L+1))
        masks = sorted(range(1 << self.L), key=int.bit_count)
        colour = sum(x << j for j, x in enumerate(answers))
        controls = [0]+list(range(1+self.L, self.L+len(masks)))
        self.idx = dict(zip([colour]+[j for j in masks if j != colour], controls))
        self.masks = masks
        # By default the argument indexes P alone.
        # In a joint list S comes first, followed by P.
        if not joint:
            self.lit = [(self.n+i, good) for i, good in self.lit]
        self.both = [(side, *var) for side in range(2) for var in self.vars]
        fields = sorted({self.both[j][:3] for j, _ in self.lit})
        self.by_row = sorted({(side, i) for side, i, _ in fields})
        self.guards = list(range(75, 75+len(self.by_row)))
        self.active = {k: i+1 for i, k in enumerate(fields)}
        self.s, self.p = [zero]*m, [zero]*m
        self.setup()

    def control(self, mask, forward):
        if not mask:
            return zero
        first = mask & -mask
        rest = mask ^ first
        i = first.bit_length()
        t = self.ts
        if rest:
            if forward:
                other = self.idx[rest >> 1]
                return (rule(t[0], other, "1101") if i == 1
                        else rule(self.idx[first >> 1], other, "0111"))
            a, b = [(x << 1) % (1 << self.L) for x in (first, rest)]
            if not b:
                return pins.copy(self.idx[a])
            return rule(self.idx[a], self.idx[b], "0111")
        if forward:
            return (pins.copy(t[0], "10") if i == 1
                    else rule(t[i-2], t[i-1], "0010"))
        if i == self.L:
            return zero
        return pins.copy(t[i]) if i+1 == self.L else rule(t[i], t[i+1], "0010")

    def setup(self):
        t = self.ts
        self.s[t[0]] = one
        self.s[t[1]] = pins.copy(t[0])
        for x, y, z in zip(t, t[1:], t[2:]):
            self.s[z] = rule(x, y)
        for x, y in zip(t, t[1:]):
            self.p[x] = pins.copy(y)
        for mask, j in self.idx.items():
            self.s[j], self.p[j] = self.control(mask, True), self.control(mask, False)
        for key, block in self.active.items():
            for offset in range(self.D):
                w = self.base+block*self.D+offset-1
                for j, (pin, good) in enumerate(self.lit, 1):
                    side, row, slot, digit = self.both[pin]
                    if key == (side, row, slot) and (offset >> digit & 1) != good:
                        if side:  # P reads at the head
                            self.s[w] = pins.copy(t[j-1])
                            if j+2 <= self.L:
                                self.p[w] = pins.copy(t[j+1])
                        else:  # S reads at the tail
                            self.s[w] = one if j == 1 else pins.copy(t[j-2])
                            self.p[w] = pins.copy(t[j])
                        break
        for v, (side, b) in zip(self.guards, self.by_row):
            test = rule(b, v, "0010")
            self.s[v], self.p[v] = (test, pins.copy(v)) if side else (pins.copy(v), test)

    def word(self, bits):
        maps = [self.s.copy(), self.p.copy()]
        for side, table in enumerate(maps):
            values = iter(bits[self.n*side:self.n*(side+1)])
            for i in self.rows:
                names = []
                for slot in range(2):
                    block = self.active.get((side, i, slot), 10*slot)
                    offset = sum(next(values) << d for d in range(self.r))
                    names.append(self.base+self.D*block+offset-1)
                assert names[0] < names[1]
                table[i] = pins.pair(*names, "0111")
        return "".join(pins.encode(a) for a in maps)

    def clocks(self, s, p):
        result = []
        for guess in product((0, 1), repeat=self.L):
            x, y = [0]*self.m, [0]*self.m
            for i, a in zip(self.ts, guess):
                x[i] = a
            for i in self.ts:
                y[i] = pins.value(s[i], x)
            if all(x[i] == pins.value(p[i], y) for i in self.ts):
                k = sum(guess)
                assert guess == tuple(int(i <= k) for i in self.ts)
                assert all(y[i] == int(i <= k+1) for i in self.ts)
                result.append((k, x, y))
        assert [k for k, _, _ in result] == list(range(self.L))
        return result

    def check(self, bits, baseline):
        word = self.word(bits)
        half = len(word)//2
        w = self.m.bit_length()
        assert half == self.m*(6+2*w)
        s, p = pins.decode(word[:half], self.m), pins.decode(word[half:], self.m)
        assert all(list(names) == sorted(names) for names, _ in s+p)
        offsets = [side*half+row*(6+2*w)+2+(slot+1)*w-1-digit
                   for side in range(2) for row, slot, digit in self.vars]
        assert len(set(offsets)) == 2*self.n
        assert {i for i, (u, v) in enumerate(zip(word, baseline)) if u != v} == {
            i for i, b in zip(offsets, bits) if b}
        start = [0]*self.m
        assert [pins.value(row, start) for row in p] == start
        stop = next((k for k, (i, good) in enumerate(self.lit, 1)
                     if bits[i] != good), self.L)
        previous = start
        for k, x, y in self.clocks(s, p):
            # These are the actual equations in dependency order.
            for j in [self.idx[mask] for mask in self.masks]+list(
                    range(self.base-1, self.end-1))+self.rows:
                x[j], y[j] = pins.value(p[j], y), pins.value(s[j], x)
            good = []
            for choice in product((0, 1), repeat=len(self.guards)):
                for v, bit in zip(self.guards, choice):
                    x[v] = bit
                    y[v] = pins.value(s[v], x)
                if all(x[v] == pins.value(p[v], y) for v in self.guards):
                    good.append(choice)
            assert good == ([(0,)*len(self.guards)] if k < stop else [])
            if good:
                for v in self.guards:
                    x[v] = y[v] = 0
                assert previous == x and y != start
                assert [pins.value(row, x) for row in s] == y
                assert [pins.value(row, y) for row in p] == x
                previous = y
        assert previous[0] == self.labels[stop-1]
        return stop, previous[0]


def tests():
    # Smallest cube, two rows with two one-bit fields each.
    for pins3 in [(0, 1, 2), (3, 0, 1)]:
        for signs in product((0, 1), repeat=2):
            yield Print(104, 1, list(zip(pins3, (signs[0], 1, signs[1]))), [0, 1, 0, 1])
    # Same field, different fields in a row, or five different rows.
    for indices in [(0, 1, 2, 3, 4), (0, 3, 7, 10, 12), (1, 7, 13, 19, 25),
                    (2, 2, 1, 0, 2)]:
        for labels in ([0, 1, 0, 1, 0, 1], [0, 1, 1, 0, 0, 1]):
            for signs in product((0, 1), repeat=2):
                yield Print(175, 3, list(zip(indices, (1, signs[0], 1, signs[1], 1))), labels)


if __name__ == "__main__":
    rng = Random(437)
    totals = {}
    for trial in tests():
        n = trial.n
        baseline = trial.word([0]*(2*n))
        selected = sorted({i for i, _ in trial.lit})
        full = trial.m == 104
        if full:
            assert n == 4
        stats = totals.setdefault(trial.m, [0, 0, 0, set()])
        stats[0] += 1
        for pattern in product((0, 1), repeat=2*n if full else len(selected)):
            bits = [rng.randrange(2) for _ in range(2*n)]
            for i, b in zip(range(2*n) if full else selected, pattern):
                bits[i] = b
            stop, colour = trial.check(bits, baseline)
            stats[colour+1] += 1
            stats[-1].add(stop)
    for m, (settings, blue, red, times) in totals.items():
        print(m, settings, blue, red, sorted(times))
