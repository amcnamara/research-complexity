"""Gate replays for deletion.md. Python 3.10+, no dependencies."""

from itertools import product
from random import Random


class DAG:
    def __init__(self, n):
        self.n = n
        # The two free constant wires follow the data.
        self.zero, self.one = n, n + 1
        self.gates = []

    def add(self, op, *args):
        label = self.n + 2 + len(self.gates)
        assert all(0 <= i < label for i in args)
        self.gates.append((op, *args))
        return label

    def neg(self):
        return sum(g[0] == "~" for g in self.gates)

    def maj(self, a, b, y):
        return self.add("|", self.add("&", a, b),
                        self.add("&", self.add("|", a, b), y))

    def run(self, x):
        assert len(x) == self.n
        v, word = [*x, 0, 1], []
        for op, i, *rest in self.gates:
            if op == "~":
                word.append(v[i])
                v.append(1 - v[i])
            else:
                a, b = v[i], v[rest[0]]
                v.append(a & b if op == "&" else a | b)
        return v[self.out], tuple(word)


def lift(c):
    """Replace all but the last NOT by independent variables."""
    p = c.neg() - 1
    d = DAG(c.n + p)
    wires = [*range(c.n), d.zero, d.one]
    removed = []
    for op, *args in c.gates:
        if op == "~" and len(removed) < p:
            z = c.n + len(removed)
            removed.append((wires[args[0]], z))
            wires.append(z)
        else:
            wires.append(d.add(op, *(wires[i] for i in args)))
    y = d.raw = wires[c.out]
    for a, z in removed:
        y = d.maj(a, z, y)
    d.out = y
    assert d.neg() == 1 and len(d.gates) == len(c.gates) + 3 * p
    return d


def draw(c, cuts):
    """Preserve the actual prefix. Clone only the suffix for each cut."""
    d = DAG(c.n)
    idx = [i for i, g in enumerate(c.gates) if g[0] == "~"][-2]
    d.gates.extend(c.gates[:idx])

    def cut(j):
        wires = list(range(c.n + 2 + idx))
        proposed = [(j >> 2) & 1, (j >> 1) & 1]
        guards = []
        for op, *args in c.gates[idx:]:
            if op == "~":
                bit = proposed[len(guards)]
                guards.append((wires[args[0]], bit))
                wires.append(d.zero if bit else d.one)
            else:
                wires.append(d.add(op, *(wires[i] for i in args)))
        y = wires[c.out] if j & 1 else d.one
        for a, bit in reversed(guards):
            y = d.add("&" if bit else "|", a, y)
        return y

    a, b, t = map(cut, cuts)
    d.out = d.add("|", d.add("&", a, d.add("~", b)), t)
    assert d.neg() == c.neg() - 1
    assert len(d.gates) == 3 * len(c.gates) - 2 * idx + 3
    return d


def monotone(table):
    return all(not y or all(table[x[:i] + (1,) + x[i+1:]]
                            for i, b in enumerate(x) if not b)
               for x, y in table.items())


def source(rng, n, q, increasing):
    c = DAG(n)
    y = 0
    for _ in range(q):
        for _ in range(rng.randrange(1, 6)):
            y = c.add(rng.choice("&|"), y, rng.randrange(c.n + 2 + len(c.gates)))
        a = c.add("~", y)
        # Read the inverted value on both sides of a later join.
        y = c.add("|", c.add("&", a, rng.randrange(n)), c.add("&", a, rng.randrange(c.n + 2 + len(c.gates))))
    if increasing:
        pos = c.add("|", 0, n - 1)
        neg = c.add("~", pos)
        y = c.add("|", pos, c.add("&", neg, y))
    c.out = y
    return c


def check():
    rng = Random(6327)
    tests = rows = lifts = extra = unmasked = 0
    for n, q, safe, _ in product(range(1, 6), range(2, 8), (False, True), range(6)):
        c = source(rng, n, q, safe)
        choices = [draw(c, t) for t in [(1, 2, 7), (3, 4, 5), (1, 6, 7)]]
        data = {x: c.run(x) for x in product(range(2), repeat=n)}
        for x, (y, _) in data.items():
            assert sum(d.run(x)[0] == y for d in choices) >= 2
            rows += 1
        tests += 1
        if monotone({x: y for x, (y, _) in data.items()}):
            g = lift(c)
            table = {x: g.run(x)[0] for x in product(range(2), repeat=g.n)}
            assert monotone(table)
            g.out = g.raw
            if not monotone({x: g.run(x)[0] for x in table}):
                unmasked += 1
            for x, (y, word) in data.items():
                assert table[x + tuple(1 - b for b in word[:-1])] == y
            lifts += 1
            extra += len(table)
    print("DAGs, ternary input checks, monotone DAGs, extension words, raw tail drops:",
          tests, rows, lifts, extra, unmasked)
    assert unmasked


if __name__ == "__main__":
    check()
