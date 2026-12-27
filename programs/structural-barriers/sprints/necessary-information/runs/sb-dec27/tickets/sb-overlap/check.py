"""Exact finite tests for the order constraint. Run with Python 3.10 or later."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product

PAIRS = range(4)  # high bit is a, low bit is b
BITS = range(2)
ORDERS = (2, 1)  # masks of the first coordinate chosen, a or b
UNIT = (1, 2)
SCORE = (F(3), F(-3, 4))


def answers(s, w):
    u, v = (s >> 1) ^ w, s & 1
    return (u, u ^ v, v ^ w)


def mass(s, w):
    return 2 ** (3 - sum(answers(s, w)))


def geometry():
    base = fixed = informed = score = 0
    for s, w in product(PAIRS, BITS):
        d = sum(answers(s, w))
        assert mass(s, w) == ((8, 1) if not s else (2, 4))[w]
        # Changing c toggles w and the high bit of s.
        assert sum(answers(s ^ 2, w ^ 1)) != d
        changing = {b for b in (1, 2, 3) if sum(answers(s ^ b, w)) != d}
        assert changing == ({1, 2, 3} if s == 0 else {s})
        p = F(mass(s, w), 27)
        base += p * (2 + (s == 0))
        fixed += p * (s == 1)
        informed += p * min(s == (3 ^ first) for first in ORDERS)
        score += p * SCORE[w] * (s == 1)
    assert (base, fixed, informed, score) == (F(7, 3), F(2, 9), 0, F(1, 9))
    assert F(2, 3) * base == F(14, 9)
    assert F(2, 3) * (base + score / 3) == F(128, 81)
    assert F(2, 3) * (base + fixed) == F(46, 27)
    print("triple: base blocks, fixed, informed, signed", base, fixed, informed, score)


def single_even():
    # (a, a xor b, c). The tie can be chosen using b alone.
    cost = 0
    for u, v, w in product(BITS, repeat=3):
        d = u + (u ^ v) + w
        change_a = d != (1 - u) + ((1 - u) ^ v) + w
        assert change_a == (v == 0)
        assert d != u + (u ^ (1 - v)) + w
        assert d != u + (u ^ v) + (1 - w)
        cost += F(2 ** (3 - d), 27) * (2 + change_a)
    assert cost * F(2, 3) == F(46, 27)
    print("one even column: blocks, coefficient", cost, cost * F(2, 3))


def pilot(d):
    delta = F(1, 1 + 3**d)
    return [delta**x.bit_count() * (1 - delta)**(2 - x.bit_count()) for x in PAIRS]


def identity(d):
    # Condition on a pilot mode o, the exceptional location j, and w.
    # Check both sides after multiplying by the common normalizer.
    r = pilot(d)
    for o, j, w, e in product(PAIRS, PAIRS, BITS, UNIT):
        q = [r[x ^ o] * mass(x ^ j, w) for x in PAIRS]
        assert sum(q) >= 1
        lhs = r[0] * (q[o ^ e] - q[o ^ 1])
        rhs = r[1] * SCORE[w] * q[o] * (int((o ^ j) == e) - int((o ^ j) == 1))
        assert lhs == rhs


def coupling(d):
    # In coordinates relative to the mode, j is the exceptional location.
    # The weights below allow opposite signed effects for the two values of w.
    r = pilot(d)
    delta = r[1] + r[3]
    by_order = defaultdict(F)
    by_error = defaultdict(F)
    wrong = signed = 0
    for first, j, w in product(ORDERS, PAIRS, BITS):
        t = (2, 0, 4, 2)[j] if first == 2 else (2, 4, 0, 2)[j]
        scale = F(t, 108) if w else F(2 + t, 216)
        for x in PAIRS:
            s = x ^ j
            p = scale * r[x] * mass(s, w)
            by_order[first, x] += p
            by_error[s, w] += p
            if s == (first ^ 3):
                wrong += p
                signed += p * SCORE[w]
    for first, x in product(ORDERS, PAIRS):
        assert by_order[first, x] == r[x] / 2
    for s, w in product(PAIRS, BITS):
        assert by_error[s, w] == F(mass(s, w), 27)
    assert wrong == (1 + 10 * delta) / 27
    assert signed == F(1, 9)
    print("depth, pilot error, wrong, signed", d, delta, wrong, signed)


if __name__ == "__main__":
    geometry()
    single_even()
    for depth in (1, 2, 4, 8, 14):
        identity(depth)
        coupling(depth)
