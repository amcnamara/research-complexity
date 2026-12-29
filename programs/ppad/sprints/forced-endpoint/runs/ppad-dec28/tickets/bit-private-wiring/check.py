"""Structural checks of the private-wiring construction. Use Python 3.12 or newer."""
from itertools import product
from collections import Counter
from prefix import length


def bit(x, i):
    return x >> i & 1


def record(indices, table):
    assert len(set(indices)) == len(indices) <= 2 and 2 ** len(indices) == len(table)
    return tuple(indices), tuple(map(int, table))


ZERO, ONE = record((), "0"), record((), "1")


def unary(i, table="01"):
    return record((i,), table)


def binary(i, j, table):
    return record((i, j), table)


def value(rec, a):
    names, table = rec
    u = 0
    for j in names:
        u = 2 * u + bit(a, j)
    return table[u]


def evaluate(records, a):
    return sum(value(rec, a) << i for i, rec in enumerate(records))


def encode(records):
    m = len(records)
    width = m.bit_length()
    out = []
    for names, table in records:
        assert all(0 <= i < m for i in names)
        out.append(format(len(names), "02b"))
        for i in names + (-1,) * (2 - len(names)):
            out.append(format(i + 1, f"0{width}b"))
        out.extend(map(str, table))
        out.append("0" * (4 - len(table)))
    return "".join(out)


def decode(bits, m):
    width = m.bit_length()
    assert len(bits) == m * (6 + 2 * width)
    start = 0

    def take(n):
        nonlocal start
        start += n
        return bits[start-n:start]

    out = []
    for _ in range(m):
        arity = int(take(2), 2)
        names = tuple(int(take(width), 2) - 1 for _ in range(2))
        table = take(4)
        assert arity <= 2 and all(0 <= i < m for i in names[:arity])
        assert all(i == -1 for i in names[arity:]) and "1" not in table[2**arity:]
        out.append(record(names[:arity], table[:2**arity]))
    return out


class Layout:
    def __init__(self, p, n, pad=0):
        self.p, self.n, self.L = p, n, 2*p + 1
        self.count = 1 << self.L
        self.clock = list(range(self.count, self.count + self.L))
        self.colour_mask = sum(1 << (2*j) for j in range(1, p+1, 2))
        self.base = self.count + self.L
        self.m = self.base + 4*n + pad
        self.slots = [(self.base + 2*k, self.base + 2*k+1) for k in range(2*n)]

    def name(self, mask):
        # Public bijection. The first coordinate is the required colour.
        assert 0 <= mask < self.count
        return mask ^ self.colour_mask

    def control(self, step, succ):
        # step is a subset mask, bit i-1 representing time i.
        if not step:
            return ZERO
        t = self.clock
        if step.bit_count() == 1:
            i = step.bit_length()
            if succ:
                return unary(t[0], "10") if i == 1 else binary(t[i-2], t[i-1], "0010")
            if i == self.L:
                return ZERO
            if i == self.L - 1:
                return unary(t[-1])
            return binary(t[i], t[i+1], "0010")
        first = step & -step
        rest = step ^ first
        if succ:
            if first == 1:
                return binary(t[0], self.name(rest >> 1), "1101")
            return binary(self.name(first >> 1), self.name(rest >> 1), "0111")
        return binary(self.name((first << 1) % self.count),
                      self.name((rest << 1) % self.count), "0111")

    def make(self, words, succ):
        assert len(words) == self.p and all(0 <= w < 2**self.n for w in words)
        out = [ZERO] * self.m
        for mask in range(self.count):
            out[self.name(mask)] = self.control(mask, succ)
        t = self.clock
        if succ:
            out[t[0]], out[t[1]] = ONE, unary(t[0])
            for i in range(2, self.L):
                out[t[i]] = binary(t[i-1], t[i-2], "0001")
        else:
            for i in range(self.L - 1):
                out[t[i]] = unary(t[i+1])
        for k, (z, w) in enumerate(self.slots):
            i, literal = divmod(k, 2)
            same = sum((bit(a, i) == literal) << (2*j) for j, a in enumerate(words))
            other = sum((bit(a, i) != literal) << (2*j+1) for j, a in enumerate(words))
            out[z] = binary(self.name(other), w, "0001")
            out[w] = binary(self.name(same if succ else same << 2), z, "0010")
        raw = encode(out)
        decoded = decode(raw, self.m)
        assert decoded == out
        return decoded

    def canonical(self, time, word=None):
        if not time:
            return 0
        ans = sum(1 << i for i in self.clock[:time])
        ans += sum(bit(mask, time-1) << self.name(mask) for mask in range(self.count))
        if word is not None:
            for i in range(self.n):
                ans |= 1 << self.slots[2*i + bit(word, i)][1]
        return ans

    def predicted(self, x, y):
        edges = {(0, self.canonical(1))}
        for j, a in enumerate(x):
            if a == y[j]:
                d = self.canonical(2*j + 2, a)
                edges.update([(self.canonical(2*j + 1), d), (d, self.canonical(2*j + 3))])
        return edges

    def controls(self, S, P):
        # Exhaust all clock tails, then verify that the subset records on both
        # sides depend only on clock or on strictly smaller subset records.
        t = self.clock
        assert all(set(M[i][0]) <= set(t) for M in (S, P) for i in t)
        assert all((not M[i][0] and M[i][1] == (0,))
                   for i in range(self.base + 4*self.n, self.m) for M in (S, P))
        for a in range(self.count):
            for M in (S, P):
                assert all(i in t or (i < self.count and self.name(i).bit_count() < a.bit_count())
                           for i in M[self.name(a)][0])

        def advance(M, word):
            return sum(value(M[i], word << self.count) << j for j, i in enumerate(t))

        actual = {(a, advance(S, a)) for a in range(self.count)
                  if advance(P, advance(S, a)) == a}
        assert actual == {(2**i-1, 2**(i+1)-1) for i in range(self.L)}
        for i in range(self.L):
            a, b = self.canonical(i), self.canonical(i+1)
            assert evaluate(S[:self.base], a) == b and evaluate(P[:self.base], b) == a
        assert evaluate(P, 0) == 0

    def by_slots(self, S, P):
        # All four candidate tail values per independent two-bit slot.
        edges = set()
        for i in range(self.L):
            a, b = self.canonical(i), self.canonical(i+1)
            absent = False
            for z, w in self.slots:
                for M in (S, P):
                    assert M[z][0][0] < self.count and M[z][0][1] == w
                    assert M[w][0][0] < self.count and M[w][0][1] == z
                choices = []
                for q in range(4):
                    src = a | q << z
                    dst = b | value(S[z], src) << z | value(S[w], src) << w
                    if q == value(P[z], dst) + 2 * value(P[w], dst):
                        choices.append((src, dst))
                assert len(choices) <= 1
                if choices:
                    a, b = choices[0]
                else:
                    absent = True
            if not absent:
                edges.add((a, b))
        return edges


def run(p, n, pad=0, brute=False):
    g = Layout(p, n, pad)
    S = {x: g.make(x, True) for x in product(range(2**n), repeat=p)}
    P = {y: g.make(y, False) for y in S}
    for side in (S, P):
        assert len(set(map(tuple, side.values()))) == 2**(n*p)
        assert len({tuple((len(names), table) for names, table in G) for G in side.values()}) == 1
        assert len({tuple(G[:g.base]) for G in side.values()}) == 1
    g.controls(next(iter(S.values())), next(iter(P.values())))
    kinds = Counter()
    for x, succ in S.items():
        for y, pred in P.items():
            assert evaluate(pred, 0) == 0
            assert evaluate(succ, 0) == g.canonical(1) != 0
            assert evaluate(pred, g.canonical(1)) == 0
            edges = g.by_slots(succ, pred)
            assert edges == g.predicted(x, y)
            if brute:
                all_edges = set()
                for a in range(2**g.m):
                    b = evaluate(succ, a)
                    if evaluate(pred, b) == a:
                        all_edges.add((a, b))
                assert edges == all_edges
            others = ({a for a, _ in edges} ^ {b for _, b in edges}) - {0}
            flags = [True] + [a == b for a, b in zip(x, y)] + [False]
            assert others == {g.canonical(2*i+1) for i in range(p+1) if flags[i] != flags[i+1]}
            colours = {a & 1 for a in others}
            k = length(x, y)
            if k is not None:
                assert others == {g.canonical(2*k+1)} and colours == {k % 2}
                kinds["prefix"] += 1
            elif len(colours) == 1:
                kinds["extra_same"] += 1
            else:
                kinds["mixed"] += 1
    print((p, n, pad), "width", g.m, "pairs", len(S)*len(P), dict(kinds),
          "raw tails" if brute else "factored", len(S)*len(P)*2**g.m if brute else "")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    run(1, 1, brute=True)
    run(2, 2, pad=2)
    run(3, 1)
    run(4, 1, pad=3)
