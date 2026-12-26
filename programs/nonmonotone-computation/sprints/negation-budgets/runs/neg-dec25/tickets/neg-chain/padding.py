"""Finite controls for padding.md. Run with Python 3.12+ and assertions on."""

from itertools import product


def words(n):
    return product((0, 1), repeat=n)


def falls(bits):
    return sum(x > y for x, y in zip(bits, bits[1:]))


def decreases(table):
    """Chain maxima to every point, on the full cube (data bits first)."""
    d = [0]
    for x in range(1, len(table)):
        parents = (x ^ (1 << i) for i in range(x.bit_length()) if x & (1 << i))
        d.append(max(d[y] + (table[y] > table[x]) for y in parents))
    return d


def padded(f, left, right, total):
    a = len(left)
    c = a + (len(f).bit_length() - 1 if total else 0)
    table = []
    for y in range(len(f) << (a + len(right))):
        w = (y if total else y // len(f)).bit_count()
        if w < a:
            table.append(left[w])
        elif w <= c:
            table.append(f[y % len(f)])
        else:
            table.append(right[w - c - 1])
    return table


def pack(bits):
    return sum(int(bit) << i for i, bit in enumerate(bits))


class Gates:
    """A wire holds its test vector. Charge each call, reuse returned wires freely."""

    def __init__(self, rows, n):
        self.one = (1 << len(rows)) - 1
        self.inputs = [pack(x >> i & 1 for x in rows) for i in range(n)]
        self.binary = 0
        self.transcript = []

    def meet(self, x, y):
        self.binary += 1
        return x & y

    def join(self, x, y):
        self.binary += 1
        return x | y

    def inv(self, x):
        self.transcript.append(x)
        return self.one ^ x

    def thresholds(self, inputs):
        tests = [self.one]
        for x in inputs:
            tests = [self.one] + [
                self.join(z, self.meet(x, y)) for y, z in zip(tests, tests[1:] + [0])
            ]
        return tests + [0]

    def realize(self, slots, cut):
        """Full binary tree. One inverted comparison per depth, including sparse ranks."""
        q = (slots - 1).bit_length()
        flags = [self.one]
        for depth in range(q):
            wire = 0
            for j, flag in enumerate(flags):
                split = (2*j + 1) << (q-depth-1)
                test = cut(2*split) if split < slots else 0
                wire = self.join(wire, self.meet(flag, test))
            inverse = self.inv(wire)
            flags = [self.meet(flag, side) for flag in flags for side in (inverse, wire)]
        answer = 0
        for i in range(slots):
            answer = self.join(answer, self.meet(flags[i], cut(2*i + 1)))
        assert len(self.transcript) == q
        return answer

    def records(self, rows):
        return [sum((v >> x & 1) << i for i, v in enumerate(reversed(self.transcript)))
                for x in range(len(rows))]


def verify_padding(m, f, left, right, total, spare):
    """Use small monotone DNFs only for the core cuts. No circuit minimization."""
    t = len(left) + len(right)
    n = m + t
    a = len(left)
    c = a + (m if total else 0)
    A, B = falls(left + f[:1]), falls(f[-1:] + right)
    d = decreases(f)
    r = 1 + d[-1] + spare
    G = padded(f, left, right, total)
    assert decreases(G)[-1] == d[-1] + A + B
    rows = range(1 << n)
    gates = Gates(rows, n)
    tests = gates.thresholds(gates.inputs if total else gates.inputs[m:])
    prefix = [2*falls(left[:i+1]) + bit for i, bit in enumerate(left)]
    suffix = [2*(A+r-1+falls(f[-1:] + right[:i+1])) + bit for i, bit in enumerate(right)]
    middle = [2*(A+i) + bit for i, bit in zip(d, f)]
    lower, upper = 2*A + f[0], 2*(A+r-1) + f[-1]

    def cut(j):
        if j <= lower:
            return tests[sum(v < j for v in prefix)]
        if j > upper:
            return tests[c+1+sum(v < j for v in suffix)]
        out = 0
        for x, value in enumerate(middle):
            if value >= j:
                term = gates.one
                for i in range(m):
                    if x >> i & 1:
                        term = gates.meet(term, gates.inputs[i])
                out = gates.join(out, term)
        return gates.join(tests[c+1], gates.meet(tests[a], out))

    slots = A + r + B
    assert gates.realize(slots, cut) == pack(G)
    records = gates.records(rows)
    for y in rows:
        w = (y if total else y >> m).bit_count()
        expected = (prefix[w] if w < a else
                    middle[y % len(f)] if w <= c else suffix[w - c - 1])
        assert 2*records[y] + G[y] == expected
    face = ((1 << a) - 1) << m
    assert [records[face+x] - A for x in range(len(f))] == d


def powers():
    # One row per weight for the symmetric constructions only.
    lengths = sorted({(1 << p) + shift for p in range(1, 8)
                      for shift in (-2, -1, 0, 1)})
    for n in lengths:
        rows = [(1 << i) - 1 for i in range(n+1)]
        counts = []
        for start in (0, 1):
            vals = [start ^ (i & 1) for i in range(n+1)]
            d = falls(vals)
            assert d == (n + start) // 2
            gates = Gates(rows, n)
            # The score on weight i is i+start.
            tests = gates.thresholds(gates.inputs)
            answer = gates.realize(d+1, lambda j: tests[j-start])
            assert answer == pack(vals)
            assert gates.records(rows) == [(i+start)//2 for i in range(n+1)]
            q = len(gates.transcript)
            assert q == d.bit_length()
            counts.append((d, q, gates.binary + q))
            # Constants are directly output wires, with no charged gate.
            constant = Gates(rows, n)
            assert (constant.one if start else 0) == pack([start]*(n+1))
            assert constant.binary == 0 and not constant.transcript
        if 2 <= n <= 9:
            print(f"n={n} (falls, NOTs, total gates) for starts 0, 1: {counts}")
    return len(lengths)


def control():
    # Same total output at n=3 and optimal q=1, distinct transcripts at 010.
    rows = range(8)
    first = Gates(rows, 3)
    x, y, z = first.inputs
    f = first.join(first.meet(x, first.inv(y)), z)
    second = Gates(rows, 3)
    g = second.join(second.meet(x, second.inv(second.meet(x, y))), z)
    assert f == g
    table = [f >> i & 1 for i in rows]
    assert [table[i] for i in (0, 1, 3, 7)] == [0, 1, 0, 1]
    assert decreases(table)[-1] == 1
    assert (first.records(rows)[2], second.records(rows)[2]) == (1, 0)
    assert len(first.transcript) == len(second.transcript) == 1
    # The bare ceiling log of a non-power residual need not suffice.
    # Even parity on 5 bits uses four slots. A preceding pair 1,0 costs one.
    even = tuple(int(x.bit_count() % 2 == 0) for x in range(32))
    assert decreases(even)[-1] == 3
    assert decreases(padded(even, (1, 0), (), True))[-1] == 4


if __name__ == "__main__":
    control()
    print("Adjacent lengths checked:", powers())
    cases = 0
    for m in range(4):
        for f in words(1 << m):
            for t in range(4):
                for a in range(t+1):
                    for bits in words(t):
                        for total in (False, True):
                            for spare in (0, 1):
                                verify_padding(m, f, bits[:a], bits[a:], total, spare)
                                cases += 1
    print("Full-cube padding checks:", cases)
