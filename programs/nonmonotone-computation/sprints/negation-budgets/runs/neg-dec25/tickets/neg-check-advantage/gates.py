"""Run gate constructions on packed truth tables. Each operation is charged."""
from itertools import product
from random import Random


class Gates:
    def __init__(self, n):
        self.one = (1 << (1 << n))-1
        self.x = []
        for i in range(n):
            # Bit j of this word gives the value on assignment j.
            width = 1 << i
            self.x.append((self.one // ((1 << width)+1)) << width)
        self.size = self.used = 0

    def inv(self, u):
        self.used += 1
        self.size += 1
        return u ^ self.one

    def meet(self, a, b):
        self.size += 1
        return a & b

    def join(self, a, b):
        self.size += 1
        return a | b

    def any(self, values):
        result = 0
        for v in values:
            result = self.join(result, v)
        return result

    def threshold(self, wires, j):
        if j <= 0:
            return self.one
        if j > len(wires):
            return 0
        tests = [self.one] + [0]*j
        for v in wires:
            for a in range(j, 0, -1):
                tests[a] = self.join(tests[a], self.meet(v, tests[a-1]))
        return tests[j]

    def unsigned(self, bits, j):
        # Little endian. Only positive operations on individual bits.
        if j <= 0:
            return self.one
        if j >= 1 << len(bits):
            return 0
        low = 1 << (len(bits)-1)
        if j <= low:
            return self.join(bits[-1], self.unsigned(bits[:-1], j))
        return self.meet(bits[-1], self.unsigned(bits[:-1], j-low))

    def folded(self, row):
        if not row:
            return []
        h = len(row)//2
        assert len(row) == 2*h+1
        lo, hi = row[:h], row[h+1:]
        z = self.inv(row[h])
        sub = self.folded([self.join(self.meet(x, z), y) for x, y in zip(lo, hi)])
        return [self.meet(z, v) for v in sub] + [z] + [self.join(z, v) for v in sub]

    def invert(self, items):
        # Pad with zeros to the next *strictly* larger power of two.
        p = len(items).bit_length()
        n = 1 << p
        row = items + [0]*(n-len(items))
        steps = []

        def merge(i, length, up):
            if length == 1:
                return
            h = length//2
            for j in range(i, i+h):
                a, b = row[j], row[j+h]
                steps.append((a, b, j, j+h))
                lo, hi = self.meet(a, b), self.join(a, b)
                row[j], row[j+h] = (lo, hi) if up else (hi, lo)
            merge(i, h, up)
            merge(i+h, h, up)

        def sort(i, length, up):
            if length == 1:
                return
            h = length//2
            sort(i, h, True)
            sort(i+h, h, False)
            merge(i, length, up)

        sort(0, n, False)
        assert row[-1] == 0 and len(steps) == n*p*(p+1)//4
        assert all(a & b == b for a, b in zip(row, row[1:]))
        rev = self.folded(row[:-1]) + [self.one]
        for a, b, j, k in reversed(steps):
            # Re-identify the two complement wires without using a NOT.
            small = self.meet(rev[j], rev[k])
            large = self.join(rev[j], rev[k])
            rev[j] = self.join(small, self.meet(b, large))
            rev[k] = self.join(small, self.meet(a, large))
        assert rev == [self.one ^ v for v in items + [0]*(n-len(items))]
        return rev[:len(items)]


def test_tape():
    # Arbitrary NOT dependencies, repeated queries, even non-increasing outputs.
    rng = Random(219)
    tested = words = largest = 0
    for n, d, run in product(range(1, 5), range(6), range(15)):
        B = 1 << d
        net = Gates(n+d+2)
        coins, inputs = net.x[:d+2], net.x[d+2:]
        programs = []
        for level in range(d+1):
            m = n+2+level
            rules = [(bool(rng.randrange(2)), rng.randrange(m+i), rng.randrange(m+i))
                     for i in range(5)]
            j = (m-1 if run == 0 else 0 if run == 1 else
                 n if run == 2 else n+1 if run == 3 else m+4)
            programs.append((rules, j))

        def gate(history):
            vals = inputs + [0, net.one] + list(history)
            rules, j = programs[len(history)]
            for u, a, b in rules:
                vals.append((net.join if u else net.meet)(vals[a], vals[b]))
            return vals[j]

        # True transcript. Complements here are only for the reference answer.
        hist = []
        for _ in range(d):
            hist.append(net.one ^ gate(hist))
        answer = gate(hist)
        net.size = 0

        def cut(j, path=()):
            if len(path) > d:
                return net.one if j == 0 else 0
            half = 1 << (d-len(path))
            u = gate(path)
            if j <= half:
                return net.join(u, cut(j, path+(net.one,)))
            return net.meet(u, cut(j-half, path+(0,)))

        def reach(bound, plus):
            return net.any(net.meet(cut(i), net.unsigned(coins, bound-2*((i+plus)//2)))
                           for i in range(2*B))

        result = net.join(net.inv(reach(2*B-1, 0)), reach(4*B, 1))
        assert net.used == 1
        largest = max(largest, net.size)
        mask = (1 << (4*B))-1
        for x in range(1 << n):
            offset = x*4*B
            assert ((result ^ answer) >> offset & mask).bit_count() == 2*B-1
            words += 4*B
        tested += 1
    print("tape circuits, coin and data assignments, largest gate count", tested, words, largest)


def test_grid():
    tested = boundary = last = 0
    for p in range(1, 5):
        B = 1 << p
        for T in range(1, 6):
            m = B*T
            h = m//2
            net = Gates((2*m).bit_length() + m.bit_length())
            low = net.x[:m.bit_length()]
            high = net.x[m.bit_length():]
            comp = net.folded([net.unsigned(low, j*T) for j in range(1, B)])
            result = net.any(net.meet(net.unsigned(high, h+(j+1)*T), mask)
                             for j, mask in enumerate(comp+[net.one]))
            assert net.used == p
            for q, v in product(range(m+1), repeat=2):
                address = (v+q) << len(low) | q
                value = result >> address & 1
                if v >= h+T or v < h:
                    assert value == (v >= h+T)
                    tested += 1
                    boundary += (v == h+T)
                    last += q == m
    print("grid decisions, exact positive margin, final endpoint", tested, boundary, last)


def test_inverter():
    checked = 0
    for d in range(16):
        net = Gates(d)
        net.invert(net.x)
        assert net.used == d.bit_length()
        checked += 1 << d
    print("joint inverter assignments", checked)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    test_tape()
    test_grid()
    test_inverter()
