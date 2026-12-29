"""Fixed two-output circuit for synthetic checks of the signed grid labelling."""
from collections import Counter
from functools import reduce
from itertools import product
from operator import and_, or_
from pathlib import Path
import importlib.util

# The tile table is independent of the endpoint description and of m.
parent = Path(__file__).resolve().parent.parent / "bit-simplex" / "tiles.py"
spec = importlib.util.spec_from_file_location("signed_tiles", parent)
tiles = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tiles)


def bits(k, width):
    return [(k >> i) & 1 for i in range(width)]


def description(m, local, rows):
    """Rows in S,P order, each with a coordinate tuple and low-index-first table."""
    h = max(1, (m-1).bit_length())
    assert len(rows) == 2*m
    data = []
    for names, table in rows:
        assert len(names) == local and len(table) == 1 << local
        assert all(0 <= j < m for j in names)
        data.extend(b for j in names for b in bits(j, h))
        data.extend(table)
    return data


class Layout:
    # IDs 0,1 for constants, then x,y (least significant first), parameter
    # slots in printed order, and logic gates in topological order.
    def __init__(self, m, local, direct=None):
        self.m, self.local = m, local
        self.q = m+7
        h = max(1, (m-1).bit_length())
        self.n = 2*m*(local*h + (1 << local)) if direct is None else 0
        self.start = 2 + 2*self.q + self.n
        self.gates = []
        self.negations = {}
        x = list(range(2, 2+self.q))
        y = list(range(2+self.q, 2+2*self.q))
        M = 1 << m
        a = 24*M
        u, v = self.subtract(x, a), self.subtract(y, 1)
        interior = self.neg(self.any(*(u[m+4:] + v[m+4:])))
        base = self.match(y, 0)
        right_base = self.lt(bits(a+7, self.q), x)

        # Each literal slot has exactly one outgoing wire, also for name bits.
        raw = list(range(2 + 2*self.q, self.start))
        live = iter([self.neg(self.neg(k)) for k in raw])
        records = []
        for t in range(2*m):
            if direct is None:
                slots = [self.decode([next(live) for _ in range(h)])
                         for _ in range(local)]
                table = [next(live) for _ in range(1 << local)]
                records.append((slots, table))
            else:
                records.append(direct[t])
        assert next(live, None) is None

        def evaluate(rows, arg):
            # Vertex coordinate zero is the MSB. Tables index the first
            # named bit as the least significant digit of their row number.
            z = arg[::-1]
            out = []
            for slots, table in rows:
                inputs = ([self.select(slot, z) for slot in slots] if direct is None
                          else [z[j] for j in slots])
                terms = (self.all(b, *self.literals(inputs, k))
                         for k, b in enumerate(table))
                out.append(self.any(*terms))
            return out[::-1]

        i, j = u[4:4+m], v[4:4+m]
        s, p = records[:m], records[m:]
        d, e = evaluate(s, j), evaluate(p, i)
        row = self.eq(evaluate(p, d), j)
        col = self.eq(evaluate(s, e), i)
        ij, ji = self.lt(i, j), self.lt(j, i)
        id_, di = self.lt(i, d), self.lt(d, i)
        je, ej = self.lt(j, e), self.lt(e, j)
        source = self.match(i+j, 0)
        n, a3 = self.neg, self.all
        # (entry,exit) on bottom, right, top and left. A strict inequality
        # handles a cut just below zero without unsigned wrap.
        self.ports = [
            (self.any(source, a3(col, ej, n(ij))), a3(col, ij, n(ej))),
            (a3(row, n(id_), ij), a3(row, n(ij), id_)),
            (a3(col, n(ji), je), a3(col, n(je), ji)),
            (a3(row, ji, n(di)), a3(row, di, n(ji))),
        ]
        offset = {(b, c): self.match(u[:4]+v[:4], b+16*c)
                  for b, c in product(range(16), repeat=2)}
        word_bits = [b for side in self.ports for b in side]
        by_label = {1: [], 2: []}
        for word in product((-1, 0, 1), repeat=4):
            if sum(word) and sum(map(abs, word)) != 1:
                continue
            code = sum(((w == 1) + 2*(w == -1)) << (2*k) for k, w in enumerate(word))
            present = self.match(word_bits, code)
            tile = tiles.tile(word)
            for label in by_label:
                where = self.any(*(g for pt, g in offset.items() if tile[pt] == label))
                by_label[label].append(self.all(present, where))
        self.outputs = [self.any(self.all(base, bit),
                                 self.all(interior, self.any(*by_label[label])))
                        for label, bit in [(1, n(right_base)), (2, right_base)]]

    def add(self, op, args):
        self.gates.append((op, tuple(args)))
        return self.start + len(self.gates) - 1

    def all(self, *args):
        return self.add("and", args) if args else 1

    def any(self, *args):
        return self.add("or", args) if args else 0

    def neg(self, a):
        if a not in self.negations:
            self.negations[a] = self.add("not", [a])
        return self.negations[a]

    def literals(self, vec, target):
        return [w if b else self.neg(w) for w, b in zip(vec, bits(target, len(vec)))]

    def match(self, vec, target):
        return self.all(*self.literals(vec, target))

    def same(self, u, v):
        return self.any(self.all(u, v), self.all(self.neg(u), self.neg(v)))

    def eq(self, x, y):
        return self.all(*(self.same(a, b) for a, b in zip(x, y)))

    def lt(self, x, y):
        same = [self.same(a, b) for a, b in zip(x, y)]
        return self.any(*(self.all(self.neg(a), b, *same[k+1:])
                          for k, (a, b) in enumerate(zip(x, y))))

    def subtract(self, x, c):
        # Borrow into bit k is [low k bits of x < low k bits of c].
        digits = bits(c, len(x))
        assert sum(digits) <= 2
        equal = self.literals(x, c)
        answer = []
        for k, d in enumerate(digits):
            borrow = self.any(*(self.all(self.neg(x[l]), *equal[l+1:k])
                                for l in range(k) if digits[l]))
            same = self.same(x[k], borrow)
            answer.append(same if d else self.neg(same))
        return answer

    def decode(self, name):
        t = len(name) // 2
        return tuple([self.match(part, j) for j in range(1 << len(part))]
                     for part in (name[:t], name[t:]))

    def select(self, slot, z):
        lo, hi = slot
        return self.any(*(self.all(lo[k % len(lo)], hi[k // len(lo)], b)
                          for k, b in enumerate(z)))

    def costs(self):
        # Gate depth counts every NOT. Fan-out counts input ports with multiplicity.
        deps = Counter(self.outputs)
        depths = [(-1000, -1000)]*2 + [(0, -1000)]*(2*self.q) + [(-1000, 0)]*self.n
        for op, src in self.gates:
            assert src and max(src) < len(depths)
            assert op != "not" or len(src) == 1
            depths.append(tuple(1+max(depths[g][i] for g in src) for i in (0, 1)))
            deps.update(src)
        coord, data = [max(depths[g][i] for g in self.outputs) for i in (0, 1)]
        assert all(deps[g] == 1 for g in range(2+2*self.q, self.start))
        pins = sum(len(s) for _, s in self.gates)
        nodes = len(depths)
        # Header of 5 self-delimiting positive integers (gamma on t+1).
        # Two explicit output IDs, then one data bit per parameter and
        # one record (2-bit op, arity, explicit source IDs) per logic gate.
        width = nodes.bit_length()
        header = sum(2*(v+1).bit_length()-1 for v in
                     (self.m, self.local, self.n, len(self.gates), width))
        size = header + self.n + 2*width + (2+width)*len(self.gates) + width*pins
        assert max(coord, data) <= 32
        return dict(gates=len(self.gates), wires=pins, bits=size,
                    coord=coord, data=max(0, data), fanout=max(deps.values()))

    def batch(self, xys, data):
        """Integer bit planes: one prescribed test point per bit, no traversal."""
        assert len(data) == self.n
        mask = (1 << len(xys)) - 1
        def plane(axis, k):
            packed = bytearray((len(xys)+7)//8)
            for t, pt in enumerate(xys):
                packed[t//8] |= ((pt[axis] >> k) & 1) << (t % 8)
            return int.from_bytes(packed, "little")

        words = [0, mask] + [plane(a, k) for a in (0, 1) for k in range(self.q)]
        words.extend(mask if b else 0 for b in data)
        for op, src in self.gates:
            if op == "not":
                w = words[src[0]] ^ mask
            else:
                w = reduce(and_ if op == "and" else or_, map(words.__getitem__, src))
            words.append(w)
        def unpack(g):
            return words[g].to_bytes((len(xys)+7)//8, "little")

        lo, hi = map(unpack, self.outputs)
        return [((lo[t//8] >> (t % 8)) & 1) + 2*((hi[t//8] >> (t % 8)) & 1)
                for t in range(len(xys))]
