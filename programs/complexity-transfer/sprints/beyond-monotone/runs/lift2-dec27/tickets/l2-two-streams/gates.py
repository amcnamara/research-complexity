"""Bit-parallel AND/OR/NOT gate replay. No dependencies outside Python."""
from itertools import product


class Gates:
    def __init__(self, mask):
        self.one = mask
        self.binary = self.unary = 0

    def meet(self, a, b):
        self.binary += 1
        return a & b

    def join(self, a, b):
        self.binary += 1
        return a | b

    def inv(self, a):
        self.unary += 1
        return self.one ^ a

    def fixed(self, x, width):
        return [(self.one, 0) if x >> i & 1 else (0, self.one)
                for i in reversed(range(width))]

    def xor(self, x, y):
        a, b = x
        c, d = y
        return (self.join(self.meet(a, d), self.meet(b, c)),
                self.join(self.meet(a, c), self.meet(b, d)))

    def maj(self, a, b, c):
        return self.join(self.meet(a, b), self.meet(self.join(a, b), c))

    def add(self, xs, ys, carry=0):
        assert len(xs) == len(ys)
        c = self.fixed(carry, 1)[0]
        result = []
        for x, y in zip(reversed(xs), reversed(ys)):
            result.append(self.xor(self.xor(x, y), c))
            c = tuple(self.maj(*lane) for lane in zip(x, y, c))
        return result[::-1]

    def fit(self, rows, earlier):
        # Monotone coefficients on original inputs and all earlier supplies.
        value = 0
        for subset, signal in enumerate(rows):
            for i, wire in enumerate(earlier):
                if subset >> i & 1:
                    signal = self.meet(signal, wire)
            value = self.join(value, signal)
        return value

    def compare(self, stream, head, boundary):
        supplies = [b for _, b in boundary]
        incoming = list(head)
        for row in stream:
            incoming.append(self.fit(row, supplies[len(head):len(incoming)]))
        assert len(incoming) == len(boundary)
        result = self.one
        for x, b in zip(reversed(incoming), reversed(supplies)):
            result = self.maj(x, b, result)
        return result

    def query(self, first, second, a):
        k = len(first)
        pairs = []
        for i, row in enumerate(first):
            c = self.fit(row, [b for b, _ in pairs])
            mid = self.fixed(0, 2) + pairs + self.fixed(1 << (k-i-1), k-i)
            bound = self.add(self.fixed(0, 1) + a, mid)
            b = self.compare(second, [0, self.one], bound)
            pairs.append((b, c))
        result = 0
        for b, c in reversed(pairs):
            result = self.maj(c, b, result)
        return self.join(result, self.compare(second, [0], a)), pairs

    def merge(self, first, second):
        k = len(first)
        t = []
        for j in range(k+1):
            a = t + self.fixed(1 << (k-j), k+1-j)
            digit, _ = self.query(first, second, a)
            t.append((digit, self.inv(digit)))
        _, opposite = self.query(first, second, self.add(t, self.fixed(1, k+1)))
        p = [(c, b) for b, c in opposite]
        q = self.add(t, self.fixed(1, 1) + opposite, 1)[1:]
        # Original final gates see all the actual supplies. Replay the
        # second producers too, checking each internal cut input.
        for j, row in enumerate(second):
            assert self.fit(row, [b for _, b in q[:j]]) == q[j][0]
        return p, q, t


def antichains(j):
    for flags in range(1 << (1 << j)):
        masks = [u for u in range(1 << j) if flags >> u & 1]
        if not any(x != y and x & y == x for x in masks for y in masks):
            yield flags


def data(k):
    # Enumerate every monotone truth table on each preceding cut list
    # through its unique antichain of minimal true subsets.
    tables = list(product(*(antichains(j) for j in range(k))))
    n = len(tables)
    one = (1 << (n*n)) - 1
    block = (1 << n) - 1
    repeat = one // block

    def encode(values, first):
        if first:
            return sum(1 << (n*i) for i, value in enumerate(values) if value)*block
        return sum(1 << i for i, value in enumerate(values) if value)*repeat

    def prepare(first):
        stream = [[encode([t[j] >> u & 1 for t in tables], first)
                   for u in range(1 << j)] for j in range(k)]
        # Independent scalar replay on each table, with no shifted queries.
        true = []
        for t in tables:
            rank = supplied = 0
            for j, flags in enumerate(t):
                actual = any(flags >> i & 1 and i & supplied == i for i in range(1 << j))
                rank = 2*rank + actual
                supplied |= (1 - actual) << j
            true.append(rank)
        return stream, true

    return one, prepare(True), prepare(False)


def check(k):
    one, (first, p), (second, q) = data(k)
    m = len(p)
    n = 1 << k
    sums = [x+y for x in p for y in q]

    def pack(values):
        raw = bytearray((len(sums)+7)//8)
        for i, b in enumerate(values):
            raw[i//8] |= int(b) << (i%8)
        return int.from_bytes(raw, "little")

    def verify(rails, nums):
        for j, (hi, lo) in enumerate(reversed(rails)):
            assert hi ^ lo == one and hi == pack(x >> j & 1 for x in nums)

    test = Gates(one)
    for a in range(2*n):
        out, _ = test.query(first, second, test.fixed(a, k+1))
        assert out == pack(x >= a for x in sums)
    assert test.unary == 0
    original = Gates(one)
    for j, row in enumerate(first):
        original.fit(row, [0]*j)
    size = original.binary
    g = Gates(one)
    a, b, t = g.merge(first, second)
    verify(a, [x for x in p for _ in q])
    verify(b, q*m)
    verify(t, sums)
    assert g.unary == k+1
    assert g.binary + g.unary <= ((k+2)**2+1)*size + 100*(k+2)**3
    print(k, m*m, 2*n*m*m, size, g.binary, g.unary)


if __name__ == "__main__":
    print("k pairs constant_queries binary_per_original merged_binary NOT")
    for width in range(5):
        check(width)
