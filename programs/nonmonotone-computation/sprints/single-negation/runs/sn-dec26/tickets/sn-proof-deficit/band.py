"""Exact truth-table checks for band.md. Each bit position is a label word."""
from functools import reduce
from itertools import product, combinations
from operator import and_, or_
from collections import Counter

L = 3
CORE = (1 << L) - 1
WORDS = range(1 << L)


def united(bits):
    return reduce(or_, bits, 0)


def reverse(bits, width):
    return int(format(bits, f'0{width}b')[::-1], 2)


class Cube:
    def __init__(self, m):
        self.size = 1 << m
        self.one = (1 << self.size) - 1
        self.m = m
        self.bits = [self.one // ((1 << (1 << i)) + 1) << (1 << i)
                     for i in range(m)]

    def up(self, bits):
        for i, yes in enumerate(self.bits):
            bits |= (bits << (1 << i)) & yes
        return bits

    def short(self, limit):
        return sum(1 << i for i in range(self.size) if i.bit_count() <= limit)

    def all(self, bits):
        return reduce(and_, bits, self.one)

    def atleast(self, bits, t):
        return united(self.all(term) for term in combinations(bits, t))


def instances(k, w):
    # Both exteriors are fully prescribed and the middle may have holes.
    choices = [(0, 1, None) if k < x.bit_count() <= k + w else (0, 1)
               for x in WORDS]
    for labels in product(*choices):
        bad = any(labels[x] == 1 and labels[y] == 0 and x & y == x
                  for x, y in product(WORDS, repeat=2))
        if not bad:
            yield labels


def circuit(cube, side, proposal, k, w, aux, debt):
    # Given a right (side=0) core label word, the original word is its complement.
    raw = cube.bits[:L]
    flag, other = cube.bits[L:L+2][::1 if side else -1]
    pad = [cube.bits[i] for i in aux]
    p = len(pad)
    # One two-position block, so the candidate witness is one bit.
    base = k + 1 + p - debt
    assert 2 <= base and p >= 1 + debt + w
    term = other
    positive = [x for x in WORDS if proposal[x if side else CORE ^ x] == side]
    exterior = united(cube.all(raw[i] for i in range(L) if x >> i & 1)
                      for x in positive if x.bit_count() <= k)
    term |= exterior & cube.all(pad[:p-debt])
    for j in range(1, w+1):
        layer = k + j
        required = p - debt - j
        mask = cube.atleast(raw, layer) & cube.atleast(pad, required)
        mask &= (pad[0] | pad[1]) & cube.all(pad[2:2+required-1])
        negative = [cube.atleast(raw[:i] + raw[i+1:], layer) for i in range(L)]
        # An exact layer verifier can have arbitrary behavior off that layer.
        # Here give it spurious accepting rows at every different weight.
        for x in WORDS:
            if x.bit_count() == layer and x not in positive:
                continue
            witness = (x.bit_count() + x + side) % 2
            detect = pad[1-witness]  # all other labels in the block
            read = cube.all(raw[i] if x >> i & 1 else negative[i] for i in range(L))
            term |= mask & detect & read
    table = flag & term
    assert cube.up(table) == table
    return table, base


def run(k, w, m):
    cube = Cube(m)
    d = (m-1).bit_length()
    p = 2 + w
    dl, dr = 1, d-w-1
    left, right = range(L+2, L+2+p), range(L+2+p, m)
    counted = Counter()
    for label in instances(k, w):
        u, a = circuit(cube, 1, label, k, w, left, dl)
        v, b = circuit(cube, 0, label, L-k-w-1, w, right, dr)
        assert a + b + d + 1 == m
        yes = cube.up(u & cube.short(a))
        no = cube.up(v & cube.short(b))
        # A disjoint short pair exists iff some word enables the first
        # and its complement enables the second.
        assert not (yes & reverse(no, cube.size))
        counted['presentations'] += 1
        counted['partial'] += None in label
        counted['independent words'] += cube.size
        for x in WORDS:
            if label[x] is None:
                continue
            # Exterior circuits are the low-one and high-zero closures.
            low = any(label[y] == 1 and y.bit_count() <= k and y & x == y for y in WORDS)
            high = not any(label[y] == 0 and y.bit_count() > k+w and y & x == x for y in WORDS)
            first = low or x.bit_count() >= k+1
            second = high and x.bit_count() >= k+w+1
            z = x | (first << L) | (second << (L+1)) | (((1 << p)-1) << (L+2))
            assert (yes >> z) & 1 == label[x]
            assert (no >> (cube.size-1-z)) & 1 == 1-label[x]
            counted['prescribed codes'] += 1
    return counted


def control():
    # m=6, d=3, a=b=1. Left bank = (x,0,1,0,0,0).
    cube = Cube(6)
    x, unused, fixed = cube.bits[:3]
    yes = cube.up((x | unused) & cube.short(1))
    no = cube.up((x | fixed) & cube.short(1))
    for bit in range(2):
        y = 4 | bit
        assert (yes >> y) & 1 == bit
        assert (no >> (63-y)) & 1 == 1-bit
    assert (yes >> 2) & 1 and (no >> 4) & 1 and 2 & 4 == 0
    return (yes & reverse(no, 64)).bit_count()


if __name__ == '__main__':
    for args in [(1, 1, 12), (0, 2, 13)]:
        print(args, dict(run(*args)))
    print("inconsistent prescribed closures after dropping global intersection", control())
