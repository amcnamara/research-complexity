"""Check all graph endpoints on small repeated-read instances and sample their faces."""
from array import array
from collections import Counter
from itertools import product

from stagger import Grid, Trace, bitonic, odd_even, bits, tiles
from check_layout import row, value, explicit
from check_print import template, verify
from check_wider import word, patches, decode
from layout import description
from mesh import check_moves
from mixed import Stream, Signal


class Tagged(Signal):
    __slots__ = ("index",)


class Counted(Stream, Grid):
    """Run the actual print generator on packed cases and count all uses.

    Stream ordinarily calls BlockGrid. Grid intervenes in the method order
    to install the staggered schedule. Every signal has a numeric wire ID.
    """
    def __init__(self, m, columns, schedule):
        self.schedule = schedule
        self.edges = array('I')
        self.count = self.ports_used = 0
        self.uses = Counter()
        self.mask = (1 << len(columns)) - 1
        planes = [0, self.mask]
        planes.extend(int(''.join(col), 2) for col in zip(*reversed(columns)))
        self.raw = [Signal(v, 0) for v in planes]
        self.edges.extend([0]*len(self.raw))
        Grid.__init__(self, m, schedule)
        assert self.start == len(self.raw)
        assert len(self.edges) == self.start + self.count
        assert all(self.edges[j] == 1 for j in range(self.start-self.n, self.start))
        for out in self.outputs:
            self.edges[out.index] += 1
        assert sum(self.edges) == self.ports_used + 2

    def add(self, op, args):
        for pin in args:
            self.edges[pin if isinstance(pin, int) else pin.index] += 1
        signal = Stream.add(self, op, args)
        tagged = Tagged(signal.v, signal.d)
        tagged.index = len(self.edges)
        self.edges.append(0)
        return tagged

    def measures(self):
        width = len(self.edges).bit_length()
        head = sum(2*(i+1).bit_length()-1 for i in (self.m, 2, self.n, self.count, width))
        length = head + self.n + (2+width)*self.count + width*(self.ports_used+2)
        return dict(ell=self.m, tape=self.trace.length, depth=max(out.d for out in self.outputs),
                    gates=self.count, ports=self.ports_used+2, fanout=max(self.edges), bits=length)


def instance(names, top, bottom):
    p = len(names)
    m = 3*p
    assert p >= 2
    zero, one = row((), lambda: 0), row((), lambda: 1)
    cp = lambda i: row((i,), lambda x: x)

    def shade(v):
        if v in (0, 1):
            return (zero, one)[v]
        return cp(p+int(v))

    s, back = [zero]*m, [zero]*m
    s[0], back[0] = shade(top), shade(bottom)
    s[1] = one
    for i, j in enumerate(names):
        s[p+i] = back[p+i] = cp(p+i)
        s[2*p+i] = cp(p+j)
    return s + back


def relation(rows, names):
    p = len(names)
    m = 3*p
    s = [value(rows[:m], m, x) for x in range(1 << m)]
    back = [value(rows[m:], m, x) for x in range(1 << m)]
    assert s[0] and back[s[0]] == back[0] == 0
    edges = [(i, v) for i, v in enumerate(s) if back[v] == i]
    assert len(edges) == 1 << p
    assert len({v for e in edges for v in e}) == 2*(1 << p)
    heads = {}
    for tail, head in edges:
        a, b = bits(tail, m)[::-1], bits(head, m)[::-1]
        assert a[1] == 0 and b[1] == 1
        assert all(v == 0 for v in a[2*p:])
        assert a[p:2*p] == b[p:2*p]
        x = a[p:2*p]
        assert b[2*p:] == [x[j] for j in names]
        heads[word(x)] = head
    assert len(heads) == 1 << p
    return {v: sign for a, b in edges for v, sign in ((a, -1), (b, 1)) if v}, heads


def all_names():
    p, total, heads = 4, 0, 0
    for names in product(range(p), repeat=p):
        rows = instance(names, 0, 0)
        ends, index = relation(rows, names)
        assert all(v < 1 << (3*p-1) for v in ends)
        assert sum(ends.values()) == 1
        total += 1
        heads += len(index)
    print("graphs", total, "vertices", total << (3*p), "heads", heads)


def small(schedule):
    grid = Grid(2, schedule)
    costs = grid.costs()
    header, body = template(grid)
    assert len(header)+grid.n+len(body) == costs['bits']
    states = points = 0
    for edges in ([(0, 1), (2, 3)], [(0, 3), (1, 2), (2, 1)], [(0, 1), (1, 2)]):
        rows = explicit(2, edges)
        data = description(2, 2, rows)
        verify(grid, data, header + ''.join(map(str, data)) + body)
        count, base, signs = check_moves(grid.trace, rows, data)
        states += count
        points += patches(grid, data, base, signs)
    print("serialized", schedule.__name__, grid.trace.length, states, points, costs)


def endpoint_planes(schedule):
    m = 12
    t = Trace(m, schedule)
    ell = 4*t.length + 1
    a, length = 24 << ell, 64 << ell
    columns, tests, totals = [], [], []
    # Strings denote indices of the table bits copied to the colour.
    for names, top, bottom in (
        ([0, 2, 0, 2], 0, 0),
        ([2, 0, 0, 2], 1, 0),
        ([3, 1, 1, 3], "0", "1"),
        ([0, 0, 0, 0], 0, "0"),
    ):
        rows = instance(names, top, bottom)
        data = description(m, 2, rows)
        params = ''.join(map(str, data))
        ends, heads = relation(rows, names)
        totals.append(sum(s for v, s in ends.items() if v >> (m-1)))
        assert sum(ends.values()) == 1

        def point(x, y):
            columns.append(format(x, f"0{ell+7}b")[::-1] +
                           format(y, f"0{ell+7}b")[::-1] + params)

        for v, sign in ends.items():
            tape = t.fill(data, bits(v, m)[::-1])
            assert tape[t.inc]-tape[t.out] == sign
            base = (word(tape[t.first:]) << (3*t.length+1)) + 1
            x, y = a+16*base, 1+16*base
            offsets = [(7, 0), (8, 0), (7, 1)] if sign == 1 else [
                (16, 7), (16, 8), (15, 8)]
            least = min(x+i for i, _ in offsets)
            assert decode(least, ell, m) == v
            assert (least >= length//2) == bool(v >> (m-1))
            tests.append((len(columns), sign))
            for i, j in offsets:
                point(x+i, y+j)
        for x, y, label in ((a+7, 0, 1), (a+8, 0, 2), (length, 0, 2),
                            (0, length, 0), (length//2, length//2, 0)):
            tests.append((len(columns), ("outside", label)))
            point(x, y)
    assert totals == [0, 16, 0, -8]
    grid = Counted(m, columns, schedule)
    assert grid.m == ell and max(out.d for out in grid.outputs) <= 64
    for j, expected in tests:
        if isinstance(expected, tuple):
            assert grid.label(j) == expected[1]
        else:
            assert tiles.sign(*(grid.label(j+r) for r in range(3))) == expected
    print("streamed", schedule.__name__, len(columns), totals, grid.measures())


if __name__ == "__main__":
    all_names()
    for route in (bitonic, odd_even):
        small(route)
        endpoint_planes(route)
