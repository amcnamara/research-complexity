"""Checks of the field projections, transported transcript sizes and ordered circuits."""
from itertools import combinations, permutations
from collections import Counter
from check_exchange import pointers


def greedy(k):
    # Used here only to check the first admissible matrix, without a 2^k graph.
    span = [0]
    rows = []
    for _ in range(k//4):
        v = next(x for x in range(1 << k)
                 if all((x ^ y).bit_count() >= k//16 for y in span))
        rows.append(v)
        span += [v ^ y for y in span]
    assert len(set(span)) == 1 << (k//4)
    assert min(v.bit_count() for v in span[1:]) >= k//16
    print(f"k={k} dimension={len(rows)} span={len(span)}")


def transport():
    # Eight-bit addresses. Two output bits. Each light read takes at most one bit.
    words = [[x for x in range(256) if
              (((x & 15).bit_count() & 1) + 2*((x >> 4).bit_count() & 1)) == v]
             for v in range(4)]
    for size in range(4):
        for pins in combinations(range(8), size):
            mask = sum(1 << i for i in pins)
            lists = [Counter(x & mask for x in bank) for bank in words]
            assert all(hist == lists[0] for hist in lists)
            assert set(lists[0].values()) == {64 >> size}

    def cylinders(value, side):
        # First the unchanged part of the input selects the observation.
        # The two sides use complementary outcomes of that one light read.
        records = {}
        for common in range(16):
            pin = (3*common + 5) % 8
            for x in words[value]:
                if ((x >> pin) & 1) == side:
                    records.setdefault((common, pin, side), set()).add((common, x))
        return records

    for v in range(4):
        for w in range(4):
            before = cylinders(v, 0)
            after = cylinders(w, 0)
            assert {t: len(c) for t, c in before.items()} == {t: len(c) for t, c in after.items()}
            right = cylinders(w, 1)
            both = list(after.values()) + list(right.values())
            assert len(set().union(*both)) == sum(map(len, both)) == 16*64

    # Uniform one-bit marginals alone do not preserve disjointness.
    # In the even fibre x0=0 and x1=1 are disjoint. In the odd fibre they clash.
    for fibre, overlap in [([0, 3], set()), ([1, 2], {2})]:
        a = {x for x in fibre if not x & 1}
        b = {x for x in fibre if x & 2}
        assert len(a) == len(b) == 1 and a & b == overlap
    print("Fibre projections, adaptive cylinders and one-bit overlap control passed")


class Circuit:
    """A joint ordered array, bit j of a wire is its value at old vertex j."""
    def __init__(self, k):
        self.k = k
        self.l = 1 << k
        self.mask = (1 << self.l)-1
        self.gates = []
        self.values = [sum(((j >> i) & 1) << j for j in range(self.l))
                       for i in reversed(range(k))]
        self.variable = {}

    def gate(self, a, b, t):
        x, y = self.values[a], self.values[b]
        if t == 8:
            out = x & y
        elif t == 14:
            out = x | y
        elif t == 12:
            out = x
        elif t == 3:
            out = x ^ self.mask
        else:
            assert t == 0
            out = 0
        self.gates.append((a, b, t))
        self.values.append(out)
        return len(self.values) - 1

    def pad(self, target):
        assert len(self.values) <= target
        while len(self.values) < target:
            self.gate(0, 0, 0)

    def equalities(self, pins):
        tests = []
        for p in pins:
            pair = [self.gate(p, p, 3), p]
            if tests:
                tests = [self.gate(x, y, 8) for x in tests for y in pair]
            else:
                tests = pair
        return tests

    def encode_index(self, hits):
        if len(hits) == 1:
            return hits[0], []
        mid = len(hits)//2
        a, left = self.encode_index(hits[:mid])
        b, right = self.encode_index(hits[mid:])
        return self.gate(a, b, 14), [b] + [self.gate(x, y, 14)
                                          for x, y in zip(left, right, strict=True)]

    def pair(self, rows, salt):
        # Toy k=4 uses four fields, each one bit, represented by a parity class.
        assert self.k == 4
        eq = self.equalities(range(self.k))
        neq = [self.gate(v, v, 3) for v in eq]
        bases = []
        for c in range(4):
            temp = self.equalities([c])
            self.pad((len(self.values)+self.l-1)//self.l * self.l)
            bases.append(len(self.values))
            for j in range(self.l):
                self.gate(temp[j.bit_count() % 2], 0, 12)

        outputs = []
        for direction in range(2):
            hit = []
            for j in range(self.l):
                v = rows[j][1-direction]
                w = neq[j]
                for c in range(4):
                    field = v >> (3-c) & 1
                    a = (7*j + 3*c + 5*direction + salt) % self.l
                    a ^= (a.bit_count() & 1) ^ field
                    tap = self.gate(bases[c] + a, 0, 12)
                    self.variable[tap] = (direction, j, c, a)
                    w = self.gate(w, tap, 8)
                hit.append(w)
            present, bits = self.encode_index(hit)
            missing = self.gate(present, present, 3)
            outputs.extend(self.gate(b, self.gate(missing, x, 8), 14)
                           for x, b in enumerate(bits))
        target = 1 << (len(self.values) + len(outputs) - 1).bit_length()
        self.pad(target-len(outputs))
        for o in outputs:
            self.gate(o, 0, 12)
        assert len(self.values) == target
        skeleton = []
        for i, (a, b, t) in enumerate(self.gates, self.k):
            assert max(a, b) < i
            if i in self.variable:
                _, _, c, addr = self.variable[i]
                assert a & (self.l-1) == addr and a - addr == bases[c]
                a -= addr
            skeleton.append((a, b, t))
        assert len(self.variable) == 8*self.l
        for j, pair in enumerate(rows):
            for d, expected in enumerate(pair):
                val = sum(((self.values[target-8+4*d+b] >> j) & 1) << (3-b)
                          for b in range(4))
                assert val == expected
        return skeleton


def graphs():
    # Active red 8..11, spare red 12..15, blue spares 1..7.
    for image in permutations((0, 8, 9, 10, 11)):
        if image[0] == 0:
            continue
        f = dict(zip((0, 8, 9, 10, 11), image))
        t = image.index(0)+7
        assert f[t] == 0
        edges = [(a, b) for a, b in f.items() if b]
        yield pointers(16, edges)
        yield pointers(16, edges + [(12, 13)])
        yield pointers(16, edges + [(t, 1), (2, 3)])
        for r in range(8, 12):
            if f[r] not in (0, t, r):
                yield pointers(16, [edge for edge in edges if edge[0] != r])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    greedy(32)
    transport()
    fixed = None
    number = 0
    for table in graphs():
        for salt in (0, 3):
            circuit = Circuit(4)
            layout = circuit.pair(table, salt)
            if fixed is None:
                fixed = layout
            assert fixed == layout
            number += 1
    print(f"Ordered arrays={number} wires={len(fixed)+4} varying names={len(circuit.variable)}")
