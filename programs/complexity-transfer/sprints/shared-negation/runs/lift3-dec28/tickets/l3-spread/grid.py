"""Replay the re-encoding on abstract attained records, including bad supplies."""
from itertools import product
from random import Random


def dominates(t, u):
    return t[0] >= u[0] and t[1] >= u[1]


class Grid:
    def __init__(self, k, ports, H, states):
        self.k = k
        self.n = n = 1 << k
        self.states = states  # pairs (transcript, weight) with a set of required signs
        self.ports = ports
        self.H = H
        cells = tuple(sorted(states))
        self.level = {}
        falls = {}
        for v in cells:
            incoming = [(0, 0)]
            for u in self.level:
                if not dominates(v, u):
                    continue
                diff = v[1] * H // ports - u[1] * H // ports
                advance = diff if 1 in states[u] and 1 in states[v] else 0
                step = int(u[0] < v[0] and 1 in states[u] and 0 in states[v])
                incoming.append((self.level[u] + max(step, advance), falls[u] + step))
            self.level[v] = max(x for x, _ in incoming)
            falls[v] = max(y for _, y in incoming)
        self.D = 1 + max(self.level[v] for v in cells if 0 in states[v])
        self.F = 1 + max(falls[v] for v in cells if 0 in states[v])
        self.h = (self.D - 1).bit_length()
        self.Q = 1 << self.h
        self.pos = next(t for t in cells if 1 in states[t] and self.level[t] == 0)
        self.neg = next(t for t in cells if 0 in states[t] and self.level[t] == self.D - 1)
        assert self.D <= self.F + H and self.F <= n and self.Q <= 2 * n
        self.table = {}
        for w in range(ports + 1):
            for p in range(n):
                lower = [u for u in cells if dominates((p, w), u)]
                r = max([0] + [self.level[u] for u in lower])
                for b in (0, 1):
                    tag = max([2 * r] + [2 * self.level[u] + 1 for u in lower
                                         if 1 in states[u] and 2 * u[0] + 1 <= 2 * p + b])
                    self.table[2 * p + b, w] = tag
                    assert tag // 2 == r
                    if b in states.get((p, w), ()):
                        assert tag == 2 * self.level[p, w] + b
        for (tag, w), value in self.table.items():
            if w:
                assert value >= self.table[tag, w - 1]
            if tag:
                assert value >= self.table[tag - 1, w]

    def query(self, p, w, sign, targets, final, garbage):
        """One pass with simultaneous one-hot targets, possibly none or several."""
        correct = True
        pairs = []
        labels = {0}
        for i in reversed(range(self.k)):
            c = (p if correct else garbage) >> i & 1
            supply = int(any(self.table[2 * ((z << (i+1)) + (1 << i) - 1) + 1, w] >= a
                             for z in labels for a in targets))
            pairs.append((c, supply))
            labels = {2*z + b for z in labels for b in (0, 1) if (c if b else supply)}
            correct = correct and c != supply
        ans = (sign if correct else (garbage >> self.k & 1)) if final else 0
        tail = int(any(self.table[2*z + ans, w] >= a for z in labels for a in targets))
        for c, b in reversed(pairs):
            tail = (c & b) | ((c | b) & tail)
        assert tail == any(self.table[2*p + sign, w] >= a for a in targets)
        return tail

    def run(self, v, sign, forced, garbage):
        p, w = v
        flags = {0}
        record = 0
        for i in reversed(range(self.h)):
            targets = [2 * min((2*t+1) << i, self.D - 1) for t in flags]
            bit = self.query(p, w, sign, targets, False, garbage)
            record = 2 * record + bit
            left = forced[self.h-1-i]
            if left is None:
                left = 1 - bit
            flags = {2*t + b for t in flags for b in (0, 1) if (bit if b else left)}
        targets = [2 * (self.D - 1 if t == self.Q - 1 else min(t, self.D - 2)) + 1
                   for t in flags]
        out = self.query(p, w, sign, targets, True, garbage)
        return record, out


def examples():
    # All sign tables of two old transcript values on three weights.
    choices = [(), (0,), (1,), (0, 1)]
    for data in product(choices, repeat=6):
        if not all(any(b in entry for entry in data) for b in (0, 1)):
            continue
        states = {divmod(i, 3): entry for i, entry in enumerate(data) if entry}
        yield Grid(1, 2, 2, states)
    rng = Random(7489)
    for k in (2, 3, 4):
        for _ in range(40):
            P = 5
            n = 1 << k
            states = {(p, w): rng.choice(choices[1:]) for p in range(n)
                      for w in range(P + 1) if rng.randrange(3) == 0}
            states[0, 0] = (0,)
            states[n-1, P] = (1,)
            yield Grid(k, P, rng.randint(1, n), states)


def check():
    grids = decisions = constants = 0
    for g in examples():
        grids += 1
        for s, signs in g.states.items():
            for b in signs:
                for garbage in range(2 * g.n):
                    rec, out = g.run(s, b, [None] * g.h, garbage)
                    assert out == b
                    assert rec == (g.Q - 1 if g.level[s] >= g.D - 1 else g.level[s])
                    decisions += 1
        for forced in product([None, 0, 1], repeat=g.h):
            fixed = [t for t in forced if t is not None]
            if fixed:
                if fixed[0]:
                    assert g.run(g.neg, 0, forced, 0)[1] == 1
                else:
                    assert g.run(g.pos, 1, forced, 0)[1] == 0
                constants += 1
    print("grids, decisions with tail choices, constant substitutions:", grids, decisions, constants)
    # Strict improvement on the one-dimensional fall count.
    narrow = Grid(2, 8, 2, {(i, 6-i): (0, 1) for i in range(4)})
    assert narrow.D == 1
    # Saturation even with a single additional positive rise.
    tight = Grid(2, 8, 2, {(0, 1): (1,), **{(i, 6): (0, 1) for i in range(4)}})
    assert (tight.F, tight.D) == (4, 5)


if __name__ == "__main__":
    check()
