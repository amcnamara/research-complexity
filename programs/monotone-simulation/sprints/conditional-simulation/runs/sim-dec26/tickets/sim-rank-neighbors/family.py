"""Labelled finite fixtures built from the pinned dense construction."""
from itertools import product
from math import comb
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sim-rank-dense"))
from fixture import Graph, add, bits, weight  # noqa: E402


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def delete(rows, pair):
    i, j = pair
    assert rows[i] >> j & 1 and rows[j] >> i & 1
    rows[i] ^= 1 << j
    rows[j] ^= 1 << i


class Family(Graph):
    def __init__(self, v):
        d = self.d = v // 256
        self.v, self.h, self.H = v, (v + 1) // 2, 5*d
        self.s = self.h - self.H
        self.unions = True
        self.block = 51*d - 10

        # Keep the old repaired residual graph. Replace all padding, permute
        # every residual label and use the new slack for the support sets.
        source = Graph(64*d, True)
        labels = list(range(v))
        Random(v + 54).shuffle(labels)

        def take(n):
            return [labels.pop() for _ in range(n)]

        self.pad = take(self.s)
        self.univ = pad = bits(self.pad)
        self.residual = ((1 << v) - 1) ^ pad
        rows = self.rows = [pad] * v
        for i in self.pad:
            rows[i] = ((1 << v) - 1) ^ (1 << i)
        old_pad = bits(source.pad)
        translate = {i: labels.pop() for i in range(source.v) if not old_pad >> i & 1}
        for i, j in translate.items():
            rows[j] |= bits(translate[k] for k in members(source.rows[i] & ~old_pad))

        def mapped(group):
            return [mapped(z) if isinstance(z, list) else translate[z] for z in group]

        for key in ("A", "U", "R", "core", "X", "Z", "P", "Q", "common", "private"):
            setattr(self, key, mapped(getattr(source, key)))
        self.extra = [take(16*d), take(16*d)]
        self.support = take(32*d)
        for group, helpers in zip(self.extra, (self.X, self.Z)):
            for i, j in product(group, sum(helpers, [])):
                add(rows, i, j)
        self.helpers = sum(self.X + self.Z, [])

        # First full exposure occurs at level zero for x0, at l for xl,
        # and at l+1 for yl. Count fixed neighbors and add the own classes.
        rem = sum(self.R, [])
        x0 = [X[0] for X in self.X]
        stages = x0 + [X[2*r + off] for r in range(d) for off in (1, 2) for X in self.X]
        copies = self.common[self.H-2:]
        self.twins = self.common[d:self.H-2]
        self.by_stage = dict(zip(stages, copies, strict=True))
        self.high_copies = copies
        own = bits(sum(self.A + self.U, []))
        targets = [rows[z].bit_count() - self.s for z in rem]
        targets += [self.H + 2*(d+1)] * len(self.twins)
        for x in stages:
            # Opposite classes are always attached.
            target = (rows[x] & ~own).bit_count() - self.s + 2*d
            target += 2*d if any(x in X[1::2] for X in self.X) else d
            targets.append(target)
        self.used = {z: 0 for z in self.common}
        for z, t in zip(self.common, targets, strict=True):
            assert 2*d <= t <= 32*d
            self.raise_by(z, t - 2*d)

        def universal_edges(v, s):
            return comb(s, 2) + s*(v-s)

        base = source.W0 - universal_edges(source.v, source.s)
        self.W0 = (base + universal_edges(v, self.s) + 16*d*(10*d+4)
                   + sum(t-2*d for t in targets))
        assert weight(rows) == self.W0
        self.Amask = bits(self.pad + self.helpers + copies)
        self.Cmask = bits(self.core)

    def raise_by(self, z, delta):
        start = self.used[z]
        assert 0 <= delta <= len(self.support)-start
        for w in self.support[start:start+delta]:
            add(self.rows, z, w)
        self.used[z] += delta

    def begin(self, r):
        self.r = r
        self.j = self.done = self.growth = 0
        self.D, self.c = self.h + 2*(self.d+1) + 5*r, self.h + 4*r
        self.W = self.W0 + self.block*r
        assert self.W == weight(self.rows)
        self.main = [A.copy() for A in self.A]
        self.comp = [U.copy() for U in self.U]
        self.match = [(p, self.Q[(k+r) % self.d]) for k, p in enumerate(self.P)]
        self.levels()

    def support_step(self, amount, growth):
        assert self.done + amount <= len(self.twins)
        for z in self.twins[self.done:self.done+amount]:
            self.raise_by(z, 5)
        self.done += amount
        for X in self.X:
            self.raise_by(self.by_stage[X[2*self.r]], growth)
        self.growth += growth

    def advance(self, e, donors, pivots):
        for i, a in enumerate(e):
            self.core_step(i, a, 0)
            for p in donors[i]:
                self.core_step(i, p, 1)
        for pair in pivots:
            self.outside_step(pair)
        b = len(pivots)
        self.support_step(2+4*b, 2*b)
        self.j += 1
        assert weight(self.rows) == self.W + (20+53*b)*self.j

    def synchronize(self):
        for side in (0, 1):
            for kind, left in enumerate([self.main, self.comp]):
                for i in left[side].copy():
                    self.core_step(side, i, kind)
        for pair in self.match.copy():
            self.outside_step(pair)
        self.support_step(len(self.twins)-self.done, self.d-self.growth)
        assert weight(self.rows) == self.W + self.block
        assert all(self.rows[z].bit_count() == self.D+5 for z in self.twins)
