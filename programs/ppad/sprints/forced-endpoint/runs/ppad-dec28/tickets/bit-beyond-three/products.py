"""Replay the two-step product template and the two line operations."""
from collections import Counter
from itertools import combinations, product
from random import Random

from incidence import pinned

p = pinned("bit-shared-crossings", "pins", "a88b85e1895c63454c88bb560c146370e79d0ade")
zero = p.const(0)
one = p.const(1)
rng = Random(781)


def gate(i, j, table):
    if i < j:
        return p.pair(i, j, table)
    return p.pair(j, i, table[0]+table[2]+table[1]+table[3])


class Layout:
    def __init__(self, m, r):
        self.m, self.r = m, r
        self.d = 1 << r
        self.base = (80 // self.d+1)*self.d
        self.end = self.base+11*self.d
        assert self.end-1 <= m
        self.rows = [i for i in range(80, m) if not self.base <= i+1 < self.end]
        self.fields = list(product(range(2), self.rows, range(2)))
        w = m.bit_length()
        self.offsets = [(s*m+i)*(6+2*w)+2+(f+1)*w-1-j
                        for s, i, f in self.fields for j in range(r)]

    def loc(self, block, off=0):
        return self.base-1 + block*self.d + off

    def template(self, asked):
        assert len(asked) <= self.d
        s, b = [zero]*self.m, [zero]*self.m
        s[0], s[1], s[2], b[1] = p.copy(1), one, p.copy(1), p.copy(2)
        for off in range(self.d-1):
            for block in (1, 2):
                i = self.loc(block, off)
                s[i], b[i] = one, p.copy(2)
            for block in (3, 4):
                s[self.loc(block, off)] = p.copy(1)
        for side, arr in enumerate([s, b]):
            for v in self.rows:
                names = [self.loc(1+2*side+slot if (side, v, slot) in asked else 10*slot)
                         for slot in (0, 1)]
                assert names[0] < names[1]
                arr[v] = p.pair(*names, "0111")
        targets = sorted({(side, v) for side, v, _ in asked})
        guards = [self.loc(8, j) for j in range(len(targets))]
        for (side, v), g in zip(targets, guards):
            test = gate(v, g, "0010")
            s[g], b[g] = (test, p.copy(g)) if side else (p.copy(g), test)
        raw = p.encode(s)+p.encode(b)
        assert all(raw[i] == "0" for i in self.offsets)
        return raw, guards

    def replay(self, base, guards, words, asked):
        data = list(base)
        bits = [(z >> j) & 1 for z in words for j in range(self.r)]
        for i, bit in zip(self.offsets, bits, strict=True):
            data[i] = str(bit)
        raw = "".join(data)
        n = len(raw)//2
        s, b = p.decode(raw[:n], self.m), p.decode(raw[n:], self.m)
        start = [0]*self.m
        assert [p.value(row, start) for row in b] == start
        expected = all(w == self.d-1 for field, w in zip(self.fields, words) if field in asked)
        # The reader uses only the four high block numbers and the OR lines.
        lookup = True
        for (side, v, slot), word in zip(self.fields, words):
            name = (s if side == 0 else b)[v][0][slot]+1
            block, low = divmod(name-self.base, self.d)
            assert low == word
            flag = block == 1+2*side+slot
            assert flag == ((side, v, slot) in asked)
            if flag:
                failures = [1 ^ ((low >> j) & 1) for j in range(self.r)]
                ors = [any(failures[i:i+2]) for i in range(0, self.r, 2)]
                lookup &= not any(ors)
        assert lookup == expected
        previous = start
        times = []
        for x1, x2 in product((0, 1), repeat=2):
            x, y = start.copy(), start.copy()
            x[1:3] = x1, x2
            for i in (1, 2):
                y[i] = p.value(s[i], x)
            if any(x[i] != p.value(b[i], y) for i in (1, 2)):
                continue
            assert x2 == 0 and y[1:3] == [1, x1]
            times.append(x1)
            for i in [0, *range(self.base-1, self.end-1), *self.rows]:
                if i not in guards:
                    x[i], y[i] = p.value(b[i], y), p.value(s[i], x)
            allowed = True
            for g in guards:
                sols = []
                for a, z in product((0, 1), repeat=2):
                    x[g], y[g] = a, z
                    if p.value(b[g], y) == a and p.value(s[g], x) == z:
                        sols.append((a, z))
                assert sols == [] or sols == [(0, 0)]
                allowed &= bool(sols)
                x[g] = y[g] = 0
            assert allowed == (not x1 or expected)
            if allowed:
                assert x == previous and y != start
                assert [p.value(row, x) for row in s] == y
                assert [p.value(row, y) for row in b] == x
                previous = y
        assert times == [0, 1] and previous[0] == expected
        return previous[0]


def prints():
    layout = Layout(104, 1)
    counts = Counter()
    for size in range(layout.d+1):
        for asked in combinations(layout.fields, size):
            base, guards = layout.template(asked)
            for words in product((0, 1), repeat=len(layout.fields)):
                counts[layout.replay(base, guards, words, asked)] += 1
    print("All small product cubes", sorted(counts.items()), flush=True)
    layout = Layout(271, 4)
    counts = Counter()
    for size in range(1, layout.d+1):
        for _ in range(4):
            asked = rng.sample(layout.fields, size)
            base, guards = layout.template(asked)
            words = [15 if f in asked else rng.randrange(16) for f in layout.fields]
            counts[layout.replay(base, guards, words, asked)] += 1
            for field in asked:
                i = layout.fields.index(field)
                words[i] ^= 1 << rng.randrange(4)
                counts[layout.replay(base, guards, words, asked)] += 1
                words[i] = 15
    print("Larger products", sorted(counts.items()))


def mixed(q, mask, pattern):
    rows = cols = 0
    for j, x in zip(mask, pattern):
        a, b = divmod(j, q)
        rows |= x << a
        cols ^= x << b
    return rows, cols


def test_lines(q=4):
    checked = 0
    for k in range(4):
        for mask in combinations(range(q*q), k):
            values = {mixed(q, mask, x) for x in product((0, 1), repeat=k)}
            assert len(values) == 1 << k
            checked += 1 << k
    mask = [0, q, 1, q+2]
    assert mixed(q, mask, (0, 0, 1, 1)) == mixed(q, mask, (1, 1, 1, 1))
    print("Sparse mixed readouts", checked, "four-cell collision checked")


if __name__ == "__main__":
    test_lines()
    prints()
