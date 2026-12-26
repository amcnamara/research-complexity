"""Finite gate-level controls on the exact one-NOT sources and rewrites."""
from itertools import combinations
from math import comb


class DAG:
    """Binary gates. Inputs first, then two free constants, then charged gates."""

    def __init__(self, n):
        self.n = n
        self.zero, self.one = n, n + 1
        self.gates = []

    def gate(self, op, x, y):
        idx = self.n + 2 + len(self.gates)
        assert x < idx and y < idx
        self.gates.append((op, x, y))
        return idx

    def join(self, op, *xs):
        x, *rest = xs
        for y in rest:
            x = self.gate(op, x, y)
        return x

    def thresholds(self, inputs):
        state = [self.one] + [self.zero] * len(inputs)
        for length, bit in enumerate(inputs, 1):
            for j in range(length, 0, -1):
                state[j] = self.gate("|", state[j], self.gate("&", bit, state[j-1]))
        return state

    def evaluate(self, root, pin=None):
        n = self.n
        full = (1 << (1 << n)) - 1
        values = [(full // ((1 << (1 << i)) + 1)) << (1 << i) for i in range(n)]
        values.extend((0, full))
        for op, x, y in self.gates:
            a, b = values[x], values[y]
            if pin and pin[0] == len(values):
                a = full if pin[1] else 0
            if op == "!":
                values.append(full ^ a)
            elif op == "&":
                values.append(a & b)
            else:
                assert op == "|"
                values.append(a | b)
        return values[root]

    def copy(self, source, root, branch, fixed):
        wires = [fixed.get(i, i) for i in range(self.n)] + [self.zero, self.one]
        for op, x, y in source.gates:
            out = branch if op == "!" else self.gate(op, wires[x], wires[y])
            wires.append(out)
        return wires[root]


def blocks(sizes, start):
    result = []
    for k in sizes:
        result.append(list(range(start, start + k)))
        start += k
    return result


def masks(bank):
    return [subset for block in bank for subset in combinations(block, len(block)//2 + 1)]


def instance(sizes, split):
    data = sum(sizes)
    n = data + 1 if split else 2 * data
    left = blocks(sizes, 0)
    right = left if split else blocks(sizes, data)
    a = sum(k//2 + 1 for k in sizes)
    d = data - a
    src, dst = DAG(n), DAG(n)
    zero, one = src.zero, src.one
    join = src.join
    votes = lambda side: [src.thresholds(block)[len(block)//2 + 1] for block in side]
    lx = votes(left)
    rx = lx if split else votes(right)
    c, j = join("&", *lx), join("|", *rx)
    g = join("|", c, join("&", data, j)) if split else join("&", c, j)
    q = src.gate("!", g, g)
    e = src.thresholds(range(data if split else n))
    if split:
        fixed = join("|", e[a+1], join("&", data, e[d+1]))
        first = join("&", q, e[a])
        second = join("&", q, join("&", data, e[d]))
    else:
        fixed = e[data+1]
        first = join("&", q, join("&", e[data], 0))
        second = join("&", q, join("&", e[data], 1))
    root = join("|", fixed, first, second)
    s = len(src.gates)
    tables = sum(k*(k+1) for k in sizes)
    if split:
        assert s == tables + 2*len(sizes) + data*(data+1) + 8
    else:
        assert s == 2*tables + 2*len(sizes) - 1 + n*(n+1) + 7

    def frozen(bit, positions, constant, selector):
        fixed = dict.fromkeys(positions, constant)
        if split:
            fixed[data] = selector
        return dst.copy(src, root, bit, fixed)

    neg = [frozen(one, sub, zero, zero) for sub in masks(left)]
    pos = [frozen(zero, sub, one, one) for sub in masks(right)]
    high = dst.join("&", frozen(one, [], one, one), *pos)
    if split:
        low = dst.join("|", frozen(zero, [], zero, zero), *neg)
        result = dst.join("|", low, dst.join("&", data, high))
    else:
        result = dst.join("|", high, *neg)
    count = sum(comb(k, k//2) for k in sizes)
    assert len(dst.gates) == (2*(count+1)*s if split else (2*count+1)*s-1)
    assert all(op != "!" for op, _, _ in dst.gates)
    expected = src.evaluate(root)
    assert dst.evaluate(result) == expected
    drops = [(src.evaluate(root, (arm, val)) ^ expected).bit_count()
             for arm in (first, second) for val in (0, 1)]
    assert min(drops) > 0

    def word_mask(xs):
        return sum(1 << i for i in xs)

    def verify():
        xmask = (1 << data) - 1
        touched = 0
        def passes(word, group):
            return (word & word_mask(group)).bit_count() > len(group)//2
        for word in range(1 << n):
            cval = all(passes(word, xs) for xs in left)
            jval = any(passes(word, xs) for xs in right)
            if split:
                high_face = word >> data
                layer = d if high_face else a
                weight = (word & xmask).bit_count()
                wanted = weight > layer or (weight == layer and
                                            not (jval if high_face else cval))
            else:
                weight = word.bit_count()
                wanted = weight > data or (weight == data and (word & 3) != 0
                                            and not (cval and jval))
            assert (expected >> word) & 1 == wanted
        for i in range(n):
            step = 1 << i
            low_face = ((1 << (1 << n)) - 1) // ((1 << step) + 1)
            lo, hi = expected & low_face, (expected >> step) & low_face
            assert lo & ~hi == 0 and lo != hi
            touched += 1
        assert touched == n
    verify()
    print("split" if split else "banks", sizes, n, s, len(dst.gates), drops, flush=True)


if __name__ == "__main__":
    assert __debug__
    for test in ((3, 3), (3, 5, 3), (5, 5, 5)):
        instance(test, True)
    for test in ((3, 3), (3, 5)):
        instance(test, False)
