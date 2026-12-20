"""Two-bit zero-wire selected protocol. Fractions for masses, floating entropies."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2, fsum


def entropy(law, fields):
    weights = defaultdict(F)
    for row, prob in law:
        weights[tuple(row[j] for j in fields)] += prob
    return -fsum(float(x)*log2(x) for x in weights.values() if x)


def info(law, a, b, c=""):
    return (entropy(law, a+c)+entropy(law, b+c)
            - entropy(law, c)-entropy(law, a+b+c))


def h(p):
    return -fsum(float(x)*log2(x) for x in (p, 1-p) if x)


def close(a, b):
    assert abs(a-b) < 2e-12, (a, b)


def check(error, private):
    mass = F(1, 2)+error
    rows, letters = [], []
    for a, b, k, j, noise in product(range(2), repeat=5):
        x = (a, b)
        s = (int(k == 0), int(k == 1))
        z = j ^ noise
        prob = (private if noise else 1-private)/16
        # Actual requested output is fair. Retain the cellwise minimum with K.
        keep = 2*error if z != x[k] else 1
        weight = prob*keep/mass
        rows.append((dict(x=x, s=s, j=j, z=z), weight))
        for i in range(2):
            letters.append((dict(x=x[i], s=s[i], z=z if s[i] else 2,
                                 u=(i, x[:i], s[i+1:], j)), weight/2))
    assert sum(p for _, p in rows) == sum(p for _, p in letters) == 1
    t = error/mass
    r = private+t-2*private*t
    f = info(rows, "x", "j", "s")
    b = info(rows, "s", "j", "x")
    close(f, 1-h(r))
    close(b, f/2)
    close(info(rows, "z", "j", "xs"), h(r)-h(private))
    local = [2*info(letters, a, "u", c) for a, c in
             [("x", "s"), ("s", "x"), ("z", "xs")]]
    for value, expected in zip(local, (f, 1+b, h(r)-h(private))):
        close(value, expected)
    rise = 2*info(letters, "x", "z", "su")
    close(rise, h(r)-h(t))
    assert sum(local)+rise <= 1+2*log2(3/mass)
    return f+b, local[2], rise


if __name__ == "__main__":
    tests = [check(F(a, 128), F(b, 128))
             for a, b in product((0, 1, 4, 16, 32, 64), repeat=2)]
    sample = check(F(1, 128), F(1, 128))
    assert sample[0] > 1 and min(sample[1:]) > 0
    print(len(tests), "protocols. Example block directional sum, report charge, averaging gain")
    print(sample)
