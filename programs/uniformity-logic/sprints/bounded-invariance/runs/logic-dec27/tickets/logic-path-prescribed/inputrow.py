"""An ordinary two-name formula for a unary input of length m+3.

Use the layout and sentence writer from logic-path-logdegree at
d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac. The supplied transition
table includes any needed simulation and timeout, with 0 blank and 1 unary.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-logdegree"))
from compiler import Gate, Tiles


class UnaryTiles(Tiles):
    def initial_ok(self, tile):
        # The base compiler must not test the blank-tape initial row.
        # UnaryGate checks it from the forced address sets instead.
        return True


def power(coefficient, exponent):
    """For time at most coefficient*(k+1)^exponent on k=m+3, m>=4."""
    assert coefficient >= 1 and exponent >= 0
    return max(2, 2*exponent+coefficient.bit_length())


class UnaryGate(Gate):
    def validate(self):
        shape, letters, grid = super().validate()
        a, t, r = self.layout, self.m, self.role
        T = a.tiles
        assert isinstance(T, UnaryTiles) and T.blank == 0 and 1 in T.letters and a.a >= 2
        meet, join, near, diff = t.meet, t.join, t.near, t.diff
        first = diff(self.I, near(diff(r["columns"], t.every(self.I))))
        v = first
        for wire in a.wires:
            v = meet(r[wire], near(v))
        reads_first = near(v)
        zero = []
        for j in range(1, a.h+1):
            at = meet(self.levels[j], reads_first)
            for level in self.levels[j+1:]:
                at = meet(level, near(at))
            zero.append(at)

        def right(sources):
            v = meet(r["xo"], near(sources))
            v = meet(r["xi"], near(v))
            return meet(self.levels[-1], near(v))

        self.row = meet(*zero[a.a:])
        self.segment = meet(*zero[1:])
        self.origin = meet(*zero)
        self.marked = self.segment
        for _ in range(3):
            self.marked = join(self.marked, right(self.marked))
        rest = diff(self.row, self.marked)

        def holds(letter, state):
            return join(*(r[a.tags[i]] for i, tile in enumerate(T.tiles)
                          if T.drop(tile[1]) == (letter, state)))

        self.initial = meet(t.sub(self.marked, self.row), t.some(rest),
                            t.sub(self.origin, holds(1, (T.initial,))),
                            t.sub(diff(self.marked, self.origin), holds(1, None)),
                            t.sub(rest, holds(0, None)))
        self.other_grid = grid
        return shape, letters, meet(grid, self.initial)


def parity():
    # Read the unary prefix, enter A exactly for even length. The other
    # branch stays in R. The table itself checks acceptance at the end.
    return UnaryTiles(0, "E", "A", [0, 1],
                      [("E", 1, 1, 1, "O"), ("O", 1, 1, 1, "E"),
                       ("E", 0, 0, 0, "A"), ("O", 0, 0, 0, "R"),
                       ("R", 0, 0, 0, "R")])


if __name__ == "__main__":
    machine = parity()
    gate = UnaryGate(machine, 2)
    print("tiles, p, onset m, shared terms, ordinary characters", len(machine.tiles),
          gate.layout.p, gate.layout.onset(), len(gate.m.nodes), gate.m.length(gate.root))
