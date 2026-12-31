"""Small exact replays of the adaptive prefix. No optimization over graphs."""
from fractions import Fraction as F
from itertools import combinations, product

B, PRIME, R = 3, 11, 3
calls = 0
weights = ()


class Signal:
    """The ordinary center values and one mixed reading, with the base implicit."""
    def __init__(self, centers, mixed):
        self.c = tuple(centers)
        self.v = mixed

    def __add__(self, b):
        return Signal((x + y for x, y in zip(self.c, b.c, strict=True)), self.v + b.v)

    def __sub__(self, b):
        return self + (-1) * b

    def __rmul__(self, k):
        return Signal((k * x for x in self.c), k * self.v)

    def pos(self):
        global calls
        calls += 1
        value = max(self.v, 0)
        # Each probe contributes its change relative to the tied base.
        change = sum(a * ((self.v if x > 0 else 0) - value)
                     for x, a in zip(self.c, weights, strict=True) if x)
        return Signal((max(x, 0) for x in self.c), value + change)

    def absolute(self):
        return 2 * self.pos() - self


def low(a, b):
    return a - (a - b).pos()


def read(z, unit, count, step=1, guard=None):
    digits = []
    for j in reversed(range(count)):
        diff = 2 * z - (2 * (1 << j) * step - 1) * unit
        # Transition interval of half-width 1/4 around the half-integer.
        bit = low(unit, (2 * diff + F(1, 2) * unit).pos())
        if guard is not None:
            guard = low(guard, (2 * diff.absolute() - F(1, 2) * unit).pos())
        digits.append(bit)
        z = z - (step << j) * bit
    return digits[::-1], z, guard


def powers(x, unit):
    v = sum(((1 << j) * t for j, t in enumerate(x)), 0 * unit)
    out = []
    for _ in range(R - 1):
        z = sum(((1 << j) * low(v, PRIME * t) for j, t in enumerate(x)), 0 * unit)
        _, v, _ = read(z, unit, B, PRIME)
        bits, _, _ = read(v, unit, B + 1)
        out.extend(bits)
    return out


def graph(alpha, beta, selector, price):
    global calls
    calls = 0
    unit = beta.pos()
    x, _, g = read(alpha, unit, B, guard=unit)
    bits = x + powers(x, unit)
    l = selector.pos()
    t = low(l, g)
    y = [low(l, low(g, bit)) for bit in bits]
    error = ((-1) * t).pos() + (t - l).pos()
    for bit in y:
        error = error + low(bit.absolute(), (bit - t).absolute())
    for a, b in zip(y[B:], powers(y[:B], t), strict=True):
        error = error + (a - b).absolute()
    left, right = (price - error).pos(), ((-1)*price - error).pos()
    return t, y, error, left, right


def plain(z):
    return Signal([], z)


def word(x):
    return [((x >> j) & 1) for j in range(B)] + [
        ((pow(x, r, PRIME) >> j) & 1) for r in range(2, R+1) for j in range(B+1)]


def test():
    global weights
    raw = mixed = bad = balanced = 0
    for a, b, l, v in product(range(-9, 75), (-1, 0, 1, 2), (-1, 1, 4), (-2, 3)):
        _, _, e, left, right = graph(plain(F(a, 8)), plain(b), plain(l), plain(v))
        assert e.v == 0 and left.v - right.v == v
        raw += 1
    total = calls
    # Small signed lists and perturbations. The last two include close cancellations.
    for codes in combinations(range(1 << B), R):
        for weights in [*product((-1, 0, F(1, 2), 1), repeat=R),
                        (10**15, 1, -10**15), (1, F(1, 10**18), F(-1, 10**18))]:
            sigma = sum(weights)
            inputs = (Signal([x + t for x, t in zip(codes, (F(1, 9), 0, F(-1, 9)))], 0),
                      Signal([1]*R, 0), Signal([0]*R, 1))
            t, y, e, _, _ = graph(*inputs, Signal([0]*R, 0))
            assert calls == total and t.v == sigma
            expected = [sum(a * word(x)[j] for a, x in zip(weights, codes))
                        for j in range(len(y))]
            assert [z.v for z in y] == expected
            assert all(c == 0 for z in [t, *y, e] for c in z.c)
            valid = 0 <= sigma <= 1 and sum(a != 0 for a in weights) <= 1
            assert e.v >= 0 and (e.v == 0) == valid
            mixed += 1
            if not valid:
                bad += 1
                balanced += sigma == 0
                v = F(e.v, 3)
                _, _, e2, left, right = graph(*inputs, Signal([0]*R, -v))
                assert e2.v == e.v and left.v == right.v == 0
    print("parent, signed, detected, detected with zero total, gates",
          raw, mixed, bad, balanced, total)


if __name__ == "__main__":
    test()
