"""Compare one fixed circuit on simultaneous descriptions with mixed endpoints.

Stream bit planes through the same generator used for the small serialized
prints. No memory for the full list of gates is required on the larger mesh.
"""
from collections import Counter
from itertools import permutations
from math import factorial

from blocks import Trace, BlockGrid, bitonic, bits, tiles
from check_layout import row, value
from check_wider import word, decode
from layout import description
from mesh import mixed


class Signal:
    __slots__ = ("v", "d")

    def __init__(self, v, d):
        self.v, self.d = v, d


class Stream(BlockGrid):
    def __init__(self, m, columns):
        self.count = self.ports_used = 0
        self.uses = Counter()
        self.mask = (1 << len(columns)) - 1
        planes = [0, self.mask]
        planes.extend(int(''.join(col), 2) for col in zip(*reversed(columns)))
        self.raw = [Signal(v, 0) for v in planes]
        super().__init__(m)
        assert len(self.raw) == self.start
        assert all(self.uses[i] == 1 for i in range(self.start - self.n, self.start))

    def add(self, op, args):
        # No arity padding needed in these tests.
        assert 0 < len(args) <= self.start + self.count
        self.count += 1
        self.ports_used += len(args)
        v, d = (self.mask if op == "and" else 0), 0
        for a in args:
            if isinstance(a, int):
                if a >= self.start - self.n:
                    self.uses[a] += 1
                a = self.raw[a]
            d = max(d, a.d)
            if op == "and":
                v &= a.v
            elif op == "or":
                v |= a.v
            else:
                assert op == "not" and len(args) == 1
                v = self.mask ^ a.v
        return Signal(v, d + 1)

    def label(self, j):
        return sum(((a.v >> j) & 1) << k for k, a in enumerate(self.outputs))


def variant(pi, profile):
    # P forces each tail's first bank to alternate 0 and z.
    # S reads this bank in permutation order. The other pin always reads
    # the same location. Both pins genuinely affect the XOR truth table.
    p = len(pi)
    assert p >= 4 and p & (p-1) == 0
    core = mixed(*profile)
    zero = row((), lambda: 0)
    s = core[:3] + [zero]*(p-3) + [row((2,), lambda z: z)]*p
    s.extend(row((p+i, p+1), lambda x, y: x ^ y) for i in pi)
    back = core[3:] + [zero]*(p-3)
    back.extend(row((2,), lambda z: z) if i % 2 else zero for i in range(p))
    return s + back + [zero]*p


def truth(rows, m):
    s = [value(rows[:m], m, x) for x in range(1 << m)]
    p = [value(rows[m:], m, x) for x in range(1 << m)]
    assert s[0] and p[s[0]] == p[0] == 0
    links = [(i, x) for i, x in enumerate(s) if p[x] == i]
    assert len(links) == 2 and len({v for e in links for v in e}) == 4
    return {v: sign for a, b in links for v, sign in ((a, -1), (b, 1)) if v}


def simultaneous():
    p, m = 4, 12
    t = Trace(m)
    ell = 4*t.length + 1
    a, length = 24 << ell, 64 << ell
    columns, tests, physical = [], [], set()
    profiles = [(0, 0, 1), (1, 1, 0), (0, 1, 0), (1, 0, 1), (0, 0, 0), (1, 1, 1)]
    totals = Counter()
    first_flags = [f for layer in t.banks[0][2] for _, _, f in layer]
    for n, pi in enumerate(permutations(range(p))):
        rows = variant(pi, profiles[n % len(profiles)])
        data = description(m, 2, rows)
        params = ''.join(map(str, data))
        signs = truth(rows, m)
        assert sum(signs.values()) == 1
        totals[sum(v for i, v in signs.items() if i >> (m-1))] += 1

        def point(x, y):
            columns.append(format(x, f"0{ell+7}b")[::-1] +
                           format(y, f"0{ell+7}b")[::-1] + params)

        for endpoint, expected in signs.items():
            tape = t.fill(data, bits(endpoint, m)[::-1])
            assert tape[t.inc] - tape[t.out] == expected
            physical.add(word(tape[i] for i in first_flags))
            base = (word(tape[t.first:]) << (3*t.length + 1)) + 1
            # Incoming step has A empty. Outgoing step keeps A and grows B.
            # Thus a sink has a bottom entry and a source a right exit.
            x, y = a + 16*base, 1 + 16*base
            pts = [(7, 0), (8, 0), (7, 1)] if expected == 1 else [
                (16, 7), (16, 8), (15, 8)]
            least = min(x + i for i, _ in pts)
            assert decode(least, ell, m) == endpoint
            assert (least >= length//2) == bool(endpoint >> (m-1))
            tests.append((len(columns), expected))
            for i, j in pts:
                point(x+i, y+j)
        for x, y, label in ((a+7, 0, 1), (a+8, 0, 2), (length, 0, 2), (0, length, 0)):
            tests.append((len(columns), ("exterior", label)))
            point(x, y)
    assert len(physical) == factorial(p)
    grid = Stream(m, columns)
    assert grid.m == ell and max(s.d for s in grid.outputs) <= 64
    for j, check in tests:
        if isinstance(check, tuple):
            assert grid.label(j) == check[1]
        else:
            assert tiles.sign(*(grid.label(j + i) for i in range(3))) == check
    width = (grid.start + grid.count).bit_length()
    head = sum(2*(i+1).bit_length()-1 for i in (ell, 2, grid.n, grid.count, width))
    printed = head + grid.n + (2+width)*grid.count + width*(grid.ports_used+2)
    print("graphs", len(physical), "vertices", len(physical) << m, "right", dict(totals))
    print("grid points", len(columns), "gates", grid.count, "ports", grid.ports_used+2,
          "depth", max(o.d for o in grid.outputs), "bits", printed, "ell", ell)


def many():
    # The forward exchange word determines which first-pin query reached
    # each distinct address. Use one fixed schedule throughout.
    p, m, size = 8, 24, 32
    schedule = bitonic(2 * size)
    choices = set()
    for pi in permutations(range(p)):
        rows = variant(pi, (0, 0, 1))
        assert {r[0][1] for r in rows[2*p:m]} == {p+1}
        keys = [2*j for j in range(size)] + [2*r[0][0]+1 for r in rows[:m]]
        keys += [2*size-1] * (size-m)
        choices.add(decisions(schedule, keys))
    assert len(choices) == factorial(p)
    print("first bank distinct switch words", len(choices), "flags", sum(map(len, schedule)))


def decisions(schedule, keys):
    flags = 0
    for layer in schedule:
        for i, j in layer:
            swap = keys[j] < keys[i]
            flags = (flags << 1) | swap
            if swap:
                keys[i], keys[j] = keys[j], keys[i]
    assert keys == sorted(keys)
    return flags


if __name__ == "__main__":
    simultaneous()
    many()
