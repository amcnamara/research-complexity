"""Compile the parity construction to an acyclic list of binary gates.

Address positions run from most to least significant. Wire 2*t is x[t],
2*t+1 is i[t], and 2*n+j is table cell j. Only the gate number is live.
"""
from collections import Counter
from itertools import product
from math import ceil


def widths(n, b):
    assert 1 <= b <= n
    return [min(b, n-t) for t in range(0, n, b)]


def inventory(n, b):
    h = 1 << n
    count = 2 + 3*h
    m = n
    for d in widths(n, b):
        t, r = m-d, 1 << d
        count += (1 << (n-m)) * (6*(r-1) + 2*t + 2*((1 << m)-(1 << t)))
        m = t
    assert m == 0 and count <= (2*ceil(n/b)+11)*h-4
    return count


class Program:
    def __init__(self, n, b):
        self.n, self.h, self.b = n, 1 << n, b
        self.gates = [0, 1]
        self.probe = None
        self.end = []
        for out in (0, 1):
            suffix = [out] * (self.h+1)
            for j in reversed(range(self.h)):
                suffix[j] = self.skip(2*n+j, suffix[j+1])
            self.end.append(suffix)
        self.root = self.block(0, 0)
        assert len(self.gates) == inventory(n, b)

    def ask(self, wire, lo, hi):
        assert 0 <= min(lo, hi) and max(lo, hi) < len(self.gates)
        assert 0 <= wire < 2*self.n+self.h
        self.gates.append((wire, lo, hi))
        return len(self.gates)-1

    def skip(self, wire, after):
        return self.ask(wire, after, after)

    def block(self, a, start):
        n = self.n
        if a == n:
            return self.ask(2*n+start, self.end[0][start+1], self.end[1][start+1])
        d = min(self.b, n-a)
        width, r = 1 << (n-a-d), 1 << d
        children = [self.block(a+d, start+j*width) for j in range(r)]

        def tree(stage, exits, depth=0, word=0, parity=0):
            if depth == d:
                return exits[word]
            # In recovery also query the other wire, ignoring its value.
            wire = 2*(a+depth) + (parity ^ (stage == "decode"))
            edges = []
            for bit in (0, 1):
                child = tree(stage, exits, depth+1, 2*word+bit, parity ^ bit)
                edges.append(self.skip(wire ^ 1, child) if stage == "recover" else child)
            return self.ask(wire, *edges)

        failure = tree("recover", [self.end[0][start+j*width] for j in range(r)])
        for wire in reversed(range(2*(a+d), 2*n)):
            failure = self.skip(wire, failure)

        route = [None] * r
        for p in (0, 1):
            decode = tree("decode", [v if j.bit_count() % 2 == p else failure
                                     for j, v in enumerate(children)])
            head = decode
            for j in range(r):
                if j.bit_count() % 2 == p:
                    route[j] = head
                if j != r-1:
                    for c in range(start+j*width, start+(j+1)*width):
                        head = self.skip(2*n+c, head)
                    if a == 0 and j == 0 and p == 0:
                        self.probe = head
        return tree("first", route)

    def run(self, x, i, table):
        v, counts, cells = self.root, [0]*(2*self.n), []
        past = None
        while v > 1:
            if v == self.probe:
                past = frozenset(cells)
            wire, low, high = self.gates[v]
            if wire < 2*self.n:
                counts[wire] += 1
                bit = ((i if wire % 2 else x) >> (self.n-1-wire//2)) & 1
            else:
                j = wire-2*self.n
                cells.append(j)
                bit = (table >> j) & 1
            v = high if bit else low
        return v, counts, cells, past


def check(n, b):
    g = Program(n, b)
    h = g.h
    hist, pasts = Counter(), set()
    # For larger n, cover both replies at the unique live table query.
    live = [v[0]-2*n for v in g.gates[2:] if v[0] >= 2*n and v[1] != v[2]]
    assert sorted(live) == list(range(h))
    tables = range(1 << h) if n <= 3 else (0, (1 << h)-1)
    for x, i, table in product(range(h), range(h), tables):
        out, counts, cells, past = g.run(x, i, table)
        assert out == ((x == i) and (table >> i & 1))
        assert min(counts) >= 1 and sorted(cells) == list(range(h))
        extra = sum(counts) - 2*n
        if x == i:
            assert extra == 0
        else:
            first = n - (x ^ i).bit_length()
            assert extra == 2*min(b, n-first//b*b)
        assert 0 <= extra <= 2*b
        hist[extra] += 1
        if past is not None:
            pasts.add(past)
    assert len(pasts) == (1 << (b-1))-1
    print(n, b, len(g.gates), sorted(hist.items()), len(pasts))
    return sum(hist.values())


def block_test(d):
    # Check the binary mechanism directly, outside the gate compiler.
    total = 0
    for bits in product(range(2), repeat=2*d):
        word, guess = [], []
        p = q = 0
        for t in range(d):
            a = bits[2*t + p]
            c = bits[2*t + (1-q)]
            word.append(a)
            guess.append(c)
            p ^= a
            q ^= c
        bad = [t for t in range(d) if bits[2*t] != bits[2*t+1]]
        assert [t for t in range(d) if word[t] != guess[t]] == bad[:1]
        assert (p == q) == (not bad)
        total += 1
    return total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("n b gates (extra, inputs) pasts")
    print("executions", sum(check(n, b) for n in range(1, 7) for b in range(1, n+1)))
    print("digit pairs", sum(map(block_test, range(1, 10))))
    for n in range(1, 161):
        for b in range(1, n+1):
            inventory(n, b)
    print("inventories", sum(range(1, 161)))
