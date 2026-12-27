"""Logarithmic degree compiler. The machine and power are its only inputs.

Reuse the ordinary syntax, distance layers and finite tiling rule from
logic-path-radix at cfad8bd783934af14f5aa207414ef4dde196b6a7.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-radix"))
from syntax import Terms
from language import Sentence
from tiles import Tiles, stationary, moving


class Layout:
    def __init__(self, tiles, power):
        assert power >= 1
        self.tiles, self.a, self.h = tiles, power, 2*power
        self.tags = [("tile", i) for i in range(len(tiles.tiles))]
        self.wires = [("signal", j) for j in range(1, self.h+1)]
        self.prefix = [("word", j) for j in range(self.h)]
        self.roles = ["columns", "left", "right", "xo", "xi", "yo", "yi"]
        self.roles += self.wires + self.prefix + self.tags
        self.p = len(self.roles)+self.h+3
        self.lengths = range(self.p+2, self.p+7)
        self.longest = self.p+6

    def bound(self, m):
        return 2+sum(self.lengths)+m+9*self.p*m**self.h

    def onset(self):
        m = max(4, 3*self.h)
        while self.bound(m) > 1 << (m+2):
            m += 1
        return m


class Gate(Sentence):
    def __init__(self, tiles, power):
        self.m = t = Terms()
        self.layout = Layout(tiles, power)
        self.frame = self.read_frame()
        self.shape, self.letter, self.tiles = self.validate()
        self.root = t.meet(self.frame, t.start, t.join(self.bonus,
                           t.meet(self.I, self.shape, self.letter, self.tiles)))

    def read_frame(self):
        t, a = self.m, self.layout
        m, j, N, d = t.meet, t.join, t.near, t.diff
        p, height = a.p, a.longest
        live = N(t.all)
        shells, reach = self.layers(t.start, 2*height-1)
        far = shells[0]
        for shell in shells[1:]:
            far = j(shell, m(t.none(shell), far))
        center = self.layers(far, height)[0][height]
        guards = [t.sub(live, reach), t.one(far), t.one(center)]
        layers, _ = self.layers(center, height+1)
        taken = center
        arms = []
        for length in a.lengths:
            v = d(layers[length], N(layers[length+1]))
            back = []
            for depth in range(length, 0, -1):
                guards.extend([t.one(v), t.none(m(taken, v))])
                back.append(v)
                taken = j(taken, v)
                v = m(layers[depth-1], N(v))
            guards.append(t.some(m(center, v)))
            arms.append([center]+back[::-1])
        guards.append(t.sub(N(center), j(*(path[1] for path in arms))))
        out = d(live, taken)
        guards.append(t.sub(out, j(*layers[2:p+2])))
        for arm, path in enumerate(arms):
            for i in range(1, len(path)):
                allowed = path[i-1]
                if i+1 < len(path):
                    allowed = j(allowed, path[i+1])
                if ((arm in (0, 1) and i == p) or
                        (arm == 2 and i <= len(a.roles))):
                    allowed = j(allowed, out)
                guards.append(t.sub(N(path[i]), allowed))
        gate, aux = arms[0][p], arms[1][p]
        eligible = m(out, N(gate))
        fixed = m(eligible, N(aux))
        self.I = I = d(eligible, fixed)
        self.bonus = j(arms[0][p-1], arms[0][p+1], fixed)
        guards += [t.one(fixed), t.sub(eligible, layers[p+1]), t.some(I), t.neg(t.one(I))]
        self.role = {}
        seen = eligible
        for i, name in enumerate(a.roles, 1):
            v = arms[2][i]
            for depth in range(i+1, p+2):
                v = m(out, layers[depth], N(v))
            guards.append(t.none(m(seen, v)))
            seen = j(seen, v)
            self.role[name] = v
        guards.append(t.sub(m(out, layers[p+1]), seen))
        self.gate, self.center = gate, center
        return m(*guards)

    def validate(self):
        t, a, roles, I, F = self.m, self.layout, self.role, self.I, self.m.start
        m, j, N, d = t.meet, t.join, t.near, t.diff
        columns = roles["columns"]

        def least(rows):
            return d(rows, N(d(columns, t.every(rows))))

        first = least(I)
        last = m(I, t.every(m(columns, N(I))))
        row = m(columns, N(F))
        more = N(d(columns, row))
        includes = t.every(row)
        earlier = d(d(I, more), includes)
        later = m(I, more, includes)
        cyclic = j(least(later), m(t.none(later), first))
        checks = [t.sub(I, j(earlier, later, F)), t.some(row),
                  t.one(first), t.one(last), t.one(cyclic)]
        tag = [roles[key] for key in a.tags]
        w = [roles[key] for key in a.prefix]+[j(*tag)]
        self.levels = w
        shape = [t.one(w[0]), t.sub(w[0], N(roles["left"])),
                 t.sub(w[0], N(roles["right"]))]

        def digits(rows):
            # A typed path from a selector ends at a word bearing that
            # selector as its last digit. Earlier digits come via parents.
            v = rows
            for wire in a.wires:
                v = m(roles[wire], N(v))
            read = [None]
            for k in range(1, a.h+1):
                read.append([m(w[k], N(v))])
                for z in range(k+1, a.h+1):
                    read[k].append(m(w[z], N(read[k][-1])))
            return read

        here, other = digits(F), digits(d(I, F))
        each, zero, top, next_digit = (digits(rows) for rows in (I, first, last, cyclic))
        for k in range(1, a.h+1):
            shape += [t.sub(w[k], N(w[k-1])), t.sub(w[k], each[k][0])]
            checks.append(t.sub(w[k-1], N(here[k][0])))
            for b, c in zip(here[k], other[k], strict=True):
                checks.append(t.none(m(b, c)))
        leaf = w[-1]

        def follow(axis, targets):
            return N(m(roles[axis+"o"], N(m(roles[axis+"i"], N(targets)))))

        grid, left, right = [], {}, {}
        for axis, offset in [("x", 1), ("y", a.a+1)]:
            positions = range(offset, offset+a.a)
            left[axis] = m(*(zero[k][-1] for k in positions))
            right[axis] = m(*(top[k][-1] for k in positions))
            ends = follow(axis, leaf)
            grid += [t.sub(d(leaf, right[axis]), ends), t.none(m(right[axis], ends))]
            for k in range(1, a.h+1):
                carry = m(*(top[i][-1] for i in range(offset, k))) if k in positions else t.empty
                for condition, output in [(carry, next_digit), (t.neg(carry), here)]:
                    checks.append(t.none(m(condition, here[k][-1],
                                           follow(axis, d(leaf, output[k][-1])))))

        T = a.tiles
        for k, tile in enumerate(T.tiles):
            for boundary, missing in [(left["x"], tile[0] is None),
                                      (right["x"], tile[2] is None)]:
                grid.append(t.sub(tag[k], boundary if missing else t.neg(boundary)))
            if not T.initial_ok(tile):
                grid.append(t.none(m(tag[k], left["y"])))
            if not T.final_ok(tile):
                grid.append(t.none(m(tag[k], right["y"])))
            for axis, table in [("x", T.h), ("y", T.v)]:
                allowed = j(*(tag[u] for u in table[k]))
                grid.append(t.none(m(tag[k], follow(axis, d(leaf, allowed)))))
        return m(*shape), m(*checks), m(*grid)

    def write(self, stream):
        for literal in self.m.sentence(self.root):
            stream.write(literal)


if __name__ == "__main__":
    for tiles, power in [(stationary(), 1), (stationary(), 2), (moving(), 2)]:
        p = Gate(tiles, power)
        print("tiles, power, p, onset, terms, chars", len(tiles.tiles), power,
              p.layout.p, p.layout.onset(), len(p.m.nodes), p.m.length(p.root))
