"""Small complete cubes for the positive padding interface and actual NOT word."""
from collections import Counter


class Circuit:
    def __init__(self, dim):
        self.all = (1 << (1 << dim)) - 1
        self.prices = Counter()
        self.word = []

    def meet(self, a, b):
        self.prices["AND"] += 1
        return a & b

    def join(self, a, b):
        self.prices["OR"] += 1
        return a | b

    def flip(self, a):
        self.prices["NOT"] += 1
        self.word.append(a)
        return self.all ^ a

    def count(self, xs):
        c = [self.all]
        for x in xs:
            c = [self.all] + [self.join(y, self.meet(x, z)) for y, z in zip(c[1:] + [0], c)]
        return c

    def cut(self, counts, value):
        if value < 0:
            return self.all
        return counts[value] if value < len(counts) else 0


def select(c, inputs, bonus, b, g):
    expanded = inputs + c.count(bonus)[1:]
    n = len(expanded)
    p = c.count(expanded)
    # A toy monotone target, with a middle circuit that may be wrong off band.
    want = c.join(c.meet(inputs[0], inputs[1]), c.meet(inputs[2], inputs[3]))

    def middle(pad):
        wt = c.count(expanded + pad)
        return c.join(c.cut(wt, n + g), c.meet(want, c.cut(wt, n)))

    q = p[b::b]
    k = (n // b).bit_length()
    limit = 1 << k
    outputs = []
    for power in reversed(range(k)):
        place = 1 << power
        z = c.cut(c.count(q + outputs), limit - place)
        outputs.extend([c.flip(z)] * place)
    o = c.count(outputs)
    pad = [c.cut(o, limit - 1 - (n - j) // b) for j in range(1, n + 1)]
    result = c.cut(c.count(q + [middle(pad)] + outputs), limit)
    assert result == want
    assert c.prices["NOT"] == k
    for x in range(1 << len(inputs)):
        w = x.bit_count() + sum((j >> x) & 1 for j in bonus)
        actual = sum(((z >> x) & 1) << i for i, z in enumerate(reversed(c.word)))
        assert actual == w // b
        assert sum((z >> x) & 1 for z in pad) == n - b * actual
    # Independent interval choices including unaligned starts and padded labels.
    checks = 0
    for l in range(limit):
        vote = middle([c.all] * max(n - b * l, 0) + [0] * min(n, b * l))
        for r in range(l, limit):
            if (r - l + 1) * b > g:
                # A raw multiple in the expanded interval has a projected hit.
                j = (b * l // g + 1) * g
                assert b * l < j <= b * (r + 1) - 1
                assert l < j // b <= r or l < (j + b - 1) // b <= r
            else:
                lo, hi = c.cut(p, b * l), c.cut(p, b * (r + 1))
                guard = c.join(hi, c.meet(lo, vote))
                assert want & lo & ~guard == 0
                assert ~want & ~hi & guard == 0
            checks += 1
    assert c.prices["NOT"] == k
    return checks


def run():
    cases = intervals = 0
    costs = Counter()
    for dim in range(4, 9):
        x = [sum(1 << j for j in range(1 << dim) if j >> i & 1) for i in range(dim)]
        for g in range(1, 7):
            for b in range(1, g + 1):
                for kind in range(5):
                    c = Circuit(dim)
                    bonus = [[], x, x[::2], [c.all] * 3, [c.meet(x[2], x[3])] * dim][kind]
                    intervals += select(c, x, bonus, b, g)
                    cases += 1 << dim
                    costs.update(c.prices)
    print("raw cases, interval checks, gate calls", cases, intervals, dict(costs))


if __name__ == "__main__":
    run()
