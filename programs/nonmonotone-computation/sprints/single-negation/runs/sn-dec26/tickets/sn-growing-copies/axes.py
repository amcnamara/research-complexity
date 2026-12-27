"""Exact finite checks of equations (3) to (7) on mixed test banks."""
from collections import Counter
from functools import cache
from itertools import product
from math import isqrt
from random import Random


def bits(z):
    while z:
        yield z & -z
        z &= z-1


def variations(r, inputs):
    for i in range(r):
        for x in inputs:
            yield i, x, (0,)*i + (x,) + (0,)*(r-i-1)


class Bank:
    """Each raw block has an answer bit and a private bit. Q is the dual."""
    def __init__(self, m, d, index):
        self.m = m
        self.d = d
        r = self.r = 2 + isqrt(d)
        assert d <= (m-1).bit_length()
        self.a = 2
        self.b = m - 1 - d - self.a
        assert self.b >= 2
        self.full = (1 << m)-1
        random = Random(217*m+47*d+index)
        if index <= r:
            # Constant labels and isolated axes, with some genuine mixed tests.
            self.conditions = [(0, 0)]*index
            self.conditions += [(1 << i, 1) for i in range(r)]
            self.conditions += [((1 << r)-1, 2)]*m
            self.conditions = self.conditions[:m-2]
        else:
            self.conditions = []
            for j in range(m-2):
                mask = random.randrange(1, 1 << r)
                need = random.randrange(mask.bit_count()+1+(index % 2))
                self.conditions.append((mask, need))
        self.table = {inputs: self.encode(inputs) for inputs in product(range(4), repeat=r)}
        self.single = {(i, x): self.table[v] for i, x, v in variations(r, range(4))}

    def encode(self, inputs):
        yes = (int(any(x & 1 for x in inputs[::2])) |
               2*int(any(x & 1 for x in inputs[1::2])))
        word = sum((x >> 1) << i for i, x in enumerate(inputs))
        return yes | sum(1 << (2+j) for j, (mask, need) in enumerate(self.conditions)
                         if (word & mask).bit_count() >= need)

    def gate(self, z, right):
        if right:
            return z & 3 == 3 or z.bit_count() > self.b
        return bool(z & 3) or z.bit_count() > self.a

    def options(self, anchor, live):
        return [((self.single[i, x] & ~anchor).bit_count(), i, x)
                for i in live for x in (0, 2)]


def check(bank, counts):
    m, d, r, a, b = bank.m, bank.d, bank.r, bank.a, bank.b
    full = bank.full
    # Check the exact lists of short sets, including acceptance outside the image.
    left = [z for z in range(full+1) if z.bit_count() <= a and bank.gate(z, False)]
    right = [z for z in range(full+1) if z.bit_count() <= b and bank.gate(z, True)]
    assert all(i & j for i in left for j in right)
    for inp, image in bank.table.items():
        union = 0
        for i, x in enumerate(inp):
            union |= bank.single[i, x]
        answer = any(x & 1 for x in inp)
        assert not union & ~image
        counts['strict'] += union != image
        assert any(not i & ~union for i in left) == answer
        assert any(not j & image for j in right) != answer
        counts['tuples'] += 1

    @cache
    def prune(z, depth, right):
        budget = b if right else a
        return bank.gate(z, right) and (not depth or
            sum(prune(z & ~bit, depth-1, right) for bit in bits(full)) >= m-budget)

    def verify(i, anchor, h, kind):
        patterns = [bank.single[i, x] & ~anchor for x in range(4)]
        for x, z in enumerate(patterns):
            if kind == 'left':
                value = prune(bank.single[i, x], h, False)
            elif kind == 'right':
                value = not prune(full ^ (anchor | z), h, True)
            else:
                terms = {p for y, p in enumerate(patterns) if y & 1 and p.bit_count() <= h}
                value = z.bit_count() > h or any(not t & ~z for t in terms)
            assert value == bool(x & 1)
            counts[kind] += 1

    def walk(path, anchor, live):
        if len(live) > 1:
            options = bank.options(anchor, live)
            largest = max(j for j, _, _ in options)
            for add, i, x in options:
                if add == largest:
                    union = anchor | bank.single[i, x]
                    walk(path+[(i, anchor, union.bit_count())], union, live-{i})
            return
        counts['paths'] += 1
        first, last = path[0][2], path[-1][2]
        if first <= a:
            verify(path[0][0], 0, 0, 'left')
        if last >= a+d:
            verify(next(iter(live)), anchor, 0, 'right')
        if first <= a or last >= a+d:
            return
        prices = [first-a] + [w-z.bit_count() for _, z, w in path[1:]] + [a+d-last]
        assert len(prices) == r and sum(prices) == d and min(prices) <= d//r
        counts['middle'] += 1
        verify(path[0][0], 0, prices[0], 'left')
        verify(next(iter(live)), anchor, prices[-1], 'right')
        for j, (i, z, _) in enumerate(path[1:], 1):
            verify(i, z, prices[j], 'list')
            counts['nonzero_interior'] += prices[j] > 0

    walk([], 0, set(range(r)))


def samples():
    for m, d in [(6, 0), (6, 1), (8, 2), (8, 3), (9, 4)]:
        for index in range(24):
            yield Bank(m, d, index)


if __name__ == "__main__":
    assert __debug__
    counts = Counter()
    for example in samples():
        check(example, counts)
        counts['banks'] += 1
    assert min(counts.values()) > 0
    print(dict(counts))
