"""Cycle filters, a random chain bound by enumeration, and the one-NOT response."""
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random

from geometry import subs, support


def filters(n):
    cells = [[] for _ in range(n + 1)]
    for pattern in product((0, 1, 2), repeat=n):
        face = sum(1 << i for i in range(1 << n)
                   if all(a == 2 or (i >> j) & 1 == a for j, a in enumerate(pattern)))
        cells[pattern.count(2)].append(face)
    assert all(len(cells[i]) == comb(n, i) * (1 << (n-i)) for i in range(n+1))
    denom = 1
    for level in cells:
        denom *= len(level)
    largest = hits = 0
    for subset in range(1 << (1 << n)):
        counts = [sum((f & subset).bit_count() == 1 for f in level) for level in cells]
        mass = sum(c * (denom // len(level)) for c, level in zip(counts, cells))
        largest = max(mass, largest)
        hits = max(hits, sum(counts))
    assert largest <= 2*denom and hits < 3**n
    print("bits", n, "subsets", 1 << (1 << n), "max chain sum", Fraction(largest, denom),
          "max isolated", hits, "of", 3**n)


class Gates:
    def __init__(self, universe):
        self.full = universe
        self.binary = self.unary = 0

    def conj(self, seq):
        out = self.full
        vals = list(seq)
        self.binary += max(len(vals)-1, 0)
        for x in vals:
            out &= x
        return out

    def disj(self, seq):
        out = 0
        vals = list(seq)
        self.binary += max(len(vals)-1, 0)
        for x in vals:
            out |= x
        return out

    def neg(self, x):
        self.unary += 1
        return self.full ^ x

    def sumsets(self, sets):
        val = (self.full, 0)
        for x in sets:
            val = tuple(self.disj(self.conj((val[i], x[b ^ i])) for i in (0, 1)) for b in (0, 1))
        return val


def trial():
    rng = Random(20261227)
    complete = list(combinations(range(4), 2))
    triangle = [(4, 5), (5, 6), (4, 6)]
    core = [(i+a, (i+1) % 5+a) for i in range(5) for a in (7, 12)]
    core += [(i+7, i+12) for i in range(5)]
    edges = complete + triangle + core + list(zip([0, 1, 2, 3, 4, 4, 5, 5, 6, 6], range(7, 17)))
    vertices = range(17)
    cycle = (4, 5, 6)
    other = [v for v in vertices if v not in cycle]
    inc = support(vertices, edges)
    outside = (1 << 6)-1
    tri = 7 << 6
    all_edges = (1 << len(edges))-1
    even = [x for x in subs(outside) if all(not (x & m).bit_count() % 2 for m in inc.values())]
    cases, answer = [], 0
    for remove, symbol in product(even, (0, 1, 2)):
        main = all_edges ^ remove ^ (tri if symbol != 1 else 0)
        flips = [0] + [1 << i for i in range(len(edges))] + [rng.getrandbits(len(edges)) for _ in range(16)]
        for flip in flips:
            for yes in (False, True):
                # Set all charges to zero for the positive control, which contains 'flip'.
                y = []
                for v, star in inc.items():
                    ok = {a for a in subs(star)
                          if ((a ^ flip) & main & star).bit_count() % 2 == (v == 7 and not yes)
                          and (symbol != 2 or not ((a ^ flip) & star & tri).bit_count() % 2)}
                    if yes:
                        assert flip & star in ok
                    y.append(ok)
                answer |= int(yes) << len(cases)
                cases.append(y)
    paired = len(cases)//2
    for i in range(512):
        row = rng.getrandbits(len(edges))
        extra = (i % 17) / 16
        answer |= 1 << len(cases)
        cases.append([{row & star} | {a for a in subs(star) if rng.random() < extra}
                      for star in inc.values()])
    g = Gates((1 << len(cases))-1)
    ports = [{a: sum(1 << j for j, y in enumerate(cases) if a in y[v])
              for a in subs(mask)} for v, mask in inc.items()]
    empty, unique, rhs, rails = [], [], [], {}
    for v in other:
        removals = {}
        for s in subs(inc[v]):
            if s == 0 or (inc[v] ^ s) & ~outside:
                continue
            for r in (0, 1):
                removals[s, r] = g.disj(p for a, p in ports[v].items() if (a & s).bit_count() % 2 != r)
        empty.append(g.conj(removals.values()))
        unique.extend(g.disj((a, b)) for a, b in combinations(removals.values(), 2))
        rhs.append(tuple(g.conj(x for (_, r), x in removals.items() if r != bit) for bit in (0, 1)))
        for e in range(6):
            if inc[v] >> e & 1:
                rails[v, e] = tuple(g.conj(x for (s, _), x in removals.items() if (s >> e) & 1 != bit)
                                    for bit in (0, 1))
    ambiguous = g.neg(g.conj(unique))
    mismatch = [g.conj((rails[u, e][bit], rails[v, e][1-bit]))
                for e, (u, v) in enumerate(complete) for bit in (0, 1)]
    both = []
    for use in (False, True):
        mask = all_edges if use else all_edges ^ tri
        both.append(g.sumsets(tuple(g.disj(x for a, x in ports[v].items() if (a & mask).bit_count() % 2 == bit)
                                    for bit in (0, 1)) for v in cycle))
    rhs.append(tuple(g.conj(z) for z in zip(*both)))
    result = g.disj(empty + [ambiguous] + mismatch + [g.sumsets(rhs)[0]])
    assert result == answer and g.unary == 1
    print("one-NOT separator negatives", paired, "positives", answer.bit_count(),
          "binary gates", g.binary, "unary", g.unary)


if __name__ == "__main__":
    for k in range(1, 5):
        filters(k)
    trial()
