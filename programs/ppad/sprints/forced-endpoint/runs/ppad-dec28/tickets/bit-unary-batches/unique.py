"""Checks of the one-answer specialization, including individual printed flips."""
from itertools import product
from typing import NamedTuple
from checks import evaluate, kind, move


class Short(NamedTuple):
    sign: tuple
    beta: tuple
    gamma: tuple

    def live(self, z):
        return z % 2 == self.sign[z // 2]

    def targets(self):
        return tuple(z // 2 if self.live(z) else None
                     for z in (self.beta[b] for b in self.gamma))

    def records(self):
        n = len(self.sign)
        c, d, anchor = 0, 1, 2
        # One-based names starting at 2*n+4 in the unpermuted layout.
        r = range(3, 3 + 2*n)
        w = range(r.stop, r.stop + len(self.beta))
        zero = (None, 0)
        live_anchor = r[self.sign[0]]
        s = ([(live_anchor, 1), zero, (live_anchor, 0)] +
             [(d, int(self.live(z))) for z in range(2*n)] +
             [(r[a], 0) for a in self.beta])
        p = ([(anchor, 0), zero, zero] +
             [(w[self.gamma[z // 2]] if self.live(z) else d, 0) for z in range(2*n)] +
             [zero] * len(self.beta))
        assert c == 0 and len(s) == len(p) == 3 + 2*n + len(self.beta)
        return s, p


def check(x, full=False):
    s, p = x.records()
    assert evaluate(p, 0) == 0
    u = evaluate(s, 0)
    assert u & 1 == 1 and evaluate(p, u) == 0
    colour = kind(x.targets())
    assert colour is not None
    if full:
        tails = range(1 << len(s))
    else:
        # Only c and live r bits can vary at a tail, since d=0 is
        # forced at it and at its successor. Check the literal records.
        assert p[1] == s[1] == (None, 0)
        positions = [i for i, rec in enumerate(p) if rec not in ((None, 0), (1, 0))]
        assert len(positions) == len(x.sign) + 1
        tails = (sum(b << j for b, j in zip(bits, positions))
                 for bits in product(range(2), repeat=len(positions)))
    actual = set()
    for v in tails:
        z = evaluate(s, v)
        if evaluate(p, z) == v:
            actual.add((v, z))
    if colour:
        assert actual == {(0, u)}
    else:
        v = evaluate(s, u)
        assert actual == {(0, u), (u, v)} and v != 0 and v & 1 == 0
    return colour


def printed(x):
    # Conjugate by a fixed permutation, with padding. Give w_b one-based
    # name 4*n+b. Position 1 still carries the colour.
    s, p = x.records()
    n = len(x.sign)
    assert len(x.beta) == 2*n and n >= 4 and n.bit_count() == 1
    m = 6*n
    names = [*range(1, 4+2*n), *range(4*n, 6*n)]
    assert len(set(names)) == len(s) and names[0] == 1
    width = m.bit_length()
    blank = "0" * (width + 3)

    def table(rows):
        out = [blank] * m
        for k, (i, neg) in enumerate(rows):
            if i is None:
                assert neg == 0
            else:
                out[names[k] - 1] = "1" + format(names[i], f"0{width}b") + ("10" if neg else "01")
        return "".join(out)

    bits = table(s) + table(p)
    assert len(bits) == 2*m*(width+3)
    return bits


def parity(n):
    even = tuple(i for i in range(2*n) if i.bit_count() % 2 == 0)
    beta = [1] * (2*n)
    for i, b in enumerate(even):
        beta[b] = 2*((i+1) % n)
    x = Short((0,)*n, tuple(beta), even)
    assert check(x) == 0
    base = printed(x)
    positions = set()
    for i, b in enumerate(even):
        for k in range(n.bit_length()):
            y = x._replace(gamma=move(x.gamma, i, b ^ (1 << k)))
            after = printed(y)
            assert check(y) == 1
            diff = [j for j, (a, v) in enumerate(zip(base, after)) if a != v]
            assert len(diff) == 1
            positions.update(diff)
    assert len(positions) == n * n.bit_length()
    print(n, "core positions,", len(positions), "distinct sensitive bits in", len(base))


def census(n, k, full):
    counts = [0, 0, 0]
    for params in product(product(range(2), repeat=n),
                          product(range(2*n), repeat=k), product(range(k), repeat=n)):
        x = Short(*params)
        if kind(x.targets()) is None:
            counts[2] += 1
        else:
            counts[check(x, full)] += 1
    print((n, k), "blue, red, outside cycle pair", counts)


if __name__ == "__main__":
    census(1, 2, True)
    census(2, 2, True)
    census(2, 3, True)
    census(3, 3, False)
    parity(4)
    parity(8)
