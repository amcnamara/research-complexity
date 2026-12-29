"""Prefix rules with different checkpoint times for each record digit.

Finite comparison schedules below are test inputs. The asymptotic result
uses the same interface with a uniform logarithmic-depth network.
"""
from itertools import product, zip_longest
from pathlib import Path
import sys

siblings = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(siblings / "bit-log-address"))
from blocks import (BlockGrid, Layout, Tape, bitonic, bits, conditional, edge_flag,
                    moves, table_bit, tiles)


def odd_even(n):
    """Batcher odd-even merges on disjoint layers, for powers of two."""
    assert n >= 2 and (n & (n-1)) == 0

    def together(a, b):
        return [x+y for x, y in zip_longest(a, b, fillvalue=[])]

    def merge(wires):
        if len(wires) == 2:
            return [[tuple(wires)]]
        sub = together(merge(wires[::2]), merge(wires[1::2]))
        return sub + [list(zip(wires[1:-1:2], wires[2::2]))]

    def sort(wires):
        h = len(wires)//2
        if not h:
            return []
        return together(sort(wires[:h]), sort(wires[h:])) + merge(wires)

    return sort(list(range(n)))


def digit(paths, g, tape):
    return g.any(*(g.all(tape[wire], *(
        tape[f] if cross else g.neg(tape[f]) for f, cross in guards))
        for wire, guards in paths))


def keys(left, right, g, tape):
    return [[digit(paths, g, tape) for paths in side] for side in (left, right)]


def decision(left, right, g, tape):
    x, y = keys(left, right, g, tape)
    return Layout.lt(g, y, x)


def extend(paths, flag, turn):
    return [(pin, guards + ((flag, turn),)) for pin, guards in paths]


def lookup(t, table, names, layers, period):
    size = len(table)
    w = (size - 1).bit_length()
    width = w + 2
    count = len(names)
    assert size == 1 << w and count <= size and layers
    assert all(len(z) == w for z in names)
    queries = names + [bits(size-1, w)] * (size - count)
    records = [[0] + bits(i, w) + [data] for i, data in enumerate(table)]
    records += [[1] + z + [0] for z in queries]
    # paths[i][j] represents a bit in position i, digit j. There is
    # deliberately no common previous record for all the digits.
    paths = [[[(v, ())] for v in rec] for rec in records]
    start = t.first + t.length
    switches, cuts = [], []
    for step, layer in enumerate(layers, 1):
        used, choices = set(), []
        for lo, hi in layer:
            assert lo != hi and lo not in used and hi not in used
            assert 0 <= lo < 2*size and 0 <= hi < 2*size
            used.update((lo, hi))
            x, y = paths[lo], paths[hi]
            f = t.put(decision, x[:-1], y[:-1])
            choices.append((lo, hi, f))
            paths[lo] = [extend(a, f, False) + extend(b, f, True) for a, b in zip(x, y)]
            paths[hi] = [extend(b, f, False) + extend(a, f, True) for a, b in zip(x, y)]
        switches.append(choices)
        if step == len(layers):
            save = [0, width-1]
        elif period is None:
            save = []  # uncut path experiment only
        else:
            assert period >= 3
            save = list(range(step % period, width, period))
        fields = {}
        for j in save:
            fields[j] = [t.put(digit, record[j]) for record in paths]
            for record, pin in zip(paths, fields[j]):
                record[j] = [(pin, ())]
        assert len(fields) < width
        cuts.append(fields)
    end = t.first + t.length
    scan, last = [], 0
    for tag, payload in zip(cuts[-1][0], cuts[-1][width-1]):
        last = t.put(conditional, tag, last, payload)
        scan.append(last)
    replies = scan.copy()
    for choices in reversed(switches):
        for lo, hi, f in choices:
            x, y = replies[lo], replies[hi]
            replies[lo] = t.put(conditional, f, y, x)
            replies[hi] = t.put(conditional, f, x, y)
    t.banks.append((start, end, switches, cuts, scan, replies))
    return replies[size:size+count]


def bank(size, schedule=bitonic, period=3):
    w = (size - 1).bit_length()
    t = Tape(size, w*size)
    t.period = period
    names = [list(range(2+i*w, 2+(i+1)*w)) for i in range(size)]
    t.answers = lookup(t, list(range(t.first, t.first + size)), names,
                       schedule(2*size), period)
    return t


# The following eight-bank tape and tile interface are adapted from
# ../bit-log-address/blocks.py, calling the staggered lookup above.
class Trace(Tape):
    def __init__(self, m, schedule=bitonic, block=None):
        w = max(1, (m - 1).bit_length())
        super().__init__(m, 2 * m * (2 * w + 4))
        size = 1 << w
        layers = schedule(2 * size)
        self.block = max(3, w.bit_length() - 1) if block is None else block
        x = list(range(self.first, self.first + m))

        def evaluate(z, back):
            rows = [2 + (2 * w + 4) * (i + m * back) for i in range(m)]
            reads = []
            for j in range(2):
                names = [list(range(k + j * w, k + (j + 1) * w)) for k in rows]
                reads.append(lookup(self, z + [0] * (size - m), names, layers, self.block))
            return [self.put(table_bit, k + 2 * w, a, b) for k, a, b in zip(rows, *reads)]

        self.s, self.p = evaluate(x, False), evaluate(x, True)
        self.out = self.put(edge_flag, evaluate(self.s, True), self.s, x)
        self.inc = self.put(edge_flag, evaluate(self.p, False), self.p, x)
        assert len(self.banks) == 8


class Grid(BlockGrid):
    def __init__(self, original, schedule=bitonic, block=None):
        self.trace = h = Trace(original, schedule, block)
        self.m = m = 4*h.length+1
        self.q, self.local, self.n = m+7, 2, h.n
        self.start = 2+2*self.q+self.n
        self.gates, self.negations = [], {}
        x = list(range(2, 2+self.q))
        y = list(range(2+self.q, 2+2*self.q))
        data = [self.neg(self.neg(k)) for k in range(self.start-self.n, self.start)]
        a = 24 << m
        u, v = self.subtract(x, a), self.subtract(y, 1)
        inside = self.neg(self.any(*(u[m+4:]+v[m+4:])))
        base = self.match(y, 0)
        right = self.lt(bits(a+7, self.q), x)
        i, j = u[4:4+m], v[4:4+m]
        (row, successor), _ = moves(self, h, j[::-1], data)
        _, (col, predecessor) = moves(self, h, i[::-1], data)
        d, e = successor[::-1], predecessor[::-1]
        ij, ji = self.lt(i, j), self.lt(j, i)
        id_, di = self.lt(i, d), self.lt(d, i)
        je, ej = self.lt(j, e), self.lt(e, j)
        source = self.match(i+j, 0)
        n, a3 = self.neg, self.all
        self.ports = [
            (self.any(source, a3(col, ej, n(ij))), a3(col, ij, n(ej))),
            (a3(row, n(id_), ij), a3(row, n(ij), id_)),
            (a3(col, n(ji), je), a3(col, n(je), ji)),
            (a3(row, ji, n(di)), a3(row, di, n(ji))),
        ]
        offset = {(b, c): self.match(u[:4]+v[:4], b+16*c)
                  for b, c in product(range(16), repeat=2)}
        by_label = {1: [], 2: []}
        for word in product((-1, 0, 1), repeat=4):
            if sum(word) and sum(map(abs, word)) != 1:
                continue
            present = self.all(*(bit if w == s else n(bit)
                                 for w, side in zip(word, self.ports)
                                 for s, bit in zip((1, -1), side)))
            tile = tiles.tile(word)
            for label in by_label:
                where = self.any(*(flag for pt, flag in offset.items() if tile[pt] == label))
                by_label[label].append(self.all(present, where))
        self.outputs = [self.any(self.all(base, b), self.all(inside, self.any(*by_label[k])))
                        for k, b in [(1, n(right)), (2, right)]]
