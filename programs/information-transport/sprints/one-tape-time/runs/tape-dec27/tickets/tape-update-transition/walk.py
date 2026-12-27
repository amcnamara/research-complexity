"""Finite tests of the matching walk on two small evaluation catalogues."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from typing import NamedTuple


class Cell(NamedTuple):
    first: bool
    last: bool
    left: bool
    right: bool
    frame: int
    seed: int
    batch: int = 0
    acc: int = 0


def bits(a, width):
    return tuple((a >> i) & 1 for i in range(width))


def number(row):
    return sum(bit << i for i, bit in enumerate(row))


class Table:
    """Small direct generators independent of the interpolation used on tape."""
    def __init__(self, B):
        self.B = B
        self.q = 1 << B
        self.k = self.q // 2
        self.N = self.q * B
        self.K = self.k * B
        self.modulus = {2: 0b111, 3: 0b1011}[B]

    @cache
    def mul(self, x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            x <<= 1
            if x >= self.q:
                x ^= self.modulus
            y >>= 1
        return z

    def generate(self, coeff):
        for x in range(self.q):
            z = 0
            for a in reversed(coeff):
                z = self.mul(z, x) ^ a
            yield z

    @cache
    def basis(self, x, i):
        z = 1
        for j in range(self.k):
            if j != i:
                inv = next(a for a in range(self.q) if self.mul(a, i ^ j) == 1)
                z = self.mul(z, self.mul(x ^ j, inv))
        return z

    @cache
    def contribution(self, r, frame, seed, batch):
        m = r // self.B
        ans = 0
        for t in range(m):
            x = self.k + m * batch + t
            assert x < self.q
            z = 0
            for i in range(m):
                y = (seed >> (self.B * i)) & (self.q - 1)
                z ^= self.mul(self.basis(x, frame * m + i), y)
            ans |= z << (t * self.B)
        return ans

    @cache
    def lookup(self, r, op, view):
        """Only opcode, length parameters and read cells are available here."""
        f = view[:r]
        index, seed, batch, acc = (number(getattr(c, attr) for c in f)
                                   for attr in ('frame', 'seed', 'batch', 'acc'))
        if op in ('pass', 'last'):
            acc ^= self.contribution(r, index, seed, batch)
        if op == 'pass':
            f = view[r:]
        elif op == 'increment':
            batch += 1
        elif op == 'copy_left':
            batch = number(c.batch for c in view[r:])
            acc = 0
        else:
            assert op == 'last'
        assert 0 <= batch < 2**r and 0 <= acc < 2**r
        out = tuple(c._replace(batch=j, acc=a)
                    for c, j, a in zip(f, bits(batch, r), bits(acc, r), strict=True))
        return view[:r] + out if op == 'pass' else out + view[r:]


class Tape:
    def __init__(self, table, r, past):
        self.table = table
        self.cells = [
            Cell(i % r == 0, i % r == r - 1, i < r, i >= table.K - r,
                 bits(i // r, r)[i % r], past[i] if i < len(past) else 0)
            for i in range(table.K)
        ]
        self.r = r
        self.h = len(past)
        self.moves = 0
        self.max_span = 0

    def step(self, d):
        assert d in (-1, 1)
        self.h += d
        assert 0 <= self.h < len(self.cells)
        self.moves += 1

    def previous(self):
        self.step(-1)
        while not self.cells[self.h].first:
            self.step(-1)

    def command(self, op):
        length = self.r * (2 if op in ('pass', 'copy_left') else 1)
        start = self.h
        assert self.cells[start].first
        self.max_span = max(self.max_span, length)
        view = [self.cells[self.h]]
        for _ in range(1, length):
            self.step(1)
            view.append(self.cells[self.h])
        out = self.table.lookup(self.r, op, tuple(view))
        assert len(out) == length
        for c in reversed(out):
            self.cells[self.h] = c
            if self.h != start:
                self.step(-1)
        assert self.h == start

    def decide(self, future):
        tape = self.cells
        i = 0
        while True:
            c = tape[self.h]
            tape[self.h] = c._replace(seed=future[i])
            i += 1
            if c.right and c.last:
                break
            self.step(1)
        while not (tape[self.h].left and tape[self.h].first):
            self.step(-1)
        ok = True
        while True:
            while not tape[self.h].right:
                self.command('pass')
                self.step(1)
                while not tape[self.h].first:
                    self.step(1)
            self.command('last')
            while True:
                c = tape[self.h]
                ok &= c.acc == future[i]
                i += 1
                if c.last:
                    break
                self.step(1)
            if i == len(future):
                return ok
            while not tape[self.h].first:
                self.step(-1)
            self.command('increment')
            while not tape[self.h].left:
                self.previous()
                self.command('copy_left')


def check(B):
    t = Table(B)
    prefix = t.K // 2
    words = set()
    groups = defaultdict(list)
    for coeff in product(range(t.q), repeat=t.k):
        row = tuple(t.generate(coeff))
        groups[row[:t.k // 2]].append(row[t.k // 2:])
        words.add(tuple(bit for x in row for bit in bits(x, B)))
    assert len(words) == 1 << t.K and len(groups) == 1 << prefix
    projections = 0
    for group in groups.values():
        assert len(group) == 1 << prefix
        for js in combinations(range(t.q - t.k // 2), t.k // 2):
            counts = Counter(tuple(row[j] for j in js) for row in group)
            assert len(counts) == 1 << prefix and set(counts.values()) == {1}
            projections += 1
    print(f'B={B} legal={len(words)} fixed-prefix marginal checks={projections}')
    for r in (B, 2*B) if B == 3 else (B,):
        def trial(x):
            m = Tape(t, r, x[:prefix])
            assert m.decide(x[prefix:]) == (x in words)
            assert tuple(c.seed for c in m.cells) == x[:t.K]
            assert m.max_span == 2 * r
            assert m.moves <= 16 * t.N * t.K // (2 * r)
            return m.moves

        if B == 2:
            moves = Counter(trial(x) for x in product((0, 1), repeat=t.N))
        else:
            moves = Counter()
            for j, x in enumerate(sorted(words)):
                moves[trial(x)] += 1
                i = prefix + j % (t.N - prefix)
                y = x[:i] + (1 - x[i],) + x[i+1:]
                assert y not in words
                moves[trial(y)] += 1
        print(f'  span={2*r} inputs={moves.total()} moves by frequency={dict(moves)}')


if __name__ == '__main__':
    check(2)
    check(3)
