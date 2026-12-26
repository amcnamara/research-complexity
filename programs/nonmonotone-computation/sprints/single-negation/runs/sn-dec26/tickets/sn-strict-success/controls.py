"""Finite gate and probability checks for three.md. Run with Python 3.10+."""

from fractions import Fraction as F
from itertools import product


class Gates:
    """Free inputs and constants followed by paid binary AND/OR and unary NOT."""

    def __init__(self, n):
        self.n, self.zero, self.one = n, n, n + 1
        self.ops = []

    def gate(self, op, *args):
        i = self.n + 2 + len(self.ops)
        assert op in ("&", "|", "~") and len(args) == (1 if op == "~" else 2)
        assert all(0 <= j < i for j in args)
        self.ops.append((op, args))
        return i

    def meet(self, a, b):
        return self.gate("&", a, b)

    def join(self, a, b):
        return self.gate("|", a, b)

    def neg(self, a):
        return self.gate("~", a)

    def counts(self, wires):
        table = [self.one]
        for x in wires:
            old = table + [self.zero]
            table = [self.one] + [self.join(old[k], self.meet(x, old[k - 1]))
                                  for k in range(1, len(old))]
        return table

    def costs(self):
        return len(self.ops), sum(op == "~" for op, _ in self.ops)

    def run(self, data):
        assert len(data) == self.n
        w = [*data, 0, 1]
        guards = []
        for op, args in self.ops:
            a = w[args[0]]
            if op == "~":
                guards.append(a)
                w.append(1 - a)
            else:
                b = w[args[1]]
                w.append(a & b if op == "&" else a | b)
        return w[self.out], tuple(guards)


def product_cuts(d, blocks):
    """Raw triples are guard, frozen zero, frozen one. Unrestricted fan-out."""
    guards = list(range(0, 3 * blocks, 3))
    first = [d.join(i, i + 2) for i in guards]
    second = [d.meet(i, i + 1) for i in guards]
    v = d.counts(guards)
    u = d.counts(first + second)
    odd = [d.meet(v[k], u[k + 1]) for k in range(blocks + 1)]
    return [cut for pair in zip(v, odd) for cut in pair]


def exact():
    d = Gates(9)
    c = product_cuts(d, 3)
    p = c[4]
    np = d.neg(p)
    r = d.join(d.meet(np, c[2]), d.meet(p, c[6]))
    nr = d.neg(r)
    outputs = [d.meet(d.meet((np, p)[j // 2], (nr, r)[j % 2]), c[2 * j + 1])
               for j in range(4)]
    d.out = d.join(d.join(*outputs[:2]), d.join(*outputs[2:]))
    return d


def pair(keep, fill):
    d = Gates(6)
    c = product_cuts(d, 2)
    pattern = [0, fill, fill, fill, fill, 1]
    pattern[2 * keep - 1:2 * keep + 1] = [1, 0]
    l, j, t = [i for i in range(1, 6) if pattern[i] != pattern[i - 1]]
    d.out = d.join(c[t], d.meet(c[l], d.neg(c[j])))
    return d


def converse(j, force=True):
    d = Gates(10)
    p = 9
    a = (0, 3, 6)
    first = [d.join(i, i + 2) for i in a]
    second = [d.meet(i, i + 1) for i in a]
    q = d.join(second[0], d.join(*second[1:]))

    def count(xs):
        return d.counts([d.meet(p, xs[0])] * 2 + list(xs[1:]))

    e = count(a)[j]
    if force:
        e = d.join(e, d.meet(a[0], d.meet(*a[1:])))
    b = count(first) + [d.zero]
    d.out = d.join(q, d.join(b[j + 2], d.meet(b[j - 1], d.neg(e))))
    return d


def check_votes():
    source = exact()
    pairs = [pair(i, b) for i in (1, 2) for b in range(2)]
    rows = [converse(j) for j in (1, 2, 3)]
    assert source.costs()[1] == 2 and source.costs()[0] <= 86
    assert all(d.costs()[1] == 1 and d.costs()[0] <= 80 for d in pairs + rows)
    points = 0
    gaps = (F(1, 2), F(1, 17), F(1, 2**80 + 1))
    for data in product(range(2), repeat=9):
        # The frozen cofactors are even allowed to be out of order here.
        x, y, z = [data[i + 2 - data[i]] for i in (0, 3, 6)]
        target = x | y | z
        assert source.run(data)[0] == target
        alt = F(sum(d.run(data[3:])[0] for d in pairs), 4)
        assert alt >= F(3, 4) if y | z else alt <= F(1, 4)
        votes = [sum(d.run((*data, p))[0] for d in rows) for p in range(2)]
        for p, n in enumerate(votes):
            if x:
                assert n >= 1 + 2 * p
            if y | z:
                assert n >= 2
            if not target:
                assert n == (2 * p if all(data[::3]) else 1)
        for gap in gaps:
            mix = 8 * gap / (9 + 8 * gap)
            lo, hi = ((F(1, 2) + gap, 1) if x else (0, F(1, 2) - gap))
            # Success is affine in this probability, so check both extremes.
            for prob in (lo, hi):
                main = F((1 - prob) * votes[0] + prob * votes[1], 3)
                acc = (1 - mix) * main + mix * alt
                good = acc if target else 1 - acc
                assert good >= F(2, 3) + 2 * gap / (27 + 24 * gap), (data, gap, prob, good)
                points += 1
    print("physical gates, NOTs", source.costs(), pairs[0].costs(), rows[0].costs())
    print("512 exact cases, 1024 conditional counts,", points, "mixture bounds")
    bad = [converse(j, force=False) for j in (1, 2, 3)]
    data = (1, 0, 1) * 3
    fpr = sum(F(2 - p, 3) * d.run((*data, p))[0] for p in (0, 1) for d in bad) / 3
    assert fpr == F(4, 9)
    print("omitting the all-high correction gives false positive probability", fpr)


def check_slice():
    # Three two-bit ANDs with guard a on the first raw input of a block.
    # Try each block order and every possible sequence of bad extensions.
    from itertools import permutations
    words = tuple(product(range(2), repeat=2))
    rows = [converse(j) for j in (1, 2, 3)]
    pairs = [pair(i, b) for i in (1, 2) for b in range(2)]
    for gap in (F(1, 2), F(1, 97), F(1, 2**80 + 1)):
        mix = 8 * gap / (9 + 8 * gap)
        # One positive law with winner probability 1/2+gap and loser
        # probability 1/2-gap, using AND and both constants.
        law = [(r, p, (1 - mix) * w / 3) for p, w in
               ((0, F(1, 2) - gap), (1, F(1, 2) - gap), (2, 2 * gap))
               for r in rows if w] + [(r, None, mix / 4) for r in pairs]
        assert sum(w for _, _, w in law) == 1
        stats = {}
        for pt in product(words, repeat=3):
            data = tuple(i for a, b in pt for i in (a, b, 0))
            u, v = F(0), F(0)
            for d, p, w in law:
                x = int(all(pt[0])) if p == 2 else p
                ans, (guard,) = d.run(data[3:] if x is None else (*data, x))
                u += w * guard
                v += w * ans
            stats[pt] = u, v
            assert (v if any(map(all, pt)) else 1 - v) >= F(2, 3) + 2 * gap / (27 + 24 * gap)
        eps = 2 * gap / (27 + 24 * gap)

        def visit(point, order):
            assert order and not any(map(all, point))
            base = stats[point][0]
            threshold = base + F(2, 3)
            assert 0 <= threshold <= 2
            lines = {}
            for word in words:
                now = list(point)
                now[order[0]] = word
                lines[word] = tuple(now)
            lost = [a for a in words if not all(a) and stats[lines[a]][0] > base + F(1, 3)]
            if lost:
                return sum(visit(lines[a], order[1:]) for a in lost)
            for word, now in lines.items():
                u, v = stats[now]
                pr = (2 - threshold + u + v) / 4
                assert (pr if all(word) else 1 - pr) >= F(1, 2) + eps / 4
            return 1

        count = sum(visit(((0, 0),) * 3, order) for order in permutations(range(3)))
        print("slice recovery at", gap, "on", count, "terminal restrictions")


if __name__ == "__main__":
    check_votes()
    check_slice()
