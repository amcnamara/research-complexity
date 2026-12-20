"""Exact modular controls for the grouped shift argument."""
from fractions import Fraction as F
from itertools import product
from math import prod
from functools import cache

patterns = [(0, 0, 1, 1, 2), (0, 1, 0, 2, 1), (2, 1, 0, 1, 0)]
pi = tuple((-1)**t.bit_count() for t in range(8))
zero = (0,)*8
steps = [tuple(int(k == t) for k in range(8)) for t in range(8)]
shifts = (zero, pi, *steps)
labels = range(3)
queries = range(5)


def bit(t, k):
    return (t >> (k % 3)) & 1


def stat(j, c, t):
    a, b, d = (bit(t, j+k) for k in range(3))
    return ((1+c)*a + 3*b + (3-j)*b*d + 5*d*a + c + j) % 7


def change(w, i, t):
    return w[:i]+(t,)+w[i+1:]


def energy(j, w):
    return sum(bit(t, j)*bit(w[(i+1)%5], j+2) for i, t in enumerate(w))


def state(j, w):
    return sum(stat(j, c, t) for c, t in zip(patterns[j], w)) % 7


def gate(j, y):
    return int(y % 7 in (0, 2+j))


def mass(j, w):
    return (1 << energy(j, w))*gate(j, state(j, w))


@cache
def delta(j, c, g):
    return sum(a*(stat(j, c, t)-stat(j, c, 0)) for t, a in enumerate(g)) % 7


def shifted(j, c, g, w):
    return (1 << energy(j, w))*gate(j, state(j, w)-delta(j, c, g))


def correction(j, i, g, w):
    return F(2)**sum(a*(energy(j, change(w, i, 0))-energy(j, change(w, i, t)))
                     for t, a in enumerate(g) if a)


def virtual(i, g, w):
    return sum(shifted(j, row[i], g, w)*correction(j, i, g, w)
               for j, row in enumerate(patterns) if row[i] != 2)


def control():
    for j, c in product(labels, labels):
        assert delta(j, c, pi) == 0
    words = list(product(range(8), repeat=5))
    z = sum(mass(j, w) for w in words for j in labels)
    # Every component omits one distinct singleton type.
    omitted = sum(mass(j, w) for w in words for j, row in enumerate(patterns)
                  for i in queries if row[i] == 2)
    assert F(omitted, 5*z) == F(1, 5)
    transports = holes = samples = 0
    for w in words[::131]:
        p = F(prod(1 if pi[t] < 0 else 2 for t in w), 12**5)
        u = {(j, c, g): shifted(j, c, g, w)
             for j, c, g in product(labels, range(2), shifts)}
        total = sum(u.values())
        for i in queries:
            source = change(w, i, 0)
            v = virtual(i, zero, source)
            assert v == virtual(i, pi, source)
            for t, g in enumerate(steps):
                assert v == virtual(i, g, change(w, i, t))
                transports += 1
                holes += v == 0
            for g in shifts:
                est = sum(F(count, total)*correction(j, i, g, w)
                          for (j, c, h), count in u.items()
                          if total and h == g and patterns[j][i] == c)
                assert F(total, z)*est/p == virtual(i, g, w)/z/p
                samples += 1
    assert holes and transports > holes
    # A separate normalization at each virtual shift breaks transport.
    i, t = 0, 1
    z0 = sum(virtual(i, zero, w) for w in words)
    z1 = sum(virtual(i, steps[t], w) for w in words)
    assert z0 != z1
    src = next(w for w in words if w[i] == 0 and virtual(i, zero, w))
    dest = change(src, i, t)
    assert virtual(i, zero, src) == virtual(i, steps[t], dest)
    assert virtual(i, zero, src)/z0 != virtual(i, steps[t], dest)/z1
    print("transports, holes, sample identities", transports, holes, samples)
    print("shift masses in common units", z0, z1, "omission", F(omitted, 5*z))


if __name__ == "__main__":
    control()
