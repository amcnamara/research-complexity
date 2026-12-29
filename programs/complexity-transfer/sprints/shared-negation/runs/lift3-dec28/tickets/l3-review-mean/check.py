"""Finite checks of the one-list comparison and joint binary circuit.

Each wire holds a truth table over all raw inputs. Only gate constructors
perform Boolean operations for the simulated circuit. Reference tables
and choice of the nonuniform thresholds are computed separately.
"""
from functools import cache
from itertools import combinations_with_replacement


class Circuit:
    def __init__(self, p, b):
        self.p, self.b = p, b
        self.binary = self.nots = 0
        self.cube = range(1 << p)
        self.one = (1 << len(self.cube)) - 1
        self.raw = [self.table(lambda z: (z >> i) & 1) for i in range(p)]
        # All thresholds of the raw count drive the same rank selector.
        weights = self.thresholds(self.raw)
        flags = [self.one]
        span = 1 << (p // b).bit_length()
        while span > 1:
            span //= 2
            right = self.join(self.both(f, self.at(weights, (2*j+1)*span*b))
                              for j, f in enumerate(flags))
            left = self.invert(right)
            flags = [self.both(f, bit) for f in flags for bit in (left, right)]
        self.flags = flags[:p // b + 1]
        for j, flag in enumerate(flags):
            assert flag == self.table(lambda z: z.bit_count() // b == j)

    def table(self, predicate):
        return sum(1 << z for z in self.cube if predicate(z))

    def both(self, a, b):
        self.binary += 1
        return a & b

    def either(self, a, b):
        self.binary += 1
        return a | b

    def invert(self, a):
        self.nots += 1
        return self.one ^ a

    def join(self, wires):
        out = 0
        for w in wires:
            out = self.either(out, w)
        return out

    def thresholds(self, wires):
        row = [self.one]
        for bit in wires:
            row = [self.one] + [self.either(hi, self.both(bit, lo))
                                for hi, lo in zip(row[1:] + [0], row)]
        return row

    @staticmethod
    def at(row, i):
        return row[i] if i < len(row) else 0

    def select(self, row, cuts):
        assert len(cuts) == len(self.flags)
        return self.join(self.both(flag, self.at(row, cut))
                         for flag, cut in zip(self.flags, cuts))

    def answer(self, support, truth):
        # Use full signed minterms, including all the negative literals.
        # Simulate them by recursive calls with one more cleared position.
        @cache
        def solve(deleted):
            depth = self.b - len(deleted)
            raw = [0 if i in deleted else w for i, w in enumerate(self.raw)]
            row = self.thresholds(raw)
            bases = [j * self.b for j in range(len(self.flags))]
            lo = self.select(row, bases)
            if not depth:
                return lo
            hi = self.select(row, [a + depth for a in bases])
            neg = {i: (self.one if i in deleted else solve(deleted | {i}))
                   for i in support}
            terms = []
            for word in truth:
                term = self.one
                for j, i in enumerate(support):
                    term = self.both(term, raw[i] if word >> j & 1 else neg[i])
                terms.append(term)
            return self.either(hi, self.both(lo, self.join(terms)))

        out = solve(frozenset())
        assert out == self.table(lambda z: sum(((z >> i) & 1) << j
                                               for j, i in enumerate(support)) in truth)
        return out

    def residual(self, tests, pos, neg):
        count = self.thresholds(tests)
        totals = {z: sum((t >> z) & 1 for t in tests) for z in self.cube}
        cuts = [min((totals[x] for x in pos if x.bit_count() // self.b == j),
                    default=len(tests)+1) for j in range(len(self.flags))]
        out = self.select(count, cuts)
        assert all(out >> x & 1 for x in pos)
        assert all(not (out >> y & 1) for y in neg)
        return out


def monotone():
    for mask in range(256):
        truth = {x for x in range(8) if mask >> x & 1}
        if all(x | (1 << i) in truth for x in truth for i in range(3)):
            yield truth


def local_tests():
    circuits = 0
    for b in range(1, 7):
        c = Circuit(5, b)
        for truth in monotone():
            c.answer((0, 2, 4), truth)
            circuits += 1
        assert c.nots == (5 // b).bit_length()
    print('local predicates across widths, full input evaluations:', circuits, 32*circuits)


def threshold_tests():
    cases = empty_left = empty_right = 0
    for b in range(1, 5):
        c = Circuit(3, b)
        tests = []
        for truth in monotone():
            terms = []
            for x in truth:
                term = c.one
                for i, bit in enumerate(c.raw):
                    if x >> i & 1:
                        term = c.both(term, bit)
                terms.append(term)
            tests.append(c.join(terms))
        assert len(set(tests)) == 20
        # Scale all scores by two to stay integral for a two-test list.
        for f, g in combinations_with_replacement(tests, 2):
            score = {z: (3+2*b)*((f >> z & 1) + (g >> z & 1)) - 2*z.bit_count()
                     for z in c.cube}
            for level in set(score.values()) | {min(score.values())-1}:
                pos = {z for z, s in score.items() if s >= level + 2*b}
                neg = {z for z, s in score.items() if s <= level}
                c.residual([f, g], pos, neg)
                cases += 1
                empty_left += not pos
                empty_right += not neg
        assert c.nots == (3 // b).bit_length()
    assert empty_left and empty_right
    print('list comparisons, empty positives, empty negatives:', cases, empty_left, empty_right)


def exact_margin():
    # Synthetic closure pair. The two allowed tests here are bit 0 and bit 1.
    # At W=4 their uniform list attains exactly W, with weight offset -1.
    c = Circuit(6, 2)
    pos = {z for z in c.cube if z.bit_count() == 3 and (z & 3).bit_count() == 1}
    neg = {z for z in c.cube if z.bit_count() == 2 and not z & 3}
    tests = c.raw[:2]
    payoff = lambda f, x, y: 10*((f >> x & 1)-(f >> y & 1))+y.bit_count()-x.bit_count()
    for f in tests:
        assert min(payoff(f, x, y) for x in pos for y in neg) == -1
    assert all(sum(payoff(f, x, y) for f in tests) == 8 for x in pos for y in neg)
    # All three decision components share the same rank flags.
    low, high = [c.answer(range(6), {z for z in c.cube if z.bit_count() >= t})
                 for t in (2, 4)]
    answer = c.either(high, c.both(low, c.residual(tests, pos, neg)))
    up = {z for z in c.cube if any(z & x == x for x in pos)}
    down = {z for z in c.cube if any(z | y == y for y in neg)}
    assert all(answer >> z & 1 for z in up)
    assert not any(answer >> z & 1 for z in down)
    assert c.nots == 2
    print('full toy closure signs, binary gates, NOTs:', len(up), len(down), c.binary, c.nots)

    # Each point pair passes for this three-test library. The uniform law
    # on the positive examples violates the required distributional margin.
    pos3, y = [1 << j | 24 for j in range(3)], 24
    assert all(max(payoff(f, x, y) for f in c.raw[:3]) >= 4 for x in pos3)
    assert max(sum(payoff(f, x, y) for x in pos3) for f in c.raw[:3]) == 7 < 3*4


if __name__ == '__main__':
    local_tests()
    threshold_tests()
    exact_margin()
