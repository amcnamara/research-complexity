"""Compile a blank machine to the polylogarithmic voter sentence.

Use the reader, selector checks, tiling and ordinary syntax from logic-path-radix
at cfad8bd783934af14f5aa207414ef4dde196b6a7. Only the layout budget and voting
rule change. No graph size or horizon enters this compiler.
"""
from pathlib import Path
import sys

from counts import budget, patterns

RADIX = Path(__file__).resolve().parent.parent / "logic-path-radix"
sys.path.insert(0, str(RADIX))
from language import Sentence
from syntax import Terms
from tiles import stationary, moving


class Layout:
    """The exact radix roles and attachment codes, with a larger budget d."""
    def __init__(self, k, r, tiles):
        self.k, self.r, self.tiles = k, r, tiles
        self.bits = (r-1).bit_length()
        q = max(2, len(tiles.tiles))
        self.d, self.h, self.c, self.g, self.fill = budget(k, r, q)
        self.L = self.g+3
        self.lengths = range(3, self.L+2)
        self.channels = ["I"]+["Q"+str(i) for i in range(1, self.bits)]
        self.sparse = ["D"+str(i) for i in range(self.h)]
        self.spare = ["W"+str(i) for i in range(self.c-self.h-5)]
        self.full = ["S", "H", "V"]+self.spare
        self.words = ["A", "B"]+self.sparse+self.full
        self.tiled = ("A", "S", "H", "V")
        self.codes = [("I", a) for a in "XY"]
        self.codes += [(a, None) for a in ["M", "R"]+self.channels[1:]]
        self.codes += [(a, t) for a in self.words for t in
                       (range(len(tiles.tiles)) if a in self.tiled else [None])]
        self.codes += [("pad", i) for i in range(self.fill)]
        self.index = {x: i for i, x in enumerate(self.codes)}
        assert len(self.words) == self.c
        assert len(self.codes) == len(self.index) <= 1 << (self.g-1)
        self.allowance = [patterns(k, self.d, s) for s in range(k+1)]
        assert self.allowance[0] <= self.fill
        assert max(self.allowance[1:]) <= len(self.spare)


class PowerSentence(Sentence):
    """Each subterm denotes a unary set or a closed truth value."""
    def __init__(self, k, r, tiles):
        self.layout = a = Layout(k, r, tiles)
        self.m = t = Terms()
        # Freeze all roles using the actual start. Ignore the old bonus positions.
        self.parse, _, self.role, self.tag = self.reader()
        I, M, R = (self.role[name] for name in ("I", "M", "R"))
        high = t.join(*(self.role[q] for q in a.channels[1:]))
        self.fixed = t.join(*(self.tag["pad", i] for i in range(a.allowance[0])))
        self.support = J = t.meet(I, t.near(t.start))
        agrees = t.meet(t.every(J), t.neg(t.near(t.diff(I, J))), t.neg(t.near(high)))
        anchored = t.near(t.meet(M, t.near(J)))
        match = t.meet(agrees, anchored)

        # Z_i is compared against *all* vertices in that role. Record the
        # membership subterm as well as uniqueness for the deletion controls.
        self.matches = [t.meet(match, self.role[name])
                        for name in a.spare[:max(a.allowance[1:])]]
        singles = [t.meet(z, t.one(z)) for z in self.matches]
        self.steps = []
        remaining, valid, branches = J, t.all, []
        for s in range(1, k+1):
            least = t.diff(remaining, t.near(t.diff(R, t.every(remaining))))
            one = t.one(least)
            local, grid = self.selector(least)
            valid = t.meet(valid, one, local, grid)
            remaining = t.diff(remaining, least)
            end = t.none(remaining)
            self.steps.append((least, one, local, grid, end))
            eligible = t.join(*singles[:a.allowance[s]])
            branches.append(t.meet(valid, end, eligible))
        self.root = t.meet(self.parse, t.start, t.join(self.fixed, *branches))

    def selector(self, name):
        # The reader and the replacement unary name are already constructed.
        # Only newly built selector atoms will resolve to that replacement.
        old = self.m.start
        try:
            self.m.start = name
            return self.checks()
        finally:
            self.m.start = old


if __name__ == "__main__":
    for k, r, tiles in [(1, 2, stationary()), (2, 2, stationary()),
                        (2, 2, moving()), (2, 3, stationary()), (2, 4, stationary()),
                        (3, 10, stationary())]:
        p = PowerSentence(k, r, tiles)
        print("power, base, tiles, pattern counts, terms, expanded chars",
              k, r, len(tiles.tiles), p.layout.allowance,
              len(p.m.nodes), p.m.length(p.root))
