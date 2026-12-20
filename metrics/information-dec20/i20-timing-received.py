"""Exhaustive binary response kernels and private-tape controls, Python 3.13."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log2


def law(btab, mtab, theta):
    out = []
    for s, x, c, a, d in product(range(2), repeat=5):
        # Each private table receives one input bit and one fresh fair bit.
        b = ((btab >> (2*(s ^ c)+d)) & 1)
        m = ((mtab >> (2*(x ^ b ^ c)+a)) & 1)
        z = m ^ d ^ s
        p = (theta if x == s else 1-theta)/16
        if p:
            out.append((dict(s=s, x=x, c=c, a=a, d=d, b=b, m=m, z=z), p))
    assert sum(p for _, p in out) == 1
    return out


def table(P, keys):
    mass = defaultdict(Q)
    for row, p in P:
        mass[tuple(row[k] for k in keys)] += p
    return mass


def independent(P, x, y, w):
    p = table(P, w)
    left = table(P, w+x)
    right = table(P, w+y)
    both = table(P, w+x+y)
    for tup, mass in both.items():
        assert mass*p[tup[:len(w)]] == left[tup[:len(w+x)]]*right[tup[:len(w)]+tup[len(w+x):]]


def mi(P, x, y, w):
    def h(keys):
        return -sum(v*log2(v) for v in table(P, keys).values())
    return h(w+x)+h(w+y)-h(w)-h(w+x+y)


count = 0
for btab, mtab in product(range(16), repeat=2):
    for theta in (Q(1, 2), Q(7, 8), Q(1)):
        P = law(btab, mtab, theta)
        independent(P, "d", "xam", "scb")
        independent(P, "x", "z", "scbm")
        assert abs(mi(P, "x", "bm", "scd")-mi(P, "x", "m", "scb")) < 1e-12
        if theta == Q(1, 2):
            assert abs(mi(P, "s", "bm", "xca")-mi(P, "s", "cb", "")) < 1e-12
        if theta == Q(1):
            assert abs(mi(P, "s", "bm", "xca")) < 1e-12
        count += 1
print(count, "binary channel controls")

# Both messages are fair conditional on the inputs and public coin.
# The private sending bit would allow recovery from either message.
P = law(6, 6, Q(1, 2))
for keys in (("s", "bm", "xca"), ("x", "bm", "scd")):
    assert mi(P, *keys) == 0
    assert mi(P, keys[0], keys[1], keys[2]+("d" if keys[0] == "s" else "a")) == 1
P = law(12, 6, Q(1))
assert mi(P, "s", "bm", "xca") == 0 and mi(P, "s", "cb", "") == 1
print("Both private-tape promotions and the correlated-prior trap detected")
