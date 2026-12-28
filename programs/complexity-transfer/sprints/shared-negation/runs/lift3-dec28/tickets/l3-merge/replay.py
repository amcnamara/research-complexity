"""Packed truth tables for the unpruned layout in merge.md. Standard library only."""
from random import Random


class Gates:
    def __init__(self, n):
        self.one = (1 << (1 << n)) - 1
        self.w = [0, self.one] + [
            sum(((t >> i) & 1) << t for t in range(1 << n)) for i in range(n)
        ]
        self.binary = self.unary = 0

    def AND(self, x, y):
        self.binary += 1
        return x & y

    def OR(self, x, y):
        self.binary += 1
        return x | y

    def NOT(self, x):
        self.unary += 1
        return x ^ self.one

    def J(self, x, y, r):
        return self.OR(self.AND(x, y), self.AND(self.OR(x, y), r))

    def xor(self, x, y):
        a, b = x
        c, d = y
        return (self.OR(self.AND(a, d), self.AND(b, c)),
                self.OR(self.AND(a, c), self.AND(b, d)))

    def subtract(self, target, z):
        # High bit first. Subtract by adding complement and carry in.
        carry = (self.one, 0)
        low = []
        for x, y in zip(reversed(target), reversed([(0, self.one)] + z), strict=True):
            y = y[::-1]
            low.append(self.xor(self.xor(x, y), carry))
            carry = tuple(self.J(*args) for args in zip(x, y, carry))
        return carry, low[::-1]

    def fold(self, pairs, tail):
        for d, s in reversed(pairs):
            tail = self.J(d, s, tail)
        return tail


class Cuts:
    """Each tuple defines a new wire after constants 0, 1 and input wires."""
    def __init__(self, g, ops, k):
        self.g, self.k = g, k
        self.start = len(g.w)
        self.ops = dict(enumerate(ops, self.start))
        self.out = self.start + len(ops) - 1
        self.u = sum(op != "NOT" for op, *_ in ops)
        before = set()
        after = set()
        for i, (op, *args) in reversed(self.ops.items()):
            if i in before or op == "NOT":
                before.update(args)
        self.pre = dict(enumerate(g.w))
        self.passes, self.post = [], []
        self.middle = 0
        for i, (op, *args) in self.ops.items():
            if op == "NOT" or after.intersection(args):
                after.add(i)
            if op == "NOT":
                self.passes.append(i)
            elif i not in before:
                self.post.append(i)
            elif i in after:
                self.passes.append(i)
                self.middle += 1
            else:
                self.eval_binary(i, self.pre)

    def eval_binary(self, i, values):
        op, x, y = self.ops[i]
        values[i] = getattr(self.g, op)(values[x], values[y])

    def run(self, supply):
        values = self.pre.copy()
        pairs = []
        for i in self.passes:
            op, *args = self.ops[i]
            if op == "NOT":
                s = supply(pairs)
                pairs.append((values[args[0]], s))
                values[i] = s
            else:
                self.eval_binary(i, values)
        while len(pairs) < self.k:
            pairs.append((0, supply(pairs)))
        return pairs, values

    def finish(self, values):
        for i in self.post:
            self.eval_binary(i, values)
        return values[self.out]

    def direct(self):
        values = dict(enumerate(self.g.w))
        for i, (op, *args) in self.ops.items():
            vals = [values[j] for j in args]
            if op == "NOT":
                values[i] = self.g.one ^ vals[0]
            elif op == "AND":
                values[i] = vals[0] & vals[1]
            else:
                values[i] = vals[0] | vals[1]
        return values


def overhead(k):
    return (k + 2) * (4 * k + (k + 1) * (24 * k + 22)) + k + 1


def test(n, ops1, ops2, k):
    g = Gates(n)
    a, b = (Cuts(g, ops, k) for ops in (ops1, ops2))
    zero, one = (0, g.one), (g.one, 0)

    def query(t):
        def inner(z):
            carry, diff = g.subtract(t, z)
            pairs, wires = b.run(lambda prefix: diff[len(prefix) + 1][1])
            vote = g.OR(carry[1], g.AND(diff[0][1], g.fold(pairs, g.one)))
            return vote, wires

        def supply(prefix):
            z = prefix + [zero] + [one] * (k - len(prefix) - 1)
            return inner(z)[0]

        pairs, first = a.run(supply)
        tail, second = inner(pairs)
        return g.fold(pairs, tail), first, second

    total = []
    if k:
        for i in range(k + 1):
            d = query(total + [one] + [zero] * (k - i))[0]
            total.append((d, g.NOT(d)))
        vote, x, y = query(total)
        assert vote == g.one
    else:
        x, y = a.pre.copy(), b.pre.copy()
    for circuit, wires in ((a, x), (b, y)):
        circuit.finish(wires)
        assert wires == circuit.direct()  # every original wire, at every input
    size = a.u + b.u
    if k:
        size += ((k + 1) * a.middle + ((k + 2) * (k + 1) - 1) * b.middle
                 + overhead(k))
    assert g.unary == (k + 1 if k else 0)
    assert g.binary + g.unary == size
    assert size <= (k + 2) * a.u + ((k + 2) * (k + 1) + 1) * b.u + 100 * (k + 2)**3
    return 1 << n


def draw(rng, n, cuts):
    ops = []

    def wire():
        return rng.randrange(n + 2 + len(ops))

    def binary():
        for _ in range(rng.randrange(5)):
            ops.append((rng.choice(["AND", "OR"]), wire(), wire()))

    binary()
    for _ in range(cuts):
        ops.append(("NOT", wire() if not ops or rng.randrange(2) else n + 1 + len(ops)))
        binary()
    ops.append(("OR", n + 1 + len(ops), wire()))
    return ops


if __name__ == "__main__":
    rng = Random(7123)
    runs = points = 0
    for k in range(6):
        # Disjoint input positions realize every pair of k-bit transcripts.
        if k:
            points += test(2*k, [("NOT", 2+i) for i in range(k)],
                           [("NOT", 2+k+i) for i in range(k)], k)
            runs += 1
        for j in range(60):
            first = draw(rng, 5, k)
            second = first if j == 0 else draw(rng, 5, j % (k+1))
            points += test(5, first, second, k)
            runs += 1
    print(f"Cube checks passed for {runs} pairs and {points} inputs with multiplicity")
