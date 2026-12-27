"""Compile the capped sentence from a tile machine, independently of the bound.

Imports the unchanged binary instance of the layout, reader, checks and tree
syntax at logic-path-radix, cfad8bd783934af14f5aa207414ef4dde196b6a7.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-radix"))
from language import Layout, Sentence
from syntax import Terms
from tiles import stationary, moving, Tiles


class Inside(Sentence):
    def __init__(self, tiles):
        self.layout = Layout(2, tiles)
        self.m = t = Terms()
        self.parse, self.bonus, self.role, self.tag = self.reader()
        data = t.join(*self.role.values())
        self.second = t.diff(t.near(self.bonus), t.join(data, t.every(self.bonus)))
        f = t.start
        self.owner = t.meet(self.role["I"], t.join(f, t.near(t.meet(f, self.role["M"]))))
        # Only occurrences in the selector checks change. Role definitions
        # and the entire reader continue to use the actual first singleton.
        try:
            t.start = self.owner
            self.local, self.grid = self.checks()
        finally:
            t.start = f
        pair = t.meet(t.one(self.owner), self.local, self.grid)
        self.root = t.meet(self.parse, f, t.join(self.bonus, self.second, pair))


class Output(Terms):
    def pieces(self, i, x):
        if self.nodes[i][0] == "covers":
            y = "y" if x == "x" else "x"
            return (f"(forall {y}.(!", (self.nodes[i][1], y),
                    f" | (({x}={y}) | E({x},{y}))))")
        return super().pieces(i, x)


class Capped:
    def __init__(self, tiles):
        self.inner = inside = Inside(tiles)
        self.m = t = Output()
        self.live = t.near(t.all)
        self.hub = t.meet(self.live, t.add("covers", self.live))
        self.active = p = t.diff(self.live, self.hub)
        self.guard = t.meet(t.one(self.hub), p, t.start)
        self.mapping = mapping = []
        for op, *args in inside.m.nodes:
            if op == "all":
                image = p
            elif op == "first":
                image = t.meet(p, t.start)
            else:
                image = t.add(op, *(mapping[j] for j in args))
                # Boolean combinations of subsets of P are already clipped.
                # All quantified terms, including truth constants, need P.
                if op not in ("and", "or", "except"):
                    image = t.meet(p, image)
            mapping.append(image)
        self.root = t.meet(self.guard, mapping[inside.root])

    def write(self, stream):
        for fragment in self.m.sentence(self.root):
            stream.write(fragment)


if __name__ == "__main__":
    for tiles in (stationary(), moving()):
        p = Capped(tiles)
        guard = "".join(p.m.sentence(p.guard))
        assert len(guard) == p.m.length(p.guard)
        assert guard.count("(") == guard.count(")")
        print("tiles, d, nodes, guard chars, expanded chars",
              len(tiles.tiles), p.inner.layout.d, len(p.m.nodes),
              len(guard), p.m.length(p.root))
